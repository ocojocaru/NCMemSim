# Copyright 2026 Ovidiu Cojocaru
# SPDX-License-Identifier: Apache-2.0
"""Build current wheel/sdist and verify signed-charge execution outside checkout.

Published legacy-archive probes belong to validate_historical_charge_baseline.
This gate neither regenerates those files nor uses them as current predictions.
"""
import argparse
from pathlib import Path
import shutil
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts import validate_dtco_distribution as packaging

PROBE = r'''import json,pathlib,sys
import numpy as np
from ncmemsim import DeviceBuilder,DeviceState,PhysicsModel,Simulator
from ncmemsim.constants import ELEMENTARY_CHARGE_C as q
from ncmemsim.ensemble.execution import _runtime
from ncmemsim.multilevel_reporting import MultilevelReport,write_multilevel_report,load_multilevel_report_bundle
import ncmemsim
environment=pathlib.Path(sys.argv[1]).resolve(); work=pathlib.Path(sys.argv[2])
assert pathlib.Path(ncmemsim.__file__).resolve().is_relative_to(environment)
assert _runtime()['charge_convention']=='signed-electrons-v1'
for n in (1,2,3):
    device=DeviceBuilder.v2(n); physics=PhysicsModel.default()
    state=DeviceState.empty_for_device(device)
    for local in state.floating_gates:
        local.P0[:]=0;local.P1[:]=1
    out=Simulator(device,physics=physics).relax_voltage(state,1.,dwell_time_s=0)
    assert out['delta_vfb_V']>0 and np.all(out['qfg_by_fg_C_m2']<0)
    for index,(fg,local) in enumerate(zip(device.floating_gates(),state.floating_gates)):
        x,dx=physics.occupancy.grid(fg)
        expected=-q*np.sum(physics.occupancy.density_profile(fg,x))*dx
        assert np.isclose(out['qfg_by_fg_C_m2'][index],expected,rtol=1e-13,atol=0)
    profile=out['field_profile']
    assert np.allclose(profile.electric_field_V_m,-np.diff(profile.potential_V)/(np.diff(profile.z_nm)*1e-9))
sys.path.insert(0,str(work))
from examples.signed_charge_reference import build_reference_report
report=build_reference_report()
left=write_multilevel_report(report,work/('left-'+sys.argv[3]))
right=write_multilevel_report(report,work/('right-'+sys.argv[3]))
assert {p.name:p.read_bytes() for p in left.iterdir()}=={p.name:p.read_bytes() for p in right.iterdir()}
assert load_multilevel_report_bundle(left).contract_hash==report.contract_hash
from examples.phase_n6_spectral_report import run_reference
from ncmemsim.spectral_reporting import SpectralReport
spectral=run_reference()
assert SpectralReport.from_json(spectral.to_json()).report_hash==spectral.report_hash
from examples.phase_u6_coulomb_report import build_report
from ncmemsim.coulomb_reporting import CoulombStudyReport
coulomb=build_report()
assert CoulombStudyReport.from_json(coulomb.to_json()).contract_hash==coulomb.contract_hash
print('Installed physical charge, Gauss law and current report round trips PASS:',ncmemsim.__version__)
'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reuse-dependencies', action='store_true')
    args = parser.parse_args()
    packaging.SOURCE_REQUIRED |= {
        'scripts/validate_signed_charge_distribution.py',
        'scripts/validate_signed_charge_convention.py',
        'scripts/validate_historical_charge_baseline.py',
        'tests/test_signed_electron_charge.py', 'docs/signed_charge_convention.md',
        'docs/signed_charge_review.json', 'examples/signed_charge_reference.py',
    }
    with tempfile.TemporaryDirectory(prefix='ncmemsim-signed-charge-') as tmp:
        work = Path(tmp)
        builder = sys.executable if args.reuse_dependencies else str(packaging.create_environment(work/'builder'))
        if not args.reuse_dependencies:
            packaging.run(builder, '-m', 'pip', 'install', 'build', 'setuptools>=68', 'wheel', cwd=work)
        packaging.run(builder, '-m', 'build', '--no-isolation', '--outdir', str(work/'dist'), cwd=ROOT)
        artifacts = list((work/'dist').glob('*.whl')) + list((work/'dist').glob('*.tar.gz'))
        if len(artifacts) != 2:
            raise ValueError('expected one wheel and one source archive')
        shutil.copytree(ROOT/'examples', work/'examples', ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
        for index, artifact in enumerate(artifacts):
            packaging.check_archive(artifact)
            if artifact.suffix != '.whl':
                print('Source files audited:', packaging.check_source_content(artifact, ROOT))
            environment = work/f'env-{index}'
            python = packaging.create_environment(environment, inherit=args.reuse_dependencies)
            options = ['--no-deps','--no-build-isolation'] if args.reuse_dependencies else []
            if not args.reuse_dependencies and artifact.suffix != '.whl':
                packaging.run(str(python), '-m', 'pip', 'install', 'setuptools>=68', 'wheel', cwd=work)
                options = ['--no-build-isolation']
            packaging.run(str(python), '-m', 'pip', 'install', *options, str(artifact)+'[fit]', cwd=work)
            packaging.run(str(python), '-I', '-c', PROBE, str(environment), str(work), str(index), cwd=work)
        print('Current signed-charge wheel/sdist gate PASS')


if __name__ == '__main__':
    main()
