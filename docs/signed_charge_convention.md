# Signed physical electron charge

Development convention: `signed-electrons-v1` (package development identity
`1.13.0.dev0`). The published v1.12.0 tag, source archives and numerical evidence
keep their original identities. This correction is a change in numerical
behaviour; it is not a new experimental calibration.

## Occupation and physical charge

`P0`, `P1`, `P2` describe probabilities of zero, one and two stored electrons on
one active physical nanocrystal. Keep the existing normalized occupation:

\[
m=(P_1+2P_2)/2,\qquad \bar n=2m,\qquad
\rho_e=-qN_{\mathrm{eff}}\bar n=-2qN_{\mathrm{eff}}m.
\]

Here `q > 0`, `N_eff` counts active physical NCs per cubic metre, and `rho_C_m3`,
`qfg_by_fg_C_m2`, `qfg_C_m2` are signed electron charge. A magnitude-only display
may use `-Q_e`; it must not feed that magnitude back into electrostatics.

| State | m | Electrons per NC | Charge per NC |
|---|---:|---:|---:|
| P0 = 1 | 0 | 0 | 0 |
| P1 = 1 | 0.5 | 1 | -q |
| P2 = 1 | 1 | 2 | -2q |

`N_eff`, NC geometry and active fraction retain their physical definitions.
They must not be fitted or doubled to conceal the old normalization error.

## Electrostatics and Poisson

For signed fixed/interface charges, the compact baseline is
`Vfb0 = Phi_MS - (Qfix + Qit)/Cox`. FG charge produces
`delta_Vfb = -sum(beta_i * Qe_i)/Cox`: stored electrons shift Vfb positively.
The engine now uses centroid weighting for all FG counts by default. The explicit
`legacy_single_fg` switch is only a geometric, unweighted compact approximation;
it never selects a different charge sign or electron-count normalization.

The coordinate increases from gate to substrate. With the gate chosen as the
potential reference, `phi(0)=0` and `phi(L)=-V_boundary`. Therefore
`total_voltage_V = phi_gate - phi_substrate`, `E=-dphi/dz`, and
`D_right-D_left = Q_sheet`. The distributional Poisson equation is
`d(epsilon*dphi/dz)/dz = -rho_e`.

The field solver receives the external compact boundary voltage `Vg-Vfb0`.
It incorporates each signed sheet charge once through Gauss' law. Passing
`Vg-Vfb(Q)` as a boundary as well would double-count stored charge. In the
default centroid model, the compact flat-band voltage also gives zero
substrate-side displacement in this dielectric reconstruction. The existing
surface-potential proxy remains a compact capacitance approximation, not a
self-consistent semiconductor Poisson solver.

The existing kinetic approximations are retained: single-FG tunnelling uses
the compact effective-voltage/path estimate, while multi-FG kinetics use local
field magnitudes. These are amplitude approximations, not alternative charge
conventions. `electrostatic_local_field_by_fg_V_m` and the full `FieldProfile`
retain the physical signed field for all FG counts.

## Transport and conservation

Electron population per area is the density-weighted integral
`integral(N_eff*(P1+2P2)*dx) = -Qe/q`. An unweighted average of m is insufficient
for nonuniform NC density or occupation. Direct, TAT and profile-attached
transport use the same count and density-weighted occupancy updates.
Electron counts are evaluated directly, without a charge/count round trip.
Compensated sums are used for site counts and density-weighted population means
to avoid host-dependent loss of a few electrons per square metre in large
populations. The J5 absolute conservation threshold remains unchanged and is
checked independently from stored probabilities with 70-digit decimal arithmetic.
Closed inter-FG exchange preserves total signed charge. Electron number flux
and conventional electrical current have opposite signs: `J_charge=-q*J_number`.

Link potential difference is `phi_destination-phi_source`, whereas the physical
field along the link is its negative divided by link length. Electrons favour
increasing electrostatic potential. In TAT profiles, physical positive E raises
electron potential energy along the coordinate because `Ue=-q*phi`.

## Archives, reproducibility and migration

New evidence includes runtime `charge_convention: signed-electrons-v1` and
the development package version. Current readers of charge-dependent physical results require this
discriminator. Pure optical-stack, failure-only and isolated Coulomb evidence
that does not depend on stored charge retains its own compatibility checks. A published archive without it is not silently relabelled or
converted into a new physical prediction. Restore it using its recorded release.
The original default implementation used the positive proxy `q*N_eff*m`.
For identical stored probabilities only, physical charge equals -2 times that
proxy. Complete trajectories and voltages cannot be repaired by rescaling their
last values: electrostatic feedback, transport direction and local fields change.
Rerun the original protocol with the corrected engine and retain separate output.

CI checks the immutable original artifacts and release-contract tests in a
separate checkout of metadata closure commit
`a4ed397842f19987cf37a3bbb1c29334e8d26025`. No legacy charge mode exists in the
current simulator. The original source/metadata review files and numerical
archives are not regenerated. The current source review explicitly lists every
changed module; all other source bytes remain pinned.

Acceptance includes analytical 0/1/2-electron checks, Gauss jumps,
`E=-dphi/dz`, centroid flat-band agreement, single/multi-FG behaviour,
directional electron transport, density-weighted conservation for all transport
engines, new report round trips and explicit rejection of unspecified archive
conventions. The performance benchmark prepares a fresh current-model report;
historical R3 timing evidence retains its original source checkout.


## Stiff retention

The large-step backward-Euler simulator update closes its charge feedback at
the new state. Frozen-rate implicit steps alone are not sufficient for nonlinear
electrostatic feedback. The bounded solve works with one charge fraction per FG
and reports non-convergence explicitly. Long-time stability, timestep refinement
and a post-state backward-Euler residual are separate acceptance checks.
