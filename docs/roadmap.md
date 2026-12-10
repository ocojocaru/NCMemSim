# Roadmap

> **Release context:** Included in published NCMemSim v1.10.0. See [current platform status](platform_status.md) for implemented extensions and limits. Earlier phase/version statements identify their original checkpoint or retained default path.

## Completed foundation

### v0.1.0–v0.3.0: Phases A–C

- modular package foundation;
- migration of the validated compact model;
- material registry, Ge/GeSn models, provenance, band alignment, and optical foundations.

### v0.4.0–v0.9.0: Phase D

- independent multi-FG state representation;
- compact electrostatic coupling;
- local one-dimensional fields;
- explicit tunnel-network transport;
- adaptive retention and charge redistribution;
- scientific validation pack, golden references, benchmarks, and reproducibility manifests.

### v0.9.1: Release validation and repository polish

- R1: repository cleanup, Apache-2.0, centralized version, public API cleanup;
- R2: professional project and scientific documentation;
- R3: GitHub collaboration and CI infrastructure;
- R4: expanded scientific manual and publication-ready assets;
- R5–R6: branding, reproducibility, and release engineering;
- complete 63-test release-validation suite;
- V5.3 regression alignment and correction of the legacy timestep inconsistency;
- continuous-integration validation on Python 3.11, 3.12, and 3.13;
- verified wheel and source-distribution build and clean wheel installation.

### v0.10.0: Optical programming

Phase E establishes the first integrated optical and electro-optical programming capability in NCMemSim.

Implemented capabilities include:

- monochromatic optical source modelling;
- photon-energy and incident photon-flux calculations;
- wavelength-dependent Ge/GeSn optical response;
- separate direct-Gamma, indirect phonon-assisted, and Urbach-tail absorption contributions;
- temperature-dependent phonon occupation for indirect absorption;
- Beer–Lambert absorption through nanocrystal floating-gate layers;
- effective absorption using nanocrystal volume fraction;
- absorbed photon flux and volumetric generation diagnostics;
- absorbed photon rate per nanocrystal;
- configurable photo-assisted charge-state transition rates;
- additive coupling of electrical and optical transition rates;
- electrical-only, optical-only, and electro-optical programming modes;
- optical diagnostics in voltage relaxation, sweeps, and C–V simulation;
- SWIR wavelength-sweep validation;
- SWIR electro-optical programming benchmarks;
- programming-voltage-reduction validation;
- preservation of the validated Phase D electrical regression baseline.

The v0.10.0 validation suite contains 194 tests and covers Phases A through E6.

The optical implementation is intentionally compact. Absolute absorption amplitudes and photo-capture efficiencies remain provisional unless independently calibrated.

## Delivered scientific releases

### v0.11.0: Experimental fitting and calibration

The v0.11.0 milestone adds traceable experimental-data handling, parameter fitting, uncertainty and identifiability diagnostics, and explicit calibration qualification.

The v0.11.0 scientific scope is complete and released. The release includes:

- structured experimental optical datasets with source and sample metadata;
- validated CSV import using canonical wavelength and absorption units;
- deterministic least-squares objective evaluation with optional uncertainty weighting;
- explicit fit-parameter bounds and reproducibility hashes;
- optional SciPy-backed deterministic least-squares fitting;
- a GeSn near-edge fitting workflow for the direct prefactor \(A\) and Urbach energy \(\Delta E\);
- model-based local uncertainty estimates, covariance, parameter correlation, rank, and scaled-condition diagnostics;
- a generic calibration-qualification framework with explicit quantitative validation criteria;
- separation of `FITTED` from `CALIBRATED` parameter provenance;
- GeSn-specific promotion from `FITTED` to a new `CALIBRATED` parameter set only when all configured qualification criteria pass;
- a provenance-preserving digitized optical reference dataset from Tran et al. (2016);
- a reproducible real-data fitting and holdout-validation workflow for Tran et al. sample A;
- serialized dataset, parameter-specification, criteria, and qualification hashes.

- generic device-observable datasets and objective adapters for C–V, memory-window, and retention measurements;
- controlled device-calibration parameter bindings with structural degeneracy checks and identifiability warnings;
- a synthetic single-parameter C–V recovery workflow for `qfix_C_m2`;
- explicit fixed-voltage program-pulse and zero-dwell \(\Delta V_\mathrm{FB}\) readout semantics;
- a synthetic single-parameter \(\Delta V_\mathrm{FB}(t_\mathrm{prog})\) recovery workflow for `nu0_Hz`;
- an explicit paired program/erase protocol with independent branches and a pulse-defined memory window;
- a synthetic single-parameter pulse-defined memory-window-versus-programming-time recovery workflow;
- backward-Euler stabilization for long-time retention occupancy integration;
- a synthetic single-parameter retention-fraction-versus-time fitting workflow with caller-supplied initial-state and protocol hashes, physical-time interpolation, and no extrapolation;
- recovery of the effective FG erase barrier in an accelerated fixed-bias retention benchmark;
- numerical-refinement audit of that accelerated retention benchmark, including cross-grid parameter-bias/runtime selection of a practical reproducible example grid;
- explicit separation between dynamic C–V hysteresis windows and pulse-defined state-separation windows.

- explicit electro-optical program-pulse prediction with dark, zero-dwell readout;
- controlled device-level binding of `photo_capture_efficiency`;
- synthetic single-parameter recovery of `photo_capture_efficiency` from illuminated `delta_vfb` versus programming-time data;
- shared-parameter fitting across multiple optical wavelength/power conditions;
- joint local uncertainty and identifiability diagnostics from the full multi-condition Jacobian, including per-condition local sensitivity magnitudes.
- numerical timestep-sensitivity and cross-grid recovery audit for the synthetic photo-capture benchmark, retaining 1e-5 s as the practical example timestep for that benchmark only.
- independent device-level qualification of a fitted `photo_capture_efficiency` against a validation dataset without re-optimizing the fitted parameter;
- auditable `CALIBRATED`/`NOT_CALIBRATED` photo-capture qualification results with training-collection, validation, protocol, criteria, and qualification hashes.

The first real-data reference workflow intentionally does **not** produce a calibrated parameter set. Using the digitized Tran et al. sample-A holdout, the fitted near-edge model gives a validation RMSE of approximately \(4.50\times10^4\ \mathrm{m^{-1}}\), above the predeclared digitization-based qualification threshold of approximately \(1.57\times10^4\ \mathrm{m^{-1}}\). The workflow therefore reports `NOT_CALIBRATED`.

This negative qualification result is preserved as a scientific result rather than weakening the validation threshold.

The synthetic device-level recovery workflows, including pulse-memory and retention fitting, demonstrate deterministic parameter recovery only. They report `FITTED`, not `CALIBRATED`, and do not substitute for independent experimental device validation.

The v0.11.0 release-engineering cycle is complete: package/distribution validation,
supported-Python CI, tagged release verification, and release assets all passed.

Post-v0.11.0 extensions may include:

- optional global-search initialization before deterministic local fitting;
- additional independent experimental validation datasets.

Candidate fitted parameters for later workflows may include:

- electrically active nanocrystal fraction;
- nanocrystal diameter or effective size parameters;
- program and erase barriers;
- attempt frequencies;
- field-coupling parameters;
- effective electrostatic parameters;
- optical absorption amplitudes;
- photo-capture efficiency;
- photo-transition weights.

Calibration procedures must distinguish fitted effective parameters from independently measured material properties. Material-absorption data must not be used to infer device-specific photo-capture efficiency without a corresponding device observable.

### v0.12.0: Design-space exploration and DTCO

**Status: released as `v0.12.0`, integrated in `main`.**

The G7 baseline passed full regression tests and clean installed distribution
workflows on Python 3.11–3.13, plus strict documentation. The package version at that release
was `0.12.0`; stable-version/main CI, tag publication and documentation
deployment have passed.

Phase G is organized as:

- **G0 — cycle bootstrap / architecture freeze:** development version,
  scope, invariants, delivery sequence, and release baseline;
- **G1 — design variables and experiment specifications:** typed variables,
  domains, units, parameter bindings, deterministic experiment definitions,
  and provenance;
- **G2 — deterministic structured sweeps:** Cartesian/grid exploration,
  stable point ordering, failure isolation, reproducible hashing, and
  serializable results;
- **G3 — metrics and feasibility constraints:** explicit metric extraction,
  objective direction, constraint evaluation, and infeasible-point handling;
- **G4 — multi-objective / Pareto analysis:** non-dominated sorting and
  transparent trade-off surfaces without a single opaque optimum;
- **G5 — sensitivity analysis:** adjacent-grid secants and coverage
  summaries with explicit units (not probabilistic global sensitivity);
- **G6 — reproducible DTCO reports and reference examples:** exportable
  experiment/result manifests, publication-ready summaries, and end-to-end
  examples;
- **G7 — v0.12.0 release validation:** regression preservation, supported
  Python CI, documentation, distribution validation, and tagged release.

Implemented v0.12.0 capabilities include:

- structured deterministic parameter sweeps;
- reproducible experiment definitions;
- geometry and material design variables;
- electrical and optical operating variables;
- explicit feasibility constraints;
- multi-objective metrics;
- Pareto analysis;
- sensitivity analysis;
- reproducible DTCO reports.

The first implementation intentionally prioritizes deterministic grid-based
exploration. Latin-hypercube sampling, Bayesian optimization, evolutionary
optimization, and other adaptive/global optimizers are not prerequisites for
the initial Phase G architecture.

Supported executable bindings include device work function, substrate doping,
temperature, named-layer thickness/NC diameter/volume and active fractions,
grid points, canonical GeSn composition, program voltage/time/internal step,
read voltage, optical wavelength and optical power density. The exact paths
and units are listed in [DTCO binding contracts](dtco.md#g1d-bindingunit-contracts).

Changing FG count, arbitrary tunnelling barriers and arbitrary programming
waveforms is not an executable DTCO binding in v0.12.0. MODEL scope remains
declarative; advanced optimizers and categorical sweep execution require
future semantic contracts.

The DTCO layer should expose trade-offs rather than return a single opaque optimum.

### v0.13.0: Robust DTCO

**Status: H0–H7 complete; package version `0.13.0`.**

Phase H adds independent bounded parameter variations and uncertainty
propagation on the preserved deterministic Phase G workflow. See
[Robust DTCO scope and contracts](robust_dtco.md) for the delivery sequence,
failure accounting, reproducibility rules and scientific limits. H1 supplies
bounded definitions and H2 supplies independent sampling with exact manifests.
H3 adds serial propagation with isolated candidates and staged failure records.
H4 adds assessed response statistics with explicit denominators and separate
feasible/infeasible/failure counts. H5 adds linked nominal comparisons and explicit
robust objectives/fronts. H6 adds linked report bundles and an electrical reference
with deliberate failure accounting. H7 candidate validation passed local regression, manual supported-Python CI,
strict documentation auditing and clean wheel/sdist installations.

### v0.14.0: Scientific workflow integration

**Status: v0.14.0 published; I0–I7 completed and promoted into v1.0.0.**

Local full regression, strict documentation and clean distributions are final
gates. CI/Documentation run after push on the prepared dev branch; tag/publication
follow successful remote checks on that exact commit.

Link existing fitting/calibration evidence and explicitly applied parameter
contexts to nominal and Robust DTCO. Deliver electrical and electro-optical
references, complete source/context provenance, staged failure verification and
linked integration reports without changing simulator physics or promoting
synthetic evidence to experimental-calibration claims. See
[Scientific workflow integration](scientific_workflows.md) for I0–I7 acceptance
contracts and final-release gates. Local focused tests/docs updates run at each
step; full CI, strict Documentation and clean distributions run at final-version
preparation on the same dev branch. The later v1.0 stability review approved
the public API, compatibility scope, scientific defaults, distribution contract
and final release gates.

### v1.0.0: First stable scientific release

**Status: released as `v1.0.0`; all required local and remote gates passed.**

The release includes:

- stable and documented public API;
- complete reference documentation;
- reviewed scientific defaults and provenance;
- validated end-to-end electrical and electro-optical examples;
- experimental calibration workflows;
- exact versioned GitHub source and distribution archives;
- repository-and-version software citation, with no DOI claimed until one is assigned;
- publication-quality reproducibility package.

### v1.1.0: Advanced transport physics

**Status: released as `v1.1.0`; all required exact-candidate local and remote release gates passed.**

Phase J begins from the immutable v1.0.0 tag and preserves the approved v1
public API and scientific baseline. J1 adds inert trap contracts and selects
the compact equation. J2 implements that equation as an isolated evaluator.
J3 adds an explicitly enabled classical image-force correction with preserved
unmodified barriers. J4 attaches that pathway only to named links through an
additive composite engine and preserves the stable direct engine and defaults.
J5 adds controlled electrical/retention references, local identifiability
diagnostics and DTCO/Robust DTCO execution without yield claims. J6 adds
integrity-checked mechanism-resolved reports, provenance exports, and standalone
normal/deliberate-failure references while preserving direct-transport
visibility and link-local optional-mechanism failure isolation.

The planned sequence is:

- **J0 - scope and architecture freeze:** compatibility boundary, mechanism
  decomposition, canonical units, provenance, failures and validation ladder;
- **J1 - trap and defect contracts (complete):** immutable specifications, selected TAT
  equation, energy/field/carrier conventions and serialization;
- **J2 - trap-assisted transport kernel (complete):** opt-in isolated rates,
  component diagnostics, analytic limits and numerical-range validation;
- **J3 - image-force and barrier corrections (complete):** explicit opt-in
  Schottky peak-lowering correction, provenance, unmodified-barrier
  diagnostics, symmetry and limit checks;
- **J4 - transport-network integration (complete):** explicit link attachment,
  per-mechanism accounting, conservative candidate-state isolation and
  link-local failure propagation;
- **J5 - scientific validation and sensitivity (complete):** controlled references,
  parameter sensitivity, identifiability limits and DTCO integration;
- **J6 - reproducible examples and reports (complete):** normal/failure
  references, mechanism-resolved exports, provenance and interpretation limits;
- **J7 - v1.1.0 release gates:** J7a additive API/result compatibility review,
  followed by full regression, strict documentation, clean distributions,
  final-version preparation and supported-runtime remote validation.

See [Advanced transport physics](advanced_transport.md) for the governing J0
contracts. New mechanisms remain disabled by default and synthetic examples do
not establish experimental defect calibration.

### v1.2.0: Stochastic nanocrystal ensembles and device variability

**Status: released as `v1.2.0`; all required exact-candidate local and remote release gates passed.**

Phase K begins from the immutable `v1.1.0` release and adds reproducible
stochastic nanocrystal ensembles and device-level variability analysis while
preserving the approved v1 public API, deterministic simulator behavior,
existing archive readers, DTCO, Robust DTCO, calibration semantics and the
v1.1.0 transport baseline.

The governing Phase K invariant is that a zero-variation ensemble must
reproduce the corresponding nominal v1.1.0 workflow within its existing exact
or declared numerical tolerance. Stochastic behavior remains explicitly
opt-in and must never alter an existing deterministic call.

Phase K is organized as:

- **K0 — scope and architecture freeze (complete):** scientific scope,
  compatibility boundary, ensemble/sample/realization terminology, canonical
  units, stochastic ownership, reproducibility, correlations, sample-domain
  handling, realization semantics, statistics, failures, provenance, DTCO
  integration and validation contracts;
- **K1 — stochastic variable and distribution contracts (complete):** immutable,
  serializable stochastic-variable definitions with explicit physical domains,
  provenance and deterministic hashes; constant, normal, truncated-normal,
  uniform, log-normal and finite-discrete distributions, plus strict
  round-trip deserialization and ensemble-specification identity;
- **K2 — reproducible ensemble generation and correlations (complete):**
  deterministic PCG64-based seeded sampling, stable sample identities,
  authoritative sample manifests and hashes, strict archival serialization,
  and explicit Gaussian-copula correlations for compatible continuous
  marginals with deterministic PSD handling and statistical validation;
- **K3 — ensemble realization and simulation execution (complete):** application of
  samples through reviewed bindings to existing nominal NCMemSim workflows,
  with realization-local validation and failure isolation;
- **K4 — statistical device and reliability metrics (complete):** explicit population
  counts, denominators, percentiles, nominal comparison, feasibility accounting
  and simulated pass fractions;
- **K5 — variability-aware DTCO (complete):** ensemble-derived objectives and constraints
  integrated with the existing transparent Pareto/DTCO framework without
  redefining deterministic DTCO or Robust-DTCO semantics;
- **K6 — scientific reference studies and reproducible reports (complete):** controlled
  nanocrystal-diameter variability, trap/disorder variability and
  multi-parameter ensemble-DTCO references with integrity-checked manifests,
  failure accounting and interpretation limits;
- **K7 — v1.2.0 compatibility review and release gates (complete):** additive API/result
  review, complete regression, strict documentation, reproducibility checks,
  clean distributions, supported-Python CI, exact-commit remote validation,
  tag CI and automated GitHub Release validation.

The first v1.2.0 implementation intentionally excludes kinetic Monte Carlo,
atomistic defects, three-dimensional stochastic percolation, wafer/process
simulation, Bayesian or evolutionary optimization, machine-learned surrogates,
TCAD co-simulation and neuromorphic learning rules.

Phase K may report `simulated_pass_fraction` or
`ensemble_feasibility_fraction`. Synthetic ensemble statistics must not be
described as manufacturing or process yield without an independent
experimental/process-calibration contract.

See [Stochastic nanocrystal ensembles and device variability](stochastic_ensembles.md)
for the governing K0 architecture and scientific contracts.

## Post-v1.2 release sequence and current planning

L-O are published. P is published as v1.7.0 for calibration infrastructure and
synthetic numerical diagnostics, with experimental qualification still deferred.
Q is published as v1.8.0, R as v1.9.0 and S as v1.10.0. S0-S7 are complete
for the explicit electron-barrier and scoped direct inter-FG transport release. Independent experimental dataset discovery can resume the
deferred P gates when suitable evidence becomes available.

### v1.3.0: Phase L - MODEL/TAT variability

Status: L0 planning contract established; L1 contracts, L2 isolated execution, L3 controlled density reference, L4 population analysis, L5 variability-aware DTCO and L6 integrity-checked reports implemented; L7 complete: released as `v1.3.0` from commit 4319cbc899191bd1cafbd79c4a7df20c1d490d10; final candidate, main/tag CI, documentation and distribution gates passed. Extend Phase K to
explicit model bindings, beginning with link/species-scoped trap density.
See [Model and TAT variability](model_variability.md) for L0-L7, ownership,
compatibility, validation, failure accounting and scientific limits.

### v1.4.0: Phase M - Temperature-dependent material properties

Audit existing temperature behavior first, including phonon occupation in optical
absorption. Select missing electrical/optical properties only where equations,
parameter provenance and applicability ranges can be justified. Deliver explicit
material contracts, electrical/retention/optical references and DTCO integration.
Acceptance: preserve current defaults, recover the reference-temperature baseline,
validate selected limits and reject use outside declared applicability contracts.
M0 is complete: select reference-anchored Si substrate gap/intrinsic density
and bulk-Ge optical Gamma/L gaps, with explicit temperature ownership, provenance
and applicability contracts. GeSn thermal profiles require independent composition/
temperature evidence; material barriers and other coefficients stay unchanged.
M1 is complete: module-qualified anchored gap/ni contracts, strict archives,
explicit applicability and reviewed coefficient records. Simulator integration
is implemented in M2 through isolated thermal contexts, independent electrical/
optical controls and an owned simulator with strict restoration and drift checks.
M3 is complete: controlled Si program/read and zero-bias retention comparisons,
step refinement, paired thermal contrasts and open-substrate charge accounting.
M4 is complete: controlled bulk-Ge Gamma/L optical and electro-optical comparisons,
independent gap/phonon controls, wavelength and photon accounting audits, and
separate room-temperature GeSn reference limits.
M5 is complete: candidate resolution on the existing DEVICE temperature axis,
explicit owned MODEL transport integration, paired density DTCO and preserved
failure/metric/infeasibility accounting and Pareto denominators.
M6 is complete: strict source-linked thermal run/DTCO reports, deterministic
bundles and restoration without workflow or RNG replay, including all-failed
populations and tamper rejection. M7 is complete: published stable release `1.4.0` from commit
`67e8791a6ec5c3a76fc8f92bcba4da614900f4f5`; main/tag CI, Documentation and Release
passed, wheel/sdist are published, and the author confirmed DOI [10.5281/zenodo.23102549](https://doi.org/10.5281/zenodo.23102549).
The additive API review and frozen archive remain unchanged. Next is Phase N / v1.5 planning.
See [Temperature-dependent material properties](temperature_properties.md)
for the code audit, frozen scope, equations, references and acceptance sequence.

### v1.5.0: Phase N - Broadband spectra and multilayer optical propagation

N0 is complete: code/source audit and frozen scope are documented in
[Broadband optics planning](broadband_optics.md), with the
[machine-readable audit](broadband_optics_audit.json). N1-N6 spectral sources, single-layer absorption, ordered stack attenuation,
opt-in integration, controlled references and strict reports/bundles are
implemented. N7 is complete: v1.5.0 published from commit `53d7c0b9bfa2be5e75aa3a6813c8e33be068843d`.
The published stable release `1.5.0` is dated 2026-10-06; author-confirmed DOI [10.5281/zenodo.23189313](https://doi.org/10.5281/zenodo.23189313).
Main/tag CI, Documentation and Release passed. Next is Phase O / v1.6 planning. See
[v1.5 release checklist](v1_5_release_checklist.md).
The first propagation model is opt-in, ordered single-pass Beer-Lambert; reflection,
interference and complex effective-medium response require separate contracts.

Deliver broadband/measured-spectrum source contracts, spectral units and power
normalization, absorption integration, sequential multi-FG attenuation and
electro-optical/multispectral references. Acceptance: recover monochromatic
limits, verify spectral-grid convergence and power/photon accounting, retain
per-layer provenance and avoid double-counting absorbed power. More complex
effective-medium response requires a separately reviewed model contract.

| Stage | Planned deliverable |
|---|---|
| N1 | Spectral source, units, normalization and provenance contracts |
| N2 | Single-layer spectral absorption and power/photon integration |
| N3 | Ordered multi-layer attenuation and per-layer bookkeeping |
| N4 | Opt-in simulator, thermal-context and workflow integration |
| N5 | Controlled broadband/electro-optical and multispectral references |
| N6 | Strict spectral/stack reports and reproducibility bundles |
| N7 | v1.5 compatibility and exact-commit release gates |

### v1.6.0: Phase O - Strain and nanocrystal confinement

O0 is complete: [scope and acceptance sequence](strain_confinement.md) and
[source audit](strain_confinement_audit.json) separate hydrostatic strain from
kinetic spherical confinement. O1 separate contracts and O2 hydrostatic strain-induced optical gap evaluation/
independent reference and O3 kinetic spherical confinement are implemented;
O4 owned M/N optical/spectral composition and O5 controlled references are implemented; O6 strict structural reports are implemented; O7 is complete; v1.6.0 is published.
Initial application is opt-in
Ge optical Gamma/L transition shifts; coefficients/masses/domains require O1
review, and each mechanism is independently validated before composition.
No automatic transport-barrier correction or complete interacting-exciton model
is promised by this first scope.
Franz-Keldysh effects, Stark shifts and state filling remain separate candidates.

### v1.7.0: Phase P - Independent experimental calibration

P0 is complete: [independent calibration planning](independent_calibration.md)
and [source/data/literature audit](independent_calibration_audit.json) define
acquisition, lineage, split and uncertainty requirements. The existing Tran2016
reference is a same-curve holdout with a retained failed qualification. Additional
optical/device literature candidates are screened, not admitted or calibrated.
First scope is an opt-in bulk-Ge optical study using existing equations;
independent numerical observations and specimen/acquisition provenance must be
acquired before fitting. Device/photo qualification remains conditional on complete
measured protocols. P1 admission/source/uncertainty contracts, explicit acquisition gaps and P2 owned direct/Urbach training fit and P3 fixed-parameter holdout evaluation and P4A fixed-input device/photo diagnostics are implemented. P4B experimental qualification remains conditional. P5A [OM-2 numerical diagnostics](om2_numerical_study.md)
are implemented under the approved PDFs-only scope; P5B measured validation
remains conditional. P6A [numerical reports/bundles](om2_reporting.md) are
implemented; P6B measured reports remain conditional and P7 is complete for the published infrastructure/numerical scope. v1.7 delivery and successful calibration
are not promised by dataset discovery. Published identity is v1.7.0; P7 is complete with author-confirmed DOI 10.5281/zenodo.23316663.
P4B [device/photo protocol review](device_photo_qualification.md) now defines
OM-2 observable/sequence/source/uncertainty gates from the supplied Palade2018
article. No measured device dataset, measurement adapter or experimental
qualification is admitted by this review. An assumed OM-2 sequence adapter now
implements state continuation and dark C-V crossing diagnostics using existing
physics; PDFs-only comparisons do not close P4B experimental qualification.

P7 is complete for published v1.7.0 infrastructure/numerical scope;
experimental qualification remains deferred. See the [release checklist](v1_7_release_checklist.md).

### v1.8.0: Phase Q - Multilevel and neuromorphic/in-memory operation

Q0 is complete: [multilevel operation planning](multilevel_operation.md) and
[source audit](multilevel_operation_audit.json) define state-continuing electrical
and electro-optical pulse sequences, common dark readout, multilevel separation,
gradual-update diagnostics, retention drift and supported ensemble evaluation.
The first normalized weight is explicitly derived from signed compact flat-band
shift; it is not channel conductance or a circuit-level in-memory computation.
Completed update-cycle counts are operating-history diagnostics, not physical
endurance or degradation predictions. Q0 adds no runtime/API or release-identity change.

Q1 is implemented: immutable electrical step/sequence and dark-read contracts,
fixed context/readout-bound weight references, owned initial-state declarations
and strict archives. Q1 declarations execute no pulse, read or weight evaluation.
Q2 is implemented: isolated backward-Euler electrical execution, audited dark
zero-dwell reads, retained physical prefixes and strict no-replay result archives.
Q3 is implemented: independent preparations from a common initial state, declared-order
separation margins, explicit interval assumptions and retained failures/missing levels.
Q4 is implemented: fixed-reference gradual-update metrics, explicit pulse-index
linearity/asymmetry definitions and fixed-spectrum optical sequences with matched
dark controls, optical budgets and retained unassessable/negative outcomes.
Q5 is implemented: independent dark retention probes of Q3 prepared levels,
fixed read/margin definitions, drift and crossing diagnostics, and isolated
manifest-bound ensembles for supported FG fractions with exact coverage counts.
Q6 is implemented: typed applied reports for Q2-Q5 results, retained normal/negative
outcomes, complete source evidence, CSV/Markdown views and strict no-integration
report bundles with tamper checks. Q7 is complete: additive API/archive review,
installed wheel/sdist gates, candidate/PR/main/tag checks and release publication
passed. Published stable identity: `1.8.0`, dated 2026-10-20; version DOI:
[10.5281/zenodo.23510004](https://doi.org/10.5281/zenodo.23510004). Evidence is recorded in the v1.8 checklist. P4B/P5B/P6B experimental
qualification remains deferred.

### v1.9.0: Phase R - Performance and interoperability

R0 is complete: source audit and exploratory profiles distinguish trajectory
integration/WKB costs from nested report restoration/validation. These are single
host observations, not an accepted speedup or benchmark campaign. No TCAD exports
are available; interoperability starts with vendor-neutral data requirements.

The [Phase R scope and acceptance sequence](performance_interoperability.md) and
[R0 audit](performance_interoperability_audit.json) retain the historical baseline.
R1/R2 are complete with reviewed Ubuntu/Windows Python 3.11/3.13 evidence on
`6034231`. R3 operation-scoped report validation reuse passed CI and Documentation
on `8c63a0a`. Its [paired acceptance review](report_restoration_optimization.md)
retains local evidence. R4 [vendor-neutral interchange contracts](interoperability.md)
passed CI on `6e7514b`. R5 [controlled comparisons](interoperability_comparison.md)
are implemented with explicit common conditions, tolerance checks, negative and
unavailable outcomes, and nine synthetic references; CI passed on `0796d4c`.
R6 [strict reports and bundles](performance_reporting.md) are implemented for
serial campaigns and comparisons, retaining source identities, all trials and
static projection checks. R7 is complete: v1.9.0 is published with an additive API
review, independently frozen v1.8 surface and installed archive gates; see the
[v1.9 checklist](v1_9_release_checklist.md). Candidate/PR/main/tag CI, Documentation and Release passed. Published 2026-10-26
from commit af16961c832aaa3c8009450534f59cfbbc7893ea; version DOI: 10.5281/zenodo.23664613. Scientific equivalence, reproducibility and failure provenance
must be preserved. Full co-simulation and larger device families are separate
scopes. The minor-version decision preserves all 140 published module surfaces;
no major contract/API break is identified. Published identity is
v1.9.0; experimental P4B/P5B/P6B qualification remains deferred.

Each phase follows scope/contracts, implementation, integration, validation,
applied reference, reproducible reports and exact-candidate release gates.

## Phase S: Explicit barrier profiles and transport diagnostics

S0-S7 are complete and published as v1.10.0. The [governing contract](barrier_transport.md)
and [source audit](barrier_transport_audit.json) retain the original checkpoints.
S1 owns profile/provenance declarations; S2 evaluates isolated action and attenuation;
S3 retains multilayer numerical/legacy comparisons, including negative evidence;
S4 adds explicit snapshot-bound direct inter-FG replacements; S5 separates parameter
sensitivity from numerical error; S6 provides strict isolated-action reports/bundles;
S7 records API compatibility, release and confirmed Zenodo archival.
Substrate injection replacement, TAT/image-force composition, automatic profile
generation, microscopic carrier supply and experimental qualification remain outside
this release. Published kernels/defaults are retained except the reviewed version literal.

## Delivered extensions and remaining research

| Direction | Delivered capability | Remaining boundary |
|---|---|---|
| Temperature properties | M/v1.4 anchored opt-in material profiles and thermal workflows | Broader measured parameter coverage and additional material laws |
| Broadband/multispectral optics | N/v1.5 explicit spectra and sequential single-pass attenuation | Measured spectra admission, coherent/full-wave stack propagation and improved matrix/effective-medium response |
| Strain and confinement | O/v1.6 hydrostatic strain-induced optical shifts and spherical kinetic confinement diagnostics | General strain, finite/interacting confinement, field-dependent absorption, Stark shifts and state filling |
| Independent calibration | P/v1.7 data/fit/holdout infrastructure and numerical diagnostics | Admitted independent experimental data; P4B/P5B/P6B qualification |
| Multilevel/neuromorphic | Q/v1.8 pulse sequences, readout-derived proxies, retention/ensemble diagnostics | Physical conductance/current models, circuit MAC, learning rules and degradation/endurance models |
| Performance/interoperability | R/v1.9 scoped restoration optimization, serial measurements and vendor-neutral comparisons | Additional measured optimizations/backends, actual external exports and higher-fidelity coupling |
| Transport/barriers | J opt-in TAT/image-force corrections; S/v1.10 explicit profiles, isolated action, scoped inter-FG integration and reports | Microscopic supply/statistics, broader physical coupling and larger device families require separate contracts |
| Uncertainty | H/K/L bounded propagation, stochastic ensembles and MODEL variability | Broader hierarchical/correlated uncertainty with explicit contracts |

Future work must not reintroduce delivered functionality as an unqualified
roadmap item. Experimental photo-capture calibration and device qualification
remain data-dependent; synthetic examples do not satisfy those gates.

## Roadmap principles

Future development should continue to follow four project rules:

1. validated electrical and optical baselines must not change silently;
2. new model parameters must include units, provenance, calibration status, and applicability range;
3. new physics must include focused unit tests and end-to-end validation;
4. compact-model predictions must be clearly distinguished from experimentally calibrated results.

## Stability preparation from published v0.14.0

Local API/result/archive/default/distribution reviews and the archival/citation
policy are recorded in the [v1.0 readiness consolidation](release_readiness.md).
The stable API, scientific scope and citation policy are approved, and the full
regression, strict documentation, clean-distribution and remote Actions gates
all passed. The preparation branch was promoted to `main` for v1.0.0.

Historical v1.0 preparation is complete. Current published identity: `1.11.0`,
dated 2026-11-05; S7 is complete. Version DOI: 10.5281/zenodo.23973765.

## S5 controlled action sensitivity

S5 is implemented as [isolated sensitivity controls](barrier_sensitivity.md):
separate thickness, potential-energy, mass and incident-energy sweeps, a factorial
thickness/energy design, independent Decimal references and same-profile subdivision
checks. All 31 rows are retained, including underflow and one unavailable numerical
failure. This does not establish device current, physical uncertainty or optimal design.
S4 attachment rules and published defaults remain unchanged. S6 reports/bundles
are implemented and S7 is complete in published v1.10.0.

## S6 isolated action reports

S6 implements [strict barrier reports and bundles](barrier_reporting.md), retaining
original S2 requests/results, caller settings/references, all failures and negative
comparisons. Deterministic projections and manifests are checked on restoration,
without simulator/provider replay. S4 transport histories remain outside this
isolated-action schema. S7 compatibility and release review is complete for v1.10.0.

## S7 preparation and v1.10 target

S7 preparation selects v1.10.0 as an additive minor target: four new module-qualified
APIs with 16 exports, retaining all 146 published v1.9 sources/defaults. The
[release checklist](v1_10_release_checklist.md) and [API review](v1_10_api_review.json)
pin compatibility and the original clean S6 synthetic archive. Preparation kept
identity 1.9.0; the final v1.10.0 candidate, PR/main/tag gates and publication
subsequently passed. S7 is complete; original capture identities are unchanged.

## Published v1.10.0 - S7 is complete

Published 2026-11-05 at tag v1.10.0, commit
`ba1b9ea9563f3786fb4af96215606b103a2925a2`, after successful candidate/PR/main/tag
checks. Main CI 41984009951, Documentation 41984009977, tag CI 41990896215 and
Release 41990896217 succeeded. Wheel and sdist are published. Confirmed version DOI:
[10.5281/zenodo.23973765](https://doi.org/10.5281/zenodo.23973765).
Historical v1.9 fixtures and the original S6 archive retain their identities.
Independent experimental qualification remains deferred. Metadata closure commit
46ec695 passed CI 42000134152 and Documentation 42000134173. The release tag and
assets remain unchanged; this later documentation consolidation needs its own CI.

## Phase T: finite-barrier confinement (T0)

T0 defines the [finite spherical-well scope](finite_confinement.md) and
[source/literature audit](finite_confinement_audit.json) after clean documentation
commit b9ede096aa6c1e6f1094ebbab375f5d32db65d6b. The first target is an isolated
single-carrier l=0 ground state with finite exterior potential, separate inside/
outside masses and the full radial envelope matching condition. No-bound-state
outcomes must remain distinct from numerical failures. Pair corrections and
optical integration follow only after explicit acceptance gates; no Coulomb,
multiband or material qualification is implied. T1-T7 are defined in that scope.
No new API, solver, preset or release version is introduced by T0. Latest published
stable is v1.11.0; independent experimental P4B/P5B/P6B remain deferred.

T1 adds the isolated request, per-input evidence and prospective numerical policy.
T2 implements isolated ground-state evaluation and validates it against independent
roots and a refined radial grid. T3 adds a controlled comparison of finite and
infinite barriers, with separate radius, depth and mass sweeps and explicit
unavailable pair sums. T4 adds opt-in Ge optical composition with one
confinement term per transition. T5 compares single-wavelength and single-layer
spectral responses, with separate grid refinement and input sensitivity.
T6 adds strict isolated finite-well reports and reproducibility bundles.
T7 covers compatibility checks and the release decision.
The [T7 release checklist](v1_11_release_checklist.md) records the Phase T7 release. v1.11.0 was published 2026-11-16 from
commit `77c4c982084383791511eb45fa128974e26b0044`. Version DOI [10.5281/zenodo.24273310](https://doi.org/10.5281/zenodo.24273310).

## Phase U: electron–hole Coulomb interaction (U0)

[U0](electron_hole_coulomb.md) defines the first-order direct Coulomb correction
for two bound finite-well states under uniform dielectric screening. U1 adds
the isolated evaluator, independent radial quadrature checks and a tail bound.
U2 compares the direct energy shift with the continuum separation and
records the limits of this diagnostic for optical applicability.
U3 resolves the excitation scale in the equal-mass controls and checks the
total orbital angular momentum zero sector.
U4 evaluates single-carrier bound 2s couplings and their channel-specific
mixing amplitudes and second-order energy contributions.
U5 evaluates the first bound 1p electron–hole pair coupled to total
orbital angular momentum zero, with angular and radial validation.
U6 adds owned direct Coulomb reports and bundles with source reconstruction,
retained negative outcomes and deterministic projection checks.


## U7 release preparation

The [v1.12 checklist](v1_12_release_checklist.md) defines an additive release
target with two new module-qualified APIs and four exports. Preparation kept
the published 1.11.0 identity; the published release identity is 1.12.0. Source hashes retain the full published package;
installed wheel and sdist checks exercise U6 reconstruction and negative outcomes.
Optical integration and experimental qualification remain outside this release scope.


## Published v1.12.0 - Phase U7 complete

Preparation commit `e24cb9b8e745f8b85329e86a932ca4d33a43c53b` passed
[CI](https://github.com/ocojocaru/NCMemSim/actions/runs/45841636883) and
[Documentation](https://github.com/ocojocaru/NCMemSim/actions/runs/45841671830).
The published release adds two module-qualified APIs with four exports for isolated
direct Coulomb evaluation and source-verified reports. Only the reviewed package
version literal changes in the 154 retained published modules. The
[release checklist](v1_12_release_checklist.md) records successful candidate,
PR, main and tag gates. Latest published stable is v1.12.0, dated 2026-12-04.
Version DOI: [10.5281/zenodo.24834624](https://doi.org/10.5281/zenodo.24834624). Qualified optical integration,
complete pair convergence and experimental device qualification remain deferred.
The stored-charge sign and occupancy normalization require a separate review
before physical-voltage comparisons; the isolated Coulomb evaluator is unaffected.


## Signed electron charge correction (development)

Development identity is `1.13.0.dev0`. The [charge convention review](signed_charge_convention.md)
records signed physical charge, consistent potential/field direction,
density-weighted transport conservation and archive migration limits. Latest
published stable remains v1.12.0. No new release or calibration is claimed.
