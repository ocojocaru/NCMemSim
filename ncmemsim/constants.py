# Copyright 2026 Ovidiu Cojocaru
# SPDX-License-Identifier: Apache-2.0

EPSILON_0_F_M = 8.854187817e-12
ELEMENTARY_CHARGE_C = 1.602176634e-19
BOLTZMANN_J_K = 1.380649e-23
PLANCK_J_S = 6.62607015e-34
HBAR_J_S = 1.054571817e-34
ELECTRON_MASS_KG = 9.1093837015e-31
LIGHT_SPEED_M_S = 299792458.0


# One physical charge convention for all new simulation and report evidence.
_CHARGE_CONVENTION_ID = "signed-electrons-v1"


def _require_charge_convention(runtime):
    if not isinstance(runtime, dict) or runtime.get('charge_convention') != _CHARGE_CONVENTION_ID:
        raise ValueError(
            "Historical or unspecified charge convention: physical-charge evidence "
            "requires signed-electrons-v1. Restore historical artifacts with their "
            "recorded software version; do not reinterpret or rescale trajectories."
        )
