# Copyright 2026 Ovidiu Cojocaru
# SPDX-License-Identifier: Apache-2.0
"""Independent electron-count, Gauss-law and directional-transport checks."""
from dataclasses import replace

import numpy as np
import pytest

from ncmemsim import DeviceBuilder, DeviceState, PhysicsModel, Simulator
from ncmemsim.constants import ELEMENTARY_CHARGE_C as Q, EPSILON_0_F_M as EPS0
from ncmemsim.fieldsolver import FieldSolver1D
from ncmemsim.transport import TransportConfig, TransportEngine
from ncmemsim.transport.integration import AdvancedTransportEngine, AdvancedTransportSpec
from ncmemsim.barrier_transport import BarrierTransportEngine


def populated(device):
    state = DeviceState.empty_for_device(device)
    for i, local in enumerate(state.floating_gates):
        # Deliberately correlate occupancy and the nonuniform NC density.
        local.P1[:] = np.linspace(.05, .6, local.P1.size) / (i + 1)
        local.P2[:] = .1 / (i + 1)
        local.P0[:] = 1 - local.P1 - local.P2
    return state


def electron_sheet(physics, device, state):
    counts = []
    for fg, local in zip(device.floating_gates(), state.floating_gates):
        x, dx = physics.occupancy.grid(fg)
        density = physics.occupancy.density_profile(fg, x)
        counts.append(np.dot(density, local.P1 + 2*local.P2) * dx)
    return np.asarray(counts)


@pytest.mark.parametrize('electrons', [0, 1, 2])
def test_physical_charge_for_exact_number_states(electrons):
    device = DeviceBuilder.v1(1)
    physics = PhysicsModel.default()
    state = DeviceState.empty_for_device(device)
    local = state.floating_gates[0]
    for i, name in enumerate(('P0', 'P1', 'P2')):
        getattr(local, name)[:] = float(i == electrons)
    density = np.linspace(1e22, 3e22, local.P0.size)
    assert local.occupation == pytest.approx(np.full_like(density, electrons/2))
    assert physics.occupancy.charge_density_C_m3(local, density) == pytest.approx(-Q*density*electrons)


@pytest.mark.parametrize('n', [1, 2, 3])
def test_simulator_reports_signed_charge_and_positive_flatband_shift(n):
    device = DeviceBuilder.v2(n)
    physics = PhysicsModel.default()
    state = populated(device)
    out = Simulator(device, physics=physics).relax_voltage(state, 1., dwell_time_s=0)
    assert out['charge_convention'] == 'signed-electrons-v1'
    assert out['qfg_by_fg_C_m2'] == pytest.approx(-Q*electron_sheet(physics, device, state))
    assert np.all(out['qfg_by_fg_C_m2'] < 0)
    assert out['delta_vfb_V'] > 0
    assert out['qfg_C_m2'] == pytest.approx(np.sum(out['qfg_by_fg_C_m2']))
    assert out['field_profile'].total_voltage_V == pytest.approx(out['veff_V'] + out['delta_vfb_V'])


@pytest.mark.parametrize('voltage', [-2., 0., 2.])
def test_poisson_sign_and_sheet_displacement_jumps(voltage):
    device = DeviceBuilder.v2(3)
    charges = np.asarray([-1e-4, -3e-4, -2e-4])
    profile = FieldSolver1D().solve(device, voltage, charges)
    assert profile.potential_V[0] == 0
    assert profile.potential_V[-1] == pytest.approx(-voltage, abs=1e-13)
    assert -np.diff(profile.potential_V)/(np.diff(profile.z_nm)*1e-9) == pytest.approx(profile.electric_field_V_m)
    for fg, charge in zip(device.floating_gates(), charges):
        left, right = [i for i, name in enumerate(profile.segment_layer_names) if name == fg.name]
        jump = EPS0*fg.eps_r*(profile.electric_field_V_m[right]-profile.electric_field_V_m[left])
        assert jump == pytest.approx(charge, rel=1e-12)


@pytest.mark.parametrize('n', [1, 2, 3])
def test_flatband_and_gauss_boundary_agree_without_double_count(n):
    device = DeviceBuilder.v1(n)
    physics = PhysicsModel.default()
    charges = -np.linspace(1e-4, 3e-4, n)
    initial = physics.electrostatics.evaluate(device, 0., charges)
    at_flatband = physics.electrostatics.evaluate(device, initial.vfb_V, charges)
    # Substrate-side D=0 defines the charge-free semiconductor flat-band boundary.
    profile = at_flatband.field_profile
    assert EPS0*device.layers[-1].eps_r*profile.electric_field_V_m[-1] == pytest.approx(0., abs=1e-18)
    assert at_flatband.veff_V == pytest.approx(0., abs=1e-14)


@pytest.mark.parametrize('kind', ['direct', 'advanced', 'barrier'])
def test_weighted_transport_conserves_physical_signed_charge(kind):
    device = DeviceBuilder.v2(2, inter_fg_sio2_nm=1.)
    physics = PhysicsModel.default()
    device.floating_gates()[1].electrically_active_fraction *= .4
    state = populated(device)
    direct = TransportEngine(physics.tunneling, TransportConfig(
        attempt_frequency_Hz=1e3, default_barrier_eV=.01, max_transfer_fraction_per_step=.1))
    if kind == 'advanced':
        engine = AdvancedTransportEngine(direct, AdvancedTransportSpec())
    elif kind == 'barrier':
        engine = BarrierTransportEngine(direct)
    else:
        engine = direct
    before = electron_sheet(physics, device, state)
    profile = FieldSolver1D().solve(device, 0., np.zeros(2))
    dt = 1e-6
    after_state, rates = engine.step(device, state, profile, physics.occupancy, dt)
    after_state.validate(device)
    after = electron_sheet(physics, device, after_state)
    assert np.sum(after) == pytest.approx(np.sum(before), rel=5e-15)
    assert (after-before)/dt == pytest.approx(rates.net_electron_flux_by_fg_m2_s, rel=1e-7)
    assert np.max(np.abs(after-before)) > 0
    assert -Q*np.sum(after) == pytest.approx(-Q*np.sum(before), rel=5e-15)


def test_electrons_drift_towards_higher_potential_and_field_has_physical_sign():
    device = DeviceBuilder.v2(2, inter_fg_sio2_nm=1.)
    physics = PhysicsModel.default()
    state = DeviceState.empty_for_device(device)
    for local in state.floating_gates:
        local.P0[:] = 0
        local.P1[:] = 1
    engine = TransportEngine(physics.tunneling, TransportConfig(default_barrier_eV=.01))
    outputs = []
    for voltage in (-2., 2.):
        profile = FieldSolver1D().solve(device, voltage)
        link = engine.evaluate(device, state, profile, physics.occupancy).links[0]
        assert link.field_V_m*link.potential_difference_V < 0
        assert link.net_electron_flux_m2_s*link.potential_difference_V > 0
        outputs.append(link.net_electron_flux_m2_s)
    assert outputs[0] == pytest.approx(-outputs[1], rel=1e-12)


def test_implicit_step_closes_the_charge_feedback_at_its_new_state():
    from ncmemsim import make_v53_reference_device
    device = make_v53_reference_device(grid_points=5)
    physics = PhysicsModel.default()
    initial = DeviceState.empty_for_device(device)
    initial.floating_gates[0].P0[:] = 0
    initial.floating_gates[0].P1[:] = 1
    sim = Simulator(device, physics=physics)
    dt = 10.
    output = sim.relax_voltage(initial, 0., dwell_time_s=dt, internal_dt_s=dt,
                               occupancy_integrator='backward_euler')
    local = output['state'].floating_gates[0]
    x, _ = physics.occupancy.grid(device.floating_gates()[0])
    rates = physics.occupancy.rates(device.floating_gates()[0], x, output['veff_V'],
                                    sim._tunnel_base_distance_m(0), device.temperature_K)
    predicted = physics.occupancy.step_backward_euler(initial.floating_gates[0], rates, dt)
    for name in ('P0','P1','P2'):
        assert getattr(local, name) == pytest.approx(getattr(predicted, name), abs=1e-9)


def test_tat_potential_energy_gradient_uses_the_physical_electron_sign():
    from ncmemsim.transport import TrapSpecies, TrapParameterStatus, build_tat_barrier_profile
    trap = TrapSpecies('synthetic', Q, .4, 1e22, 1e-19, 1e12,
                       TrapParameterStatus.ASSUMED, 'analytical check', 'uniform field only')
    length, field = 1e-8, 1e7
    result = build_tat_barrier_profile(trap, link_length_m=length,
                                       electric_field_V_m=field, effective_mass_m0=.2)
    assert result.entry_start_barrier_J == pytest.approx(Q-Q*field*.4*length, rel=1e-14, abs=0)
    assert result.exit_end_barrier_J == pytest.approx(Q+Q*field*.6*length, rel=1e-14, abs=0)


def test_legacy_physical_observations_require_the_original_runtime():
    from pathlib import Path
    from ncmemsim.multilevel_reporting import MultilevelReport
    path = Path(__file__).resolve().parents[1] / 'tests/fixtures/archives/v1_8_preparation/multilevel_report.json'
    with pytest.raises(ValueError, match='Historical or unspecified charge convention'):
        MultilevelReport.from_json(path.read_text(encoding='utf-8'))


@pytest.mark.parametrize('n', [1,2,3])
def test_zero_duration_read_preserves_every_probability_exactly(n):
    device=DeviceBuilder.v2(n)
    initial=populated(device)
    output=Simulator(device).relax_voltage(initial, 0., dwell_time_s=0.)
    for before,after in zip(initial.floating_gates,output['state'].floating_gates):
        for key in ('P0','P1','P2'):
            np.testing.assert_array_equal(getattr(before,key),getattr(after,key))
    assert output['state'].time_s==initial.time_s
