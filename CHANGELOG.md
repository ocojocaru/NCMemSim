# Changelog

All notable changes to NCMemSim are documented in this file.

## Unreleased

- Reduce transport population roundoff with direct density-weighted electron
  counts and compensated reductions; keep the existing J5 conservation bound.

- Correct physical electron charge to `rho=-2*q*N_eff*m` while retaining normalized m.
- Enforce `E=-dphi/dz`, external field boundaries without charge double counting,
  default centroid weighting for all FG counts, and physical TAT energy slopes.
- Close backward-Euler electrostatic feedback at the new charge state, with
  bounded iteration and explicit non-convergence.
- Conserve density-weighted electron populations in direct, TAT and profile transport.
- Mark new evidence `signed-electrons-v1`; keep published artifacts and their
  release-contract tests isolated on the original source. Numerical trajectories
  require recalculation; this is not an experimental recalibration.

## 1.12.0 - 2026-12-04

Phase U7 is complete. Published after successful candidate, PR, main and tag
checks, with wheel and source distribution assets. Version DOI
[10.5281/zenodo.24834624](https://doi.org/10.5281/zenodo.24834624).

Phase U adds isolated direct Coulomb diagnostics and reproducible reports.
Optical applicability, experimental qualification and the legacy charge convention
remain separate reviews; no new physical-voltage qualification is claimed.

- Prepare Phase U7 additive API review and installed Coulomb bundle gates for v1.12.0.

- Add strict direct Coulomb reports and deterministic bundles with full source reconstruction.

- Add the bound electron–hole 1p pair Coulomb channel coupled to total orbital angular momentum zero.

- Add bound 1s-to-2s Coulomb matrix elements and channel-specific perturbation diagnostics.

- Resolve the excitation gap and total orbital angular momentum zero sector for the equal-mass Coulomb controls.

- Add a synthetic Coulomb perturbation scale study using carrier continuum separations.

- Add an isolated first-order electron–hole Coulomb correction under explicit uniform screening.

## 1.11.0 - 2026-11-16

Phase T is published. Version DOI [10.5281/zenodo.24273310](https://doi.org/10.5281/zenodo.24273310).

- Prepare v1.11.0 with Phase T API compatibility and installed-bundle checks.

- Add Phase T6 strict finite-well study reports and deterministic bundles
  with carrier outcomes, pair sums, analytic references and diagnostic replay.

- Add the Phase T5 synthetic Ge optical and single-layer spectral study,
  separating wavelength-grid refinement from confinement parameter sensitivity.

- Add the Phase T4 opt-in Ge optical context for explicit finite-well
  electron and hole pairs, with per-transition replacement of O3 confinement.

- Add the Phase T3 synthetic finite/infinite spherical-well study with
  separate radius, depth and mass sweeps and explicit unavailable pair sums.

- Add the Phase T2 isolated finite spherical-well ground-state evaluator,
  threshold classification, bracketing diagnostics and exterior normalization.

- Add Phase T1 single-carrier finite-well declarations, per-input evidence
  and a versioned numerical acceptance policy for the T2 ground-state solver.

- Define Phase T0 finite-barrier spherical confinement scope, source/literature
  audit, mass-discontinuity matching and staged validation requirements.
  No solver, API, material preset, simulator change or release-version selection.

- Consolidate documentation against published v1.10.0: current capability map,
  delivered/research roadmap, explicit default/opt-in boundaries and scoped
  historical evidence. No runtime, parameter, archive or release-identity change.

## 1.10.0 - 2026-11-05

Published after successful candidate/PR/main/tag CI and Release checks.
Version DOI: [10.5281/zenodo.23973765](https://doi.org/10.5281/zenodo.23973765). S7 is complete.
Independent experimental qualification remains deferred.

- Prepare Phase S7 v1.10 additive API/source compatibility review, frozen S6
  regression archive and installed-distribution gates. Package/citation identity
  was retained at 1.9.0 during preparation; the final candidate uses 1.10.0.
  No publication is claimed.

- Add Phase S6 owned isolated barrier reports, strict source/summary restoration,
  retained failed/mismatched/unavailable cases and deterministic JSON/Markdown/CSV
  bundles with manifest and projection verification; no simulator/provider replay.

- Add Phase S5 isolated barrier sensitivity and factorial thickness/energy controls,
  independent Decimal references, subdivision invariance and complete failure accounting.
  No transport default, material law or experimental qualification changes.

- Add Phase S4 snapshot-bound opt-in direct inter-FG profile replacements,
  explicit physical-layer/contact/length checks, preserved legacy diagnostics,
  link-local numerical failure accounting and the existing conservative update.
  Disabled paths retain the published baseline. Substrate injection, TAT/image-force
  composition, automatic field-to-barrier laws and new microscopic current models
  are outside this first integration.

- Add Phase S3 controlled multilayer references: discontinuities and mass steps,
  segment splitting, same-energy reversal, energy-zero and mass-scaling invariants,
  published-kernel comparisons and nonlinear-profile refinement. Retain the
  near-flat published TAT mismatch, direct-kernel floor and unresolved profile-grid
  error as evidence; do not change any transport kernel or physical parameter.

- Add Phase S2 isolated positive-segment WKB action evaluation with stable
  near-flat algebra and scaled products, finite action/exponent/log-transmission
  diagnostics, explicit transmission underflow and retained numerical failures.
  Source-linked results retain accepted original values within a fixed narrow
  cross-platform roundoff budget; no device current or simulator attachment.
  Use unique model/thermal probe directories to avoid reused-PID collisions
  between installed wheel and sdist checks.

- Add Phase S1 owned electron barrier provenance, segment/profile and inert
  evaluation-request contracts, explicit signed eV-to-J conversion, energy-reference
  and reversal rules, equation review and installed-distribution probes. Preserve
  all 146 published v1.9 source modules with an independently pinned source/surface
  baseline; no WKB evaluator or simulator attachment is introduced.

- Define Phase S0 explicit barrier-profile and transport diagnostic scope, with a
  source-hashed audit and conditional S1-S7 acceptance sequence. No runtime or
  material parameter changes; next version remains provisional.
- Reconcile post-v1.9 roadmap and vision: distinguish published M/N/O/Q/R
  capabilities from remaining research and deferred experimental qualification.

## 1.9.0 - 2026-10-26

Published release; candidate/PR/main/tag CI, Documentation and Release passed.
R7 is complete. Version DOI: 10.5281/zenodo.23664613. Concept DOI remains separate.
The latest published stable is 1.9.0; experimental qualification remains deferred.

- Prepare Phase R7 for target v1.9.0: independently freeze all 140 published
  v1.8 module surfaces, review six additive modules/20 exports and retain a strict
  five-campaign/nine-comparison preparation archive. Add source/API/archive and
  installed-distribution gates. Final candidate identity is 1.9.0; the preparation
  report retains its original 1.8.0 source identity.

- Add Phase R6 strict static serial-campaign archives and combined performance/
  interchange reports. Recompute source-linked comparisons, trial accounting and
  statistics; preserve failures, unavailable results and separate timing/memory
  groups. Add deterministic JSON/Markdown/CSV bundles with strict restoration and
  coherent-tamper rejection, without solver replay or new qualification claims.

- Add Phase R5 source-bound comparisons with explicit common conditions,
  row/grid alignment and reference-relative tolerances. Preserve signed residuals,
  negative/unavailable outcomes and excluded-row denominators. Add nine synthetic
  interchange/comparison controls and installed wheel/sdist probes; no TCAD
  agreement, experimental qualification or new solver optimization is claimed.

- Add Phase R4 owned simulated-data source/dataset/mapping contracts, strict JSON
  interchange, explicit dimensional and area conversions, retained original values
  and exclusions, and unavailable outcomes for missing conditions. No external
  TCAD agreement or experimental qualification is claimed. Freeze the recurring
  R3 comparison at its accepted commit; current-package gates remain active.

- Add Phase R3 bounded operation-scoped reuse of immutable validated multilevel
  source JSON, avoiding duplicate source reconstruction inside one report restore.
  Preserve changed-source validation, rejection gates and exact scientific/archive
  projections. Add paired committed-baseline timing/native-memory comparisons and
  cross-platform gates; no solver, physics, public signature or schema change.

- Add Phase R2 fresh-process serial campaigns with bounded worker timeouts,
  complete warmup/measurement/failure records, environment/source capture and
  full-payload serial repeatability checks. Cover 15 controlled workloads,
  paired time-step diagnostics, separate native process memory observations,
  installed wheel/sdist probes and cross-platform CI evidence collection.
  No solver optimization, accepted speedup or new scientific qualification.

- Add Phase R1 immutable workload, measurement protocol, environment and trial
  declarations with strict JSON restoration and explicit failure/memory accounting.
  Add workload-bound numerical equivalence with observable-specific tolerances,
  exact provenance and retained negative/unassessable outcomes. No benchmark
  executor, optimization, accepted speedup or TCAD qualification is introduced.

- Define Phase R0 performance/interoperability scope, source audit and exploratory
  trajectory/report-restoration profiles. Plan R1-R7 with numerical equivalence,
  representative baseline trials, failure provenance and vendor-neutral data
  requirements. No runtime/API, physics, archive, package/citation version,
  accepted speedup or external TCAD qualification changes.

## 1.8.0 - 2026-10-20

Published release; candidate/PR/main/tag CI and Release passed. Q7 is complete.
P4B/P5B/P6B experimental qualification remains deferred. Version DOI: 10.5281/zenodo.23510004.

- Prepare Phase Q7 v1.8 API/archive review and installed-distribution gates:
  freeze eight additive multilevel modules, capture an explicitly pre-identity
  package-1.7.0 archive and add isolated wheel/sdist restoration, deterministic
  reexport and projection-tamper probes. Published identity is 1.8.0;
  verified release and Zenodo archival close Q7 without changing scientific scope.

- Add Phase Q6 typed multilevel reports spanning Q2-Q5 electrical/optical
  trajectories, separation, updates, retention and supported ensembles. Export
  complete source JSON, scalar observation/metric/failure CSV views, Markdown
  summaries and strict SHA-256 bundles with static source/projection checks.
  Include an applied normal/negative reference; preserve undefined outcomes and
  source-specific denominators without pooling or experimental qualification.

- Add Phase Q5 independent dark retention probes of Q3 prepared levels, fixed
  read references and margins, signed drift, order-crossing diagnostics and
  explicit endpoint/failure coverage. Add isolated manifest-bound ensembles for
  supported FG electrically-active/NC-volume fractions, zero-variation controls
  and exact requested/assessed denominators. No weight-reference rebinding,
  cycle-noise, lifetime, endurance or manufacturing-yield inference.

- Add Phase Q4 fixed-reference gradual-update analysis with named pulse-index
  linearity and paired magnitude-asymmetry definitions, explicit assessability,
  raw updates and unclipped weight proxies. Add owned fixed-spectrum optical
  sequences, matched dark controls, completed-step optical budgets and strict
  static archives. Retain wrong-direction synthetic outcomes without favourable
  scores; no conductance, experimental qualification or total programming-energy claim.

- Add Phase Q3 independent level preparation and declared-order separation
  analysis, explicit interval assumptions, partial/failure accounting and strict
  source-linked archives. Add a synthetic electrical reference and timestep
  refinement checks; no experimental capacity or conductance claim.

- Add Phase Q2 isolated electrical sequence execution with explicit backward
  Euler stepping, original physical-state continuation, audited dark zero-dwell
  reads, static source-linked result restoration and retained physical prefixes
  on setup/step/read failure. No weight evaluation or experimental qualification.

- Add Phase Q1 immutable electrical pulse-step/sequence declarations, common
  dark readout policy, context-bound weight-reference mapping and owned initial
  state requests with strict archives and hashes. No sequence execution,
  conductance mapping or experimental qualification is introduced.

- Define Phase Q0 multilevel and neuromorphic operation scope, source audit,
  explicit pulse/read/weight-proxy boundaries and Q1-Q7 acceptance sequence;
  no runtime, calibration or release-identity change. Enable CI/documentation
  for the planned v1.8 development branch.

## 1.7.0 - 2026-10-12

- Prepare final identity for calibration infrastructure and synthetic numerical
  diagnostics; experimental qualification remains deferred (P4B/P5B/P6B).
  Published after verified candidate/PR/main/tag CI and Release; author-confirmed
  version DOI 10.5281/zenodo.23316663 recorded after publication. P7 is complete.

- Preserve verified spectral archive observations across platform libm roundoff:
  exact source/path/schema checks, derived binary64 comparisons bounded to
  16 ULPs, incident-scale cancellation residual checks and unchanged archive hashes.

- Prepare Phase P7 pre-identity API/archive and installed-distribution gates
  for the approved v1.7 infrastructure/numerical scope; experimental P4B/P5B/P6B
  remain deferred and package/citation identity remains published v1.6.0.

- Add approved Phase P6A owned numerical-study/report contracts, deterministic
  six-file OM-2 bundles, strict byte/source verification and retained synthetic
  scope/failures; preserve P5A archive format and leave P6B measured reports conditional.

- Add approved Phase P5A assumed OM-2 timestep/sensitivity reference, retained
  zero-photo and out-of-range controls, power/capture confounding check and
  strict no-replay study restoration; P5B measured validation remains conditional.

- Add assumed Phase P4B OM-2 sequence contracts, state-continuing endpoint holds
  and dark sweeps, signed common-capacitance crossings, matched-dark controls
  and strict partial-failure archives; PDFs-only diagnostics do not qualify
  measured devices or introduce substrate photo-response physics.

- Review the supplied CAS2017 and reference-48 full texts for P4B; preserve
  reported FG permittivity 16.4, flag the possible capacitance decimal error
  separately and retain protocol/parameter-transfer and acquisition gaps.

- Document Phase P4B Palade2018 OM-2 comparison protocol, full-text/source
  identity, selected candidate digitization and unresolved measurement/substrate
  photo-response gates; no experimental admission or runtime change.

- Add Phase P4A owned device/photo experiment and sample-plane delivery
  contracts, fixed-input illuminated/matched-dark predictions, signed charge/VFB
  contrasts and original-state read-roundoff audit; no experimental qualification.

- Add Phase P3 frozen optical holdout plans/criteria and fixed-parameter
  evaluation, source-leakage rejection and retained unassessed/failed outcomes;
  passing diagnostics do not promote calibration.

- Add Phase P2 owned pure-Ge direct/Urbach training-fit specification/context,
  explicit standard-error/GLS objectives, retained optimizer failures and strict
  no-replay result archives; synthetic recovery is not experimental calibration.

- Add Phase P1 immutable acquisition/uncertainty/data-package/split/gap contracts,
  retained overlap and missing-evidence outcomes, and a source-linked review gate;
  no new independent dataset or calibrated parameter is admitted.

- Define Phase P0 repository/literature data audit, acquisition/independence and
  uncertainty requirements, and conditional P1-P7 scope; no runtime, fitting or
  calibration-status change.

- Record the v1.6.0 Zenodo DOI and close O7 without moving its release tag or replacing assets.

- Prepare Phase O7 v1.6.0.dev0 structural API review, retained release fixtures,
  frozen development report and installed distribution/CI gates.

- Add Phase O6 strict structural reports retaining profiles, thermal/spectral
  owners, complete pulse states, runtime and failures; deterministic seven-file
  bundles rebuild projections without optical, solver or RNG replay.

- Add Phase O5 controlled structural optical references with isolated mechanism
  comparisons, spectral/time refinement, layer photon/power budgets, geometry
  and multi-FG controls, zero capture and retained out-of-domain failures.

- Add Phase O4 owned structural optical/spectral contexts, explicit FG and device
  radius binding, separate thermal/strain/kinetic contributions, recomputed
  absorption, stale-sample rejection and a source-retaining N4 pulse adapter.

- Add Phase O3 standalone spherical kinetic confinement gap shifts with explicit
  electron/hole contributions, radius/mass/J-eV conventions, strict source-linked
  results and independent Decimal/inverse-square reference with retained failures.

- Add Phase O2 standalone hydrostatic strain-induced optical gap shifts with
  explicit unstrained baseline/provenance, signed contributions, domain/numerical
  checks and an independent Decimal reference retaining three deliberate failures.

- Clarify O1 terminology: HydrostaticStrainGapShiftProfile describes an optical
  transition-gap shift caused by hydrostatic strain; explicit deformation-potential
  field and unpublished schema/law identifiers replace the ambiguous gap wording.

- Add Phase O1 immutable structural evidence, separate hydrostatic/radius domains
  and Gamma/L strain/confinement profile contracts, strict archives and synthetic
  parameter-review gates; no evaluation law or physical preset is supplied.

- Define Phase O0 source audit, separate strain/confinement scope and O1-O7
  acceptance sequence for v1.6; no runtime/default/API or citation identity change.

- Record the author-confirmed v1.5.0 Zenodo DOI and close N7 after verified publication; adapt identity gates without moving the release tag or changing assets.

## 1.6.0 — 2026-10-08

- Add explicit Ge Gamma/L hydrostatic strain-induced optical gap shifts and
  spherical kinetic confinement diagnostics with separate electron/hole terms.
- Add owned structural optical/spectral composition, controlled numerical
  references and strict structural reports/reproducibility bundles.
- Retain existing stable, MODEL, thermal and spectral contracts. Parameters and
  additive policy remain ASSUMED; no material/device calibration is claimed.
- Publish v1.6.0 and record author-confirmed Zenodo DOI 10.5281/zenodo.23235484; close O7 after verified main/tag CI and Release.

## 1.5.0 — 2026-10-06

- Prepare Phase N7 v1.5.0.dev0 API/source review, retained stable/MODEL/thermal
  contracts, frozen spectral archive and installed distribution/CI gates.
  Citation retains published v1.4.0; final release approval remains pending.

- Add Phase N6 source-linked spectral stack/pulse/failure reports, complete stored
  states and input/runtime provenance, undefined-value accounting, strict restoration
  without optical/workflow/RNG replay and deterministic six-file bundles.

- Add Phase N5 synthetic equal-power mono/multispectral/broadband reference for
  one/two/three FGs, spectral and pulse refinement audits, dark/zero-capture/passive
  and fixed-source thermal controls, and retained deliberate domain/path failures.

- Add Phase N4 owned spectral/thermal contexts, explicit sequential photo-rate
  simulator adapter and illuminated pulse/dark-read protocol, bounded capture
  mapping, drift rejection and timestep/charge-photon audits.

- Add Phase N3 explicit ordered single-pass spectral paths, transmitted-source
  handoff, complete device-layer binding, passive/FG loss accounting and strict
  sequential result restoration; legacy simulator optics remain unchanged.

- Add Phase N2 source-linked single-layer spectral absorption, explicit owned
  floating-gate model sampling and wavelength domains, power/photon balances,
  numerical convergence checks and strict restoration without optical replay.

- Add Phase N1 immutable spectral evidence, absolute/relative wavelength tables
  and discrete optical lines, explicit normalization, exact source photon moments
  and strict canonical archives; legacy optics and simulator behavior are retained.

- Define Phase N0 broadband/ordered-stack audit and N1-N7 scope/acceptance
  sequence for v1.5.0; no runtime/default/API or citation identity change.

- Record the author-confirmed v1.4.0 Zenodo DOI in citation/docs and close M7 after verified publication; adapt identity gates to the published state. Release tag and assets are unchanged.

## 1.4.0 — 2026-10-02

- Opt-in, anchored Si gap/intrinsic-density and bulk-Ge Gamma/L/phonon profiles,
  isolated thermal simulator contexts and controlled Si/Ge reference audits.
- Thermal deterministic and paired MODEL DTCO with retained domain/metric
  failures, explicit scientific limits and existing population denominators.
- Source-linked thermal run/report contracts and deterministic strict bundles
  restored without workflow, transport or RNG replay.
- Reviewed additive API, retained stable contracts, frozen archives and
  supported-Python installed-distribution release gates.

Historical implementation milestones for this candidate follow.

### Phase M7 - v1.4 candidate API review and release gates

- Prepare development identity 1.4.0.dev0 while retaining the published v1.3.0
  citation, specific DOI and separate Concept DOI.
- Review the four additive thermal modules, Simulator integration, retained
  stable API, coefficient scope and historical evidence without release approval.
- Add a frozen thermal report archive and installed wheel/sdist probes for
  profile anchors, domain failures, nested restoration and deterministic bundles.
- Wire candidate review and supported-Python distribution checks into CI;
  retain historical v1.3 identity tests against explicit published snapshots.

### Phase M6 - strict thermal reports and reproducibility bundles

- Archive explicit thermal run requests, initial states, protocols, runtime,
  resolved properties, observations and failures in immutable source contracts.
- Rebuild deterministic and MODEL analysis projections from stored evidence;
  preserve domain/metric failures, infeasibility and undefined empty statistics.
- Export six deterministic JSON/Markdown/CSV bundle files with strict nested
  restoration, complete membership checks and tamper rejection.
- Restore without workflow execution or random sampling; distinguish stored
  observations and declared numerical audits from independently verified physics.

### Phase M5 - thermal DTCO and MODEL transport integration

- Resolve every candidate on the existing DEVICE temperature axis from explicit
  thermal reference physics and profiles without mutating nominal inputs.
- Add an owned thermal/MODEL envelope and simulator with complete transport
  configuration identity, drift rejection and fail-fast optional mechanisms.
- Compare deterministic and paired density-population DTCO references with
  declared optical constraints, numeric audits and preserved K/L denominators.
- Retain domain failures, metric failures and infeasible samples distinctly;
  preserve original M2, K/L archives and fixed TAT parameter assumptions.

### Phase M4 - controlled bulk-Ge thermal optical reference

- Compare legacy, gap-only, phonon-only and coupled Gamma/L optical controls
  on an explicit 250/300/350 K wavelength grid and illuminated program/read cases.
- Audit Beer-Lambert photon accounting, capture-rate conversion, timestep
  refinement, dark/zero-capture controls and reference-temperature compatibility.
- Keep provisional absorption coefficients fixed and room-temperature GeSn
  near-edge evidence separate from conditional bulk-Ge thermal predictions.

### Phase M3 - controlled Si electrical and retention reference

- Add a reproducible 250/300/350 K Si-substrate reference comparing legacy,
  gap-only, density-only and coupled modes from independently resolved contexts.
- Run explicit electrical program/read and zero-bias retention protocols with
  fully declared synthetic geometry, barrier and kinetic assumptions.
- Audit 64/128/256-step convergence and paired thermal program contrasts;
  verify probability mass and the open-substrate charge budget independently.
- Preserve the existing normalized occupancy/charge convention and distinguish
  numerical acceptance from temperature calibration or lifetime prediction.

### Phase M2 - isolated thermal resolution and simulator contexts

- Snapshot nominal device/material metadata, core physics overrides and explicit
  optical configurations in separately versioned, immutable thermal contexts.
- Resolve Si gap/ni and per-FG optical Gamma/L/phonon controls from one device
  temperature; recover nominal reference values and preserve unrelated parameters.
- Add an owned thermal simulator through a private optical evaluator hook;
  retain existing Simulator signatures and reject drift from a resolved context.
- Restore contexts strictly and recompute all resolved values and hashes;
  retain legacy I/K/L archives and explicitly reject unsupported runtime engines.

### Phase M1 - anchored temperature contracts

- Add opt-in typed Si gap/intrinsic-density and Ge Gamma/L gap profiles with
  exact reference recovery, mandatory applicability and separate source evidence.
- Review Varshni Table I coefficients, preserving the Si exciton convention;
  require explicit baseline anchors and ASSUMED operating ranges.
- Reject invalid domains, unsupported carrier assumptions and nonfinite outputs;
  restore owned profile archives strictly with deterministic content hashes.
- Enable v1.4 development-branch CI/docs; defer simulator integration to M2.

### Phase M0 - temperature audit and scope

- Audit existing electrical, charging and optical temperature behavior against
  the v1.3 release baseline; store source hashes and numerical diagnostic controls.
- Freeze opt-in Si substrate gap/intrinsic-density and bulk-Ge optical Gamma/L
  gap families, anchored laws, applicability/provenance and context ownership.
- Plan M1-M7 contracts, isolated resolution, references, DTCO, reports and gates;
  defer unsupported GeSn profiles and preserve current defaults and archives.

## 1.3.0 — 2026-10-01

### Phase L7 - candidate compatibility and release preparation

- Prepare final 1.3.0 package/citation identity; retain the reviewed development provenance and historical release evidence.
- Review the additive module-qualified MODEL API and unchanged stable ensemble exports.
- Enable development-branch/PR CI and docs checks; preserve main-only Pages deployment.
- Extend installed wheel/sdist probes with strict MODEL restoration, all-failed
  accounting and deterministic report bundles; constrain documentation to MkDocs <2.
- Preparation commit 3054c8e passed all six Python 3.11-3.13 CI jobs and documentation.
- Final candidate, main and tag CI passed; publish v1.3.0 wheel/sdist from commit 4319cbc899191bd1cafbd79c4a7df20c1d490d10.
- Record Zenodo version DOI 10.5281/zenodo.23079171 in a subsequent citation/documentation commit without moving the release tag.

### Phase L6 - authoritative MODEL reports and reproducibility bundles

- Restore L5 study/eligibility/Pareto archives strictly and recompute all derived
  projections, exclusions, denominators and fronts from validated nested sources.
- Add immutable, separately versioned MODEL reports with complete attempted
  populations, optional DTCO linkage, scientific limits and supplemental evidence.
- Export authoritative JSON, Markdown and three CSV tables with a hash manifest;
  refuse existing targets and verify deterministic regeneration on bundle loading.
- Reject rehashed nested/projection tampering, malformed JSON and invalid bundle
  structures without resampling or rerunning physics.
- Add a stored-L5 report example retaining three designs, 48 attempts, numerical
  audits and the original scientific limitations; L7 release gates remain pending.

### Phase L5 - explicitly linked MODEL variability DTCO

- Link deterministic design points to declared MODEL executions and source
  population identities; reuse K scalar, constraint and objective contracts.
- Preserve scalar denominators, explicit eligibility/undefined precedence,
  exact Pareto fronts, tied designs and every excluded design with its reason.
- Reject duplicate design identities and incompatible assessment/workflow/policy
  definitions without changing stable K imports or archive schemas.
- Add a real three-thickness, paired-density transport reference with candidate
  baseline identities, independent nominal solves and timestep audits.
- Preserve synthetic-distribution, finite-grid and unresolved-dynamic-spread
  limits; generic report restoration/export remains L6.
- Fix constant-population quantile roundoff by retaining equal endpoints exactly.

### Phase L4 - MODEL population analysis and failure accounting

- Reuse Phase K metric/constraint and complete-case population-statistics rules
  for stored MODEL execution without rerunning physics or converting K archives.
- Preserve every attempt, source identity and original failure stage; distinguish
  metric failures from execution failures and assessed infeasible outcomes.
- Retain explicit counts, fraction denominators, source cohorts and optional
  nominal mean/median comparisons, including all-failed and singleton cases.
- Add strict source-linked analysis restoration that recomputes derived values
  and rejects tampering even with a recalculated outer hash.
- Validate the real L3 reference without extending its scientific claims;
  regenerate the current API inventory while keeping stable release evidence.

### Phase L3 - controlled TAT-density variability reference

- Add a seeded 16-member assumed lognormal density study using the J5 trap,
  geometry and image-force baseline through real Phase L execution.
- Retain independent nominal, zero-variation and paired disabled-TAT controls,
  mechanism-resolved rates/fluxes and closed fixed-field redistribution evidence.
- Audit 4/8/16/32-step integration at nominal and sampled density extremes,
  with explicit conservation, transfer-cap and occupation-difference gates.
- Preserve the negative numerical interpretation: occupation variability is
  below the observed refinement difference; initial TAT rate is the primary
  observable, without calibration, process-yield or converged-tail claims.
- Export complete reference evidence without overwriting existing targets;
  generic population analysis/report bundles remain L4/L6.

### Phase L2 - isolated MODEL sampling, realization and execution

- Reuse Phase K scalar and Gaussian-copula kernels in separately versioned
  MODEL manifests, with authoritative stored samples and strict restoration.
- Apply mixed DEVICE/OPERATING and density bindings to independent candidates;
  reconstruct complete TAT configurations before enabled-spec validation.
- Preserve unchanged nominal provenance; mark changed sampled densities ASSUMED
  rather than inheriting nominal experimental-calibration status.
- Add ordered execution snapshots, explicit workflow identity, isolated failure
  stages and strict result integrity checks without altering Phase K archives.
- Verify zero-variation real-transport equality, preserved direct contribution
  and density-sensitive TAT integration; scientific references remain L3.

### Phase L1 - inert MODEL/TAT variability contracts

- Add explicit link/species density bindings and provenance-aware density variables.
- Add strict transport-model context and device/protocol-linked study definitions
  with new schema identities; preserve Phase K v1 archives and MODEL rejection.
- Reuse existing trap/image-force configuration validation without sampling,
  model mutation or execution; L2 integrates realization separately.
- Regenerate the current source API inventory for the provisional additive module;
  keep historical stable proposals/reviews and package version unchanged.

### Post-v1.2 planning and Phase L0

- Establish the density-first MODEL/TAT variability planning contract for v1.3.0.
- Define M/N acceptance targets and indicative O-R milestones.
- Consolidate completed Phase K status and the software trajectory.
- Keep package identity 1.2.0 and all historical release evidence unchanged;
  this documentation step adds no runtime capability.

## v1.2.0 - 2026-09-30

### K7d - v1.2.0 publication metadata and release gate closure

- Finalize `CITATION.cff`, README and documentation status for the `v1.2.0`
  release with release date `2026-09-30`.
- Record that the exact K7c candidate
  `62b1c4917bee57aa3120cd0e0fff32b0df10d221` passed the local final-candidate
  gates, branch CI/Documentation, and `main` CI/Documentation before this
  metadata-only publication commit.
- Preserve the v1.0/v1.1 and K7a/K7b/K7c records as historical provenance; K7d
  changes no scientific model, public API, or numerical behavior.
- Require CI and Documentation to pass on this final metadata commit before
  creating tag `v1.2.0`.

### Phase K - stochastic nanocrystal ensembles and device variability

- Add immutable stochastic-variable and distribution contracts, deterministic
  PCG64-based sampling, authoritative sample manifests, and explicit independent
  and Gaussian-copula dependence models.
- Add sample-to-device realization, isolated ensemble execution, population
  statistics, feasibility/failure accounting, nominal comparison, and explicit
  simulated pass fractions.
- Add variability-aware DTCO objectives, constraints, eligibility and Pareto
  analysis without redefining deterministic DTCO or Robust-DTCO semantics.
- Add reproducible ensemble reports and controlled nanocrystal-diameter,
  electrically-active-fraction, and multi-parameter ensemble-DTCO references.
- Keep synthetic ensemble statistics distinct from experimentally calibrated
  fabrication populations or manufacturing-yield estimates.

### K7c - v1.2.0 final-version candidate preparation

- Align package and `CITATION.cff` identity at `1.2.0` while retaining `v1.1.0`
  as the latest published stable release until exact-candidate validation and tagging.
- Retain published v1.0/v1.1 evidence and the K7a `1.2.0.dev0` API-review snapshot
  unchanged as historical provenance.
- Add a v1.2 release-identity validator and focused tests, and include the K7a/K7c
  validation scripts in the source-distribution contract.
- Require candidate-critical local checks and Python 3.11-3.13/Documentation
  remote validation again on the exact final-version commit before tagging.

### K7b - local release preflight

- Record the local preflight on commit
  `d051845af52181b2ffdaa6c0e08bf7d474efd272` with package identity `1.2.0.dev0`.
- Complete the full local regression with 3087 passing tests in 437.03 s.
- Validate strict documentation with 45 rendered pages, 7952 local references,
  120/120 syntax-complete Python blocks and 396 checked public imports.
- Build and clean-install `ncmemsim-1.2.0.dev0-py3-none-any.whl` and
  `ncmemsim-1.2.0.dev0.tar.gz`, auditing 242 source files and passing both
  installed-distribution probes.
- Treat K7b as development-version preflight evidence only; final-version
  candidate checks must be rerun after the K7c identity transition.

### K7a - v1.2 API/result compatibility review

- Retain all 238 exact stable v1.1 import paths without source-contract drift.
- Review 59 explicit `ncmemsim.ensemble` package exports as proposed stable
  additions, with zero public provisional additions.
- Keep 13 implementation modules importable without separately promoting their
  module-qualified paths as stable aliases.
- Preserve the K7a snapshot at development identity `1.2.0.dev0`; the review is
  candidate evidence and does not itself approve or publish `v1.2.0`.

## v1.1.0 - 2026-09-23

### J7d - v1.1.0 publication metadata and release gate closure

- Finalize `CITATION.cff`, README and documentation status for the `v1.1.0`
  release with release date `2026-09-23`.
- Record that the exact J7c candidate
  `bd76be27aa831802a244b5d8fa5a4771905ed093` passed the local final-candidate
  gates, branch CI/Documentation, and `main` CI/Documentation before this
  metadata-only publication commit.
- Preserve the v1.0 and J7a/J7b/J7c records as historical provenance; J7d
  changes no scientific model, public API, or numerical behavior.
- Require CI and Documentation to pass on this final metadata commit before
  creating tag `v1.1.0`.

### J7c - v1.1.0 final-version candidate preparation

- Align the package and `CITATION.cff` identity at `1.1.0` while keeping the
  latest published GitHub tag at v1.0.0 until final remote validation and tagging.
- Retain the v1.0 readiness, archival/citation and final-gate records unchanged as
  historical evidence rather than silently reinterpreting them as v1.1 evidence.
- Retain the J7a API review as a `1.1.0.dev0` review snapshot: 204 frozen v1 paths,
  34 proposed stable v1.1 additions and 10 public provisional additions.
- Add a v1.1 release-identity validator and focused tests; no tag, GitHub release,
  DOI or external archival deposit is created by this preparation step.
- Require candidate-critical local checks and Python 3.11-3.13/Documentation
  remote validation again on the exact final-version commit before tagging.

### J7b - local release preflight

- Record a clean pre-final-version local preflight on commit
  `2ed1164c4afbeb84f755c0bf14892e3e0248d75b`: 2335 pytest tests passed.
- Validate strict documentation with 44 rendered pages, 7539 local references,
  120/120 syntax-complete Python blocks and 396 checked public imports.
- Build and clean-install both `1.1.0.dev0` wheel and source distribution with
  installed J5/J6 references, frozen v0.14.0 archive readers and DTCO workflows passing.
- Treat this as preflight evidence only; changing the version identity in J7c means
  candidate-critical local checks must be rerun on the exact final-version commit.

### J7a - v1.1 API/result compatibility review

- Retain the frozen v1.0 stable proposal unchanged at 204 exact import paths.
- Compare the published v1.0.0 `ncmemsim.transport` package surface with the
  completed J1-J6 surface: 13 retained package exports plus 44 explicit
  additive exports.
- Classify the 44 explicit Phase J package exports into 34 proposed stable
  additions and 10 public provisional low-level numerical/diagnostic paths;
  direct implementation-module paths remain importable but are not separately
  proposed as stable aliases.
- Snapshot callable/class source contracts for the proposed additions and
  validate them against the observed source API inventory.
- Review advanced-transport configuration, rate, integration, sensitivity and
  reporting result semantics without treating software stability as
  experimental calibration, device-current validation or manufacturing yield.
- This review is candidate evidence only and does not bump the package version
  or approve/publish v1.1.0.

### J6c - documentation and inventory closure

- Mark Phase J6 reproducible reporting and runnable normal/failure references
  complete across the README, documentation index, roadmap and advanced
  transport contract.
- Record that J6 adds no further public API beyond J6a reporting; the observed
  source API inventory remains 90 modules / 176 documented import paths and
  the approved v1.0 stable proposal remains 204 exact import paths.
- Retain the compact-model interpretation limits: hashes establish internal
  consistency, synthetic/failure-injection references are not experimental
  calibration, and Robust DTCO evidence is not a manufacturing-yield claim.
- Hand the development sequence to J7 final release gates.

### J6b - runnable normal and deliberate-failure references

- Add standalone normal and deliberate-failure advanced-transport report
  examples built only from public NCMemSim APIs.
- Make the normal reference export deterministic direct/TAT accounting and
  explicit assumed-parameter provenance through the J6a report bundle.
- Make the failure reference trigger an actual link-local optional-mechanism
  failure with a deliberately extreme finite input while preserving the direct
  baseline and sanitized failure diagnostics.
- Harden the J4 integration boundary so non-finite optional directional rates,
  reservoir-limited fluxes or aggregate updates become explicit `FAILED`
  contributions before the shared net-flux vector is mutated.
- Exercise both references, round trips and four-file exports in source tests
  and the clean installed-distribution probe.
- Keep all numerical inputs explicitly synthetic or failure-injection values;
  neither reference is an experimental calibration or manufacturing-yield
  claim.

### J6a - mechanism-resolved portable reporting

- Add an immutable, integrity-checked `AdvancedTransportReport` for one
  integrated advanced-transport step and its exact `AdvancedTransportSpec`.
- Export portable JSON, mechanism-resolved CSV, provenance CSV and Markdown
  while preserving direct/TAT separation, mechanism status and sanitized
  failure details.
- Retain trap-species and image-force parameter status, source, applicability
  and deterministic evidence hashes in report artifacts.
- State explicitly that integrity is consistency rather than authenticity,
  experimental calibration, fabricated-device prediction or manufacturing
  yield.
- Add a deliberate typed failure reporting fixture that keeps the direct
  baseline visible instead of converting failure to a plausible zero result.

### J5 - controlled validation, sensitivity and DTCO integration

- Add a deterministic synthetic electrical and short-retention reference for
  the J4 composite engine with separate direct/TAT accounting and explicit
  electron-sheet conservation checks.
- Add immutable one-at-a-time local sensitivity results with normalized log
  secants, deterministic hashes and explicit density/capture-cross-section
  structural-confounding diagnostics.
- Execute the controlled response through deterministic DTCO and four stored
  Robust DTCO samples while retaining exact provenance and failure accounting.
- Describe Robust DTCO statistics as a small assumed validation interval, not
  a manufacturing distribution, experimental calibration or yield estimate.
- Preserve the approved 204-path v1.0 surface and the disabled-by-default
  direct-transport baseline; all J5 APIs are additive v1.1 development paths.

### J4 - explicit transport-network integration

- Add an additive `AdvancedTransportEngine` wrapper that attaches TAT only to
  exact link identifiers while preserving the stable direct `TransportEngine`.
- Retain the complete direct result and report direct/TAT forward rates,
  backward rates, signed fluxes and totals separately for every network link.
- Convert the J2/J3 conditional TAT frequency to reservoir-limited inter-FG
  flux using the existing directional and occupancy conventions; substrate
  attachments remain diagnostic and cannot double-count substrate kinetics.
- Isolate optional-mechanism failures to their link, record sanitized failure
  details, preserve direct transport and continue evaluating neighboring links.
- Apply composite flux through a copied candidate state with conservative
  clipping; unconfigured and disabled mechanisms leave the stable engine path
  unchanged.

### J3 - opt-in image-force barrier corrections

- Add a provenance-bearing, disabled-by-default image-force correction using
  the classical Schottky peak-lowering energy with an explicit effective
  relative permittivity.
- Apply the compact correction symmetrically to the source and destination
  interface heights of the isolated J2 profile while retaining every
  unmodified barrier value in immutable diagnostics.
- Preserve exact disabled and zero-field no-op behavior, field-sign symmetry,
  deterministic hashes and explicit barrier-suppression status.
- Keep the correction-aware evaluator isolated from `TransportEngine`; link
  attachment, current conversion and state evolution remain J4 work.

### J2 - compact trap-assisted transport kernel

- Implement the J1-selected sequential two-step WKB kernel as isolated scalar
  and broadcast-array entry points, without attaching it to `TransportEngine`.
- Define the exact directed barrier profile relative to the representative trap
  level and expose both leg actions, transmissions, rates, active probability,
  species contributions, aggregate rate and deterministic result hashes.
- Preserve exact disabled and zero-density limits, report transmission
  underflow explicitly, reject invalid numerical contexts, and use stable
  active-probability and slow-leg rate evaluations.
- Verify analytic actions, independent quadrature, field-reversal symmetry,
  slow-leg bounds, broadcast behavior, immutability and v1 API isolation.

### J1 - trap and defect contracts

- Add immutable, strictly validated electron-trap and trap-assisted transport
  specifications with canonical SI units, exact JSON round trips and
  deterministic provenance/configuration hashes.
- Select a compact sequential two-step WKB contract for J2, including the
  representative trap position and an explicit active-trap factor; no new
  transport rate is evaluated or connected to the engine in J1.
- Preserve the approved 204-path v1.0 API baseline while documenting the new
  v1.1 imports as additive APIs rather than retroactive v1.0 guarantees.
- Record primary oxide/Flash TAT literature and distinguish the compact model
  from full multiphonon, percolation and calibrated defect-population models.

### J0 - v1.1.0 advanced transport bootstrap

- Start `1.1.0.dev0` from the published v1.0.0 tag while retaining v1.0.0
  citation metadata as the latest stable release.
- Freeze the approved v1 API, result, archive, scientific-default and
  distribution compatibility boundary for additive Phase J development.
- Define the advanced-transport mechanism boundary, canonical SI units,
  provenance requirements, failure semantics and staged validation ladder.
- Plan J1-J7 delivery for trap/defect contracts, trap-assisted transport,
  optional barrier corrections, network integration, validation, reports and
  final release gates; no new transport physics is implemented in J0.
- Keep automatic CI and Documentation pushes limited to `main`; development
  branches use focused local checks until final-version preparation.

## v1.0.0 — Stable API and release readiness

- Promote the reviewed 204-path API candidate to the first stable NCMemSim release.
- Align package and citation metadata with `1.0.0` and the final release date.
- Retain approved result, archive-reader, scientific-default, distribution and compatibility contracts.
- Record green Python 3.11–3.13 CI, strict documentation, full local regression and clean installed wheel/source-distribution gates.
- Keep the published v0.14.0 archive fixtures as compatibility evidence.
- Publish repository-and-version citation metadata without claiming an unassigned DOI.
- Recorded clean installed wheel/source-distribution evidence and marked the v1.0 stability-preparation candidate ready after all final gates passed.

- Record full local regression final-gate evidence while strict documentation and clean distributions remain open.
- Record remote CI and Documentation final-gate evidence for `prep/v1.0-stability` while keeping local final gates open.
- Configure final candidate gates and CI/Documentation push validation on `prep/v1.0-stability` while keeping every final check `not_run`.
- Approve the v1.0 archival/citation plan while keeping DOI/deposit, final checks and candidate readiness open until final-release evidence exists.

- Approve an exact 204-path stable API candidate surface with source/runtime signatures, retained limitations, generic fitting primitives and explicit scientific scope; archival/citation and final-candidate gates remain open.

- Consolidate v1.0 readiness evidence, pending scope/compatibility decisions and final-candidate gates in a read-only validated matrix.

- Extend distribution gates to all package modules, scientific reference data and frozen archive readers; review runtime/configuration identity limits.

- Review scientific defaults, physical units/signs and scoped parameter provenance; retain existing algorithms and values with compatibility tests.

- Audit typed JSON archive readers and retain seven published-v0.14.0 reference fixtures with integrity and compatibility tests.

- Audit fitting/qualification and DTCO result semantics: raw versus weighted
  residuals, physical covariance units, unavailable diagnostics, failure
  denominators, exact eligibility and provenance boundaries.
- Add cross-layer contract checks without changing library algorithms/defaults.

- Record complete package source/export/documented-import inventory with source
  signatures, public methods and declared fields; add a read-only drift check.
- Document and verify core result units, FG/link/grid axes, dark NaN/zero
  diagnostics, state-copy limits and legacy empty-sweep/input-aliasing behavior.
- Preserve physics/defaults; final approval of all result/schema contracts remains
  separate from this observed baseline.

- Make transport exports explicit while preserving all v0.14.0 wildcard names.
- Add API compatibility preparation policy and focused legacy import checks.
- Correct the API overview to reflect implemented I6 linked workflow reports.
- Preserve package version, scientific defaults and published release tag.

## v0.14.0 — Scientific workflow integration

### I7 — final-version preparation and release gates

- Align package/citation and current documentation with 0.14.0; retain historical
  release evidence and explicit synthetic/FITTED applicability limits.
- Audit strict MkDocs, rendered links, source references and executable I1–I6
  examples; full suite contains 2000 tests, including 192 Phase I cases.
- Validate clean wheel/sdist installations with actual electrical/optical fits,
  linked archives and exports, and audited source-archive bytes.
- Enable CI/Documentation on push to the exact active dev branch, including
  final corrections; remote supported-Python gates follow push before tagging.
- Documentation installs its optional fit dependency for executed examples.
  Preparation does not create a tag, publish assets or establish experimental
  calibration. Remote results must refer to the final prepared commit.


### I6 — linked workflow reports and portable exports

- Add immutable WorkflowReport and typed builder/writer linking full workflow,
  applied context and ordered Robust DTCO studies with explicit DEVICE variants.
- Validate source, evaluator, operating/runtime and declared device links;
  derive scientific status/origins/qualification without provenance promotion.
- Restore archives without fitting/physics and export six non-overwriting
  JSON/CSV/Markdown artifacts retaining source hashes and failure denominators.
- Add electrical/optical normal/error reporting reference and dedicated tests;
  update docs and future installed probe. Existing F/G/H APIs/physics unchanged.


### I5 — cross-workflow integration verification

- Verify real electrical/electro-optical source, fitted application and held-out
  identity links against swaps and recalculated-hash context corruption.
- Verify runtime archive/execution distinction, nominal mismatch rejection,
  all-failed complete-case denominators and unchanged sources in error demos.
- Restore all four linked reference archives with execution entry points disabled.
- Preserve Phase F/G/H API, physics and synthetic/FITTED scientific semantics;
  update development documentation and retain final-version package/Actions gates.



### Phase I4 — synthetic electro-optical workflow reference

- Connect existing photo-capture fitting, diagnostics and held-out synthetic
  qualification to explicit fitted application and actual nominal/Robust DTCO.
- Retain illumination and fitted photo configuration separately, source identity
  links, common exact duration/power manifest and explicit failure accounting.
- Add dedicated parameter recovery, execution, isolation, archive/export and
  optical contract tests; extend the future installed probe/source inventory.
- Update development documentation. No physics/default/API changes or claims
  of experimental calibration/manufacturing yield; package/Actions gates remain
  final-version preparation work.

### I0 — bootstrap and scope/contracts

- Start from published v0.13.0 commit `c3b1c10824c8296e7900e0b9bd8cbb19d6d75f8f`.
- Set the package development version to `0.14.0.dev0`; retain v0.13.0 citation metadata.
- Define I1–I7 evidence, parameter-application, electrical/electro-optical workflow,
  integration report and final-validation deliverables without claiming implementation.
- Preserve Phase F/G/H APIs, units, qualification semantics and simulator physics.
- Require explicit data origin, full device/model/configuration provenance and
  independent assumed variation definitions; no automatic experimental-calibration
  claim, manufacturing yield or fit-covariance conversion.
- Keep local focused tests/docs updates per step; defer full CI, strict Documentation
  builds and clean package checks to final-version preparation on the same dev branch.

### I1 — immutable scientific workflow evidence

- Add a dedicated `ncmemsim.workflows` API for declared dataset origin/provenance,
  immutable dataset and linked workflow evidence snapshots.
- Link existing single-dataset C-V/electrical/photo-program fits to full calibration
  specifications, applied fitted values, optional diagnostics and qualification.
- Preserve FITTED status, explicit eligibility/unknown qualification, synthetic versus
  measured declarations and unavailable/non-finite diagnostic values without promotion.
- Validate source identities and strict JSON restoration without refitting/requalification;
  keep full evaluator-context application and end-to-end references for I2–I6.
- Add real synthetic C-V fit/qualification linkage, mismatch, mutation, restoration,
  scientific-label and rank-diagnostic tests; extend required distribution inventory.

### I2 — explicit fitted application and complete evaluator context

- Add `AppliedWorkflowEvidence`, `WorkflowEvaluator` and `apply_workflow_parameters`
  in the dedicated workflows API; preserve Phase F/G/H and top-level interfaces.
- Apply exact ordered fitted values through existing APIs, with exact canonical
  fitting-unit checks in the adapter and no alias or implicit conversion.
- Capture baseline/applied full devices, materials/layer metadata, core physics,
  shared tunneling, simulation/photo settings, fixed optical defaults, operating
  protocol, sources and application runtime; distinguish full and application hashes.
- Create fresh simulators/state for electrical or electro-optical nominal/sample
  callbacks, passing fitted photo efficiency explicitly at execution.
- Verify strict archival restoration and declared application deltas without running
  fits/physics; reject custom incomplete contexts, model/family drift and mismatches.
- Add genuine fit/application, target compatibility, isolation, context identity,
  restoration and Phase H nominal/sample/failure tests; update docs/source inventory.

### I3 — synthetic electrical fitting/qualification to nominal/Robust DTCO

- Add a runnable electrical reference linking real program-time fitting,
  held-out synthetic qualification, I1/I2 source/context evidence and fresh
  nominal/sample simulator calls, without changing physics or existing APIs.
- Reuse one explicit fitted context across two DEVICE temperature variants and
  one exact manifest; retain full nominal definitions and evaluator/source links.
- Declare synthetic data/noise/weights, RMSE threshold in V, assumed independent
  variations, metric units, occupation-only constraints and robust objectives/policy.
- Preserve FITTED status and separate synthetic eligibility; add declared software
  failures with all-attempted/assessed denominators using existing Phase H reports.
- Test actual fitted predictions, source identities, sampling reuse, direct
  captured-context recomputation, failure accounting, restoration and non-overwrite exports.
- Register the reference in source inventory and future installed probes using
  the existing optional fit extra; defer actual clean builds/installs to I7.

## v0.13.0 — Robust DTCO

Release preparation sets package/citation metadata to `0.13.0` (2026-09-18).
Phase H adds bounded independent variation contracts, exact reproducible sample
manifests, isolated propagation, response statistics, explicit feasibility/failure
accounting, linked nominal comparisons, robust Pareto objectives and report bundles.
Existing physics and Phase G APIs remain compatible. Variation assumptions do
not establish experimentally calibrated manufacturing yield.

The candidate `b5d8374e1a386e00a442b37839784134ae6e6209` passed all six
manual CI test/distribution jobs on Python 3.11–3.13 and manual Documentation.
Local verification passed 1808 tests, strict rendered-documentation auditing and
clean wheel/sdist workflows. Final publication follows review of this release
metadata change; no release tag is created by preparation.

### H0 — bootstrap and contract freeze

- Start Phase H from the published v0.12.0 baseline, preserving its physics,
  DTCO APIs, canonical experiment definitions and scientific regressions.
- Set the development version to `0.13.0.dev0`; keep citation metadata tied
  to the latest published v0.12.0 release.
- Define independent bounded variation and uncertainty contracts, reproducible
  sampling, failure accounting and robust reporting goals without yet adding
  execution APIs or claiming experimental calibration.
- Separate Documentation from full CI for documentation-only changes; validate
  development/PR documentation without deploying it over main Pages.
- Require documentation and source-archive content audits before release tags.

### H1 — bounded variation contracts (0.13.0.dev0)

- Add immutable uniform and truncated-normal definitions with finite explicit bounds.
- Enforce continuous DEVICE/OPERATING bindings, exact canonical units and physical ranges.
- Require variation kind, source and applicability; add nominal endpoint validation and identity hashes.
- Subsequent H2/H3 complete sampling and propagation; Phase G APIs remain unchanged.

### H2 — reproducible independent sampling

- Add explicit seed/count/attempt-budget specifications with unique ordered bindings.
- Sample bounded uniform and truncated-normal laws using local PCG64 scalar draws;
  reject out-of-bounds draws and report exhaustion without clipping or partial output.
- Preserve exact immutable manifests, definitions/provenance, algorithm/runtime
  identity and hashes; restore JSON without regenerating inputs.
- Add dedicated deterministic, statistical, integrity and exhaustion tests.
- Keep documentation current at each step; run Documentation manually at release
  candidate and CI manually or on release tags, without intermediate push/PR Actions.
- Retain propagation and robust statistics as future phases.

### H3 — isolated sample propagation

- Consume exact H2 manifest values without resampling and preserve every sample index.
- Snapshot full nominal device/material/protocol definitions and evaluator settings;
  link nominal, manifest, study and result identities with runtime provenance.
- Validate setup/endpoint context and every combined candidate using Phase G bindings.
- Evaluate serially on isolated copies; snapshot finite JSON outputs and record
  application/evaluation/serialization failures without dropping samples.
- Preserve interrupts and require fresh simulator/state objects in each callback.
- Add dedicated isolation, identity, failure, validation and real program/read tests,
  plus current API documentation and an executable electrical example.
- Leave metrics, feasibility and robust statistics for H4 onward.

### H4 — response statistics and feasibility accounting

- Reuse Phase G metric/unit/constraint definitions on exact H3 results without reevaluation.
- Assess complete metric cases; keep propagation/extraction failures distinct from infeasibility.
- Report total/assessed/feasible/infeasible/failed counts and observed fractions
  with explicit numerators, denominators and undefined zero-assessed behavior.
- Summarize all assessed responses with units/source indices, mean, range,
  population standard deviation and explicitly defined linear quantiles.
- Preserve immutable definitions/results and aggregation identity; reject lossy
  integer-to-float extraction instead of silently changing constraint outcomes.
- Add dedicated statistical/accounting/identity tests and an executable example.
- Leave robust objectives/comparisons and reports for H5/H6.

### H5 — linked nominal comparisons and robust objectives

- Evaluate isolated nominal baselines and compare them with H4 only when full
  device/material/protocol, evaluator/settings and propagation runtime match.
- Preserve nominal failures, feasibility, signed mean differences and explicit
  undefined reasons for missing assessed responses or arithmetic overflow.
- Define robust objectives with exact metric units, direction and statistic/quantile;
  require explicit failure policy, assessed-count and observed-feasibility eligibility.
- Sort eligible studies into exact Pareto fronts, retaining ties and all excluded
  source studies with reasons; reject incomparable definitions/evaluators/runtimes.
- Add linked comparison, eligibility, statistical selection and real program/read
  tests, plus executable examples and updated development status.
- H6/H7 complete reproducible report bundles and release-candidate validation.

### H6 — reproducible Robust DTCO reports and reference

- Snapshot full ordered sample analyses, exact manifests, nominal comparisons
  and robust fronts into integrity-linked immutable report JSON.
- Validate section hashes, source/order links, counts, denominators and statistic
  source identities on restoration without sampling or reevaluating physics.
- Export six non-overwriting UTF-8 JSON/CSV/Markdown artifacts preserving failures,
  undefined values, exact units, objectives and explicit eligibility policies.
- Add a real electrical program/read reference with two nominal temperatures,
  independent assumed variation marginals and deliberate failure-accounting mode.
- Add reporting/restoration/export tests and executable current documentation.
- H7 completes regression, CI/documentation and distribution gates.

### H7 release-candidate validation
- Audit rendered documentation links/anchors, examples and public imports before release.
- Validate every Robust DTCO module and both reference workflows in clean wheel/sdist installations.
- Compare built source-release documentation, assets and required modules with audited checkout bytes.
- Keep CI and Documentation manual during development; remote candidate gates precede publication.

## v0.12.0 — Design-Space Exploration and DTCO

Phase G adds deterministic Cartesian design-space exploration, canonical
binding/unit contracts, explicit metrics and feasibility constraints,
multi-objective Pareto fronts, adjacent-grid sensitivity and reproducible
DTCO reports on the preserved v0.11.0 simulation and calibration baseline.

Release preparation sets the package and citation version to `0.12.0`.
The G7 baseline passed all seven CI jobs on Python 3.11–3.13, including
installed wheel/source workflows and strict documentation. The tag workflow
checks version agreement, regressions and installed distributions before
publication. Creating a tag and publishing release assets are separate steps.

Advanced optimizers and MODEL-scope binding application remain outside the
implemented scope. Grid sensitivity is not a probabilistic Sobol analysis;
software verification does not establish device-specific physical calibration.

### G7 — release validation and distribution checks

- Added wheel and source distribution archive checks and separate installed
  DTCO reference workflows outside the source checkout.
- Verify deterministic reports, manifest restoration, candidate failures and
  CSV exports from each installed distribution.
- Extended CI to the DTCO branch with clean distribution checks on Python
  3.11–3.13 and strict documentation builds.
- Gate tag publication on installed distribution validation; preserve the
  development version and existing scientific behavior.

### G0 — cycle bootstrap and architecture freeze

- Started the `dev/v0.12.0-dtco` development cycle from the tagged v0.11.0
  release.
- Established `0.12.0.dev0` as the development version.
- Defined the Phase G delivery sequence for deterministic design-space
  exploration, metrics and constraints, Pareto analysis, sensitivity analysis,
  and reproducible DTCO reporting.
- Preserved v0.11.0 scientific and regression semantics as the baseline for
  all Phase G work.
- Kept advanced optimizers outside the initial implementation scope: the first
  sweep engine will be deterministic and grid-based.

### G1a — design-variable and experiment-specification core

- Added a dedicated `ncmemsim.dtco` namespace.
- Added typed semantic parameter bindings for device, operating, and model
  scopes without yet applying mutations.
- Added deterministic design-variable definitions with ordered finite domains,
  units, scientific roles, and optional parameter provenance.
- Added experiment specifications tied to the canonical hash of the exact base
  device definition.
- Added deterministic experiment-definition hashes and Cartesian design-point
  counts in preparation for the G2 sweep engine.
- Kept device mutation, sweep execution, metrics, Pareto analysis, and
  optimization outside the G1a checkpoint.

### G1b — controlled device-binding application

- Added copy-on-write application of device-scope parameter bindings.
- Added strict semantic resolution for supported device and named-layer
  attributes rather than arbitrary attribute traversal.
- Added target-type checks and complete post-application device validation.
- Added atomic multi-binding application while preserving the original base
  device on success and failure paths.
- Added experiment design-point application with exact variable-key matching,
  declared-domain checks, and base-device hash verification.
- Strengthened DTCO base-device identity with complete per-layer material
  definitions so material-parameter changes cannot alias the same hash.
- Kept `spatial_profile` outside the controllable binding allow-list until
  non-uniform profile semantics are explicitly validated.
- Kept nested material mutation plus operating/model-scope application outside
  G1b so composition-dependent and protocol-specific semantics can be added
  explicitly rather than inferred.

### G1c1 — material-aware GeSn composition binding

- Added an explicit floating-gate GeSn `sn_fraction` binding path.
- Rebuilds the complete GeSn nanocrystal material through `make_gesn()` rather
  than mutating a derived material field in place.
- Preserves copy-on-write device semantics and post-application validation.
- Rejects non-GeSn materials, invalid fractions, and non-numeric composition
  values.
- Rejects custom/non-canonical GeSn parameterizations when their original
  parameter-set inputs cannot be reconstructed safely from the material object.
- Added experiment design-point coverage for GeSn composition variables.

### G1c2a — operating-variable binding primitives

- Added immutable bindings for program voltage/time, read voltage, and
  optional program integration timestep.
- Added electro-optical bindings for monochromatic wavelength and incident
  optical power density.
- Reconstructs frozen protocol/light-source dataclasses so their existing
  validation remains authoritative.
- Preserves the v0.11 separation of fitted `photo_capture_efficiency` from
  experimental illumination conditions.
- Defers operating-baseline identity and mixed experiment-point application
  to G1c2b.

### G1c2b — operating-baseline identity and mixed experiment points

- Added optional canonical operating-protocol identity to `ExperimentSpec`.
- Preserved device-only experiment serialization by omitting operating identity
  fields when no operating baseline is supplied.
- Requires an operating baseline whenever an experiment declares
  `BindingScope.OPERATING` variables.
- Added mixed device/operating experiment-point application with exact
  assignment, domain, and baseline-identity checks.
- Keeps `BindingScope.MODEL` application deferred so fitted model parameters
  remain distinct from operating conditions.

### G1d — binding/unit contracts

- Validates exact canonical units for known numeric DEVICE and OPERATING
  bindings at DesignVariable construction, without conversions or aliases.
- Rejects categorical domains for known numeric bindings and categorical
  strings with outer whitespace.
- Leaves MODEL binding contracts deferred and preserves valid serialization,
  hashes, domain order, and existing application validation.
- Adds dedicated contract and compatibility coverage.

### G2 — deterministic structured sweeps

- Adds lazy Cartesian points preserving declared axis/domain order, with
  stable indices and experiment-bound point hashes.
- Adds serial evaluation on independent device/protocol candidates using
  the existing validated G1 binding application.
- Isolates application, evaluation, and serialization failures per point;
  rejects invalid setup before evaluation and propagates process interrupts.
- Records finite JSON output snapshots, complete ordered result manifests,
  explicit evaluator identity/parameters, and sweep/result hashes.
- Keeps MODEL application, metrics, constraints, and Pareto analysis deferred.
- Adds ordering, isolation, identity, serialization, electrical/optical, GeSn,
  and real program/read integration tests.

### G3 — metrics and feasibility constraints

- Adds explicit scalar JSON-path metric definitions with units and optional
  minimize/maximize objective direction, preserving signed numeric values.
- Adds named inclusive lower/upper bounds with finite thresholds and exact
  metric/constraint unit contracts.
- Analyzes completed sweeps without rerunning simulation; distinguishes
  feasible, infeasible, source-failed, and extraction-failed points.
- Preserves ordered results, individual bound evaluations, source provenance,
  immutable snapshots, and deterministic analysis/result hashes.
- Keeps G1/G2 serialization unchanged and Pareto ranking deferred to G4.
- Adds dedicated validation, isolation, identity, and real program/read tests.

### G4 — multi-objective / Pareto analysis

- Adds explicit ordered objective selection from directed G3 metrics.
- Adds exact non-dominated sorting across minimize/maximize objectives, with
  zero-based fronts, stable source ordering and retention of tied vectors.
- Ranks feasible points only and retains infeasible/failed points with explicit
  exclusion reasons, preserving all source metrics and failure provenance.
- Preserves signed values and integer precision without weights, tolerances,
  automatic normalization or selection of a single optimum.
- Adds immutable serializable Pareto records and deterministic definition,
  analysis and result hashes without changing G1/G2/G3 serialization.
- Adds independent-reference, tie, exclusion, precision and identity tests.

### G5 — sensitivity analysis

- Adds explicit numeric-axis/metric selection and assessed/feasible-only
  eligibility over completed G3 analyses without rerunning simulations.
- Computes adjacent numeric secants while holding all other axes fixed,
  preserving source indices and excluding missing neighbors without bridging.
- Records local slope estimates, endpoint exclusions and arithmetic failures,
  with physical metric/axis unit metadata and unchanged signed responses.
- Adds equal-valid-edge grid-wide signed/absolute slope summaries with
  attempted/estimated/excluded/failed counts and explicit coverage.
- Adds immutable serializable records, complete source provenance and
  deterministic definition/analysis/result hashes without changing G1–G4.
- Adds analytic nonuniform-grid, interaction, isolation, precision and
  real program/read integration coverage.

### G6 — reproducible DTCO reports and reference examples

- Adds immutable report manifests linking exact G2/G3 sources with optional
  Pareto/sensitivity results, rejecting mismatched analyses.
- Adds canonical report hashes and integrity-checked JSON import, with shared
  source data and verifiable component/definition/point identity chains.
- Exports all points and sensitivity intervals to UTF-8 CSV plus complete
  Markdown summaries, refusing existing report targets before writing.
- Adds an executable electrical reference workflow with explicit configuration,
  initial-state policy, runtime versions, derived observables and failure demo.
- Adds optional 300-dpi PNG/vector SVG trade-off figures without a base plotting
  dependency or changes to G1–G5 hashes and simulation semantics.
- Adds integrity, precision, export, source-isolation and reference-workflow tests.

## v0.11.0 — Experimental Fitting and Calibration

NCMemSim v0.11.0 adds traceable experimental-data handling, deterministic
parameter fitting, uncertainty and identifiability diagnostics, and explicit
calibration qualification while preserving the validated v0.10.0 electrical
and optical simulation baseline.

### Experimental data and deterministic fitting

- Added structured optical and device-observable experimental datasets with
  metadata, conditions, optional uncertainties, deterministic serialization,
  and dataset hashes.
- Added validated optical CSV import with canonical wavelength and absorption
  units.
- Added deterministic least-squares objectives, bounded fit-parameter
  specifications, normalized optimization coordinates, and optional
  SciPy-backed local fitting.
- Added model-based local uncertainty diagnostics including covariance,
  standard errors, parameter correlations, Jacobian rank, scaled singular
  values, and scaled condition number.

### GeSn near-edge fitting and calibration

- Added an opt-in literature-anchored GeSn near-edge reference model and a
  fitting workflow for the direct prefactor and Urbach energy.
- Added explicit FITTED versus CALIBRATED provenance and generic quantitative
  calibration criteria.
- Added independent holdout qualification without re-optimizing fitted
  parameters.
- Added the provenance-preserving digitized Tran et al. (2016) sample-A
  workflow.
- Preserved the scientifically negative real-data result: the declared
  holdout criterion fails, so that workflow reports NOT_CALIBRATED rather
  than weakening the validation threshold.

### Device-level fitting

- Added controlled device-parameter bindings with structural-degeneracy
  checks and identifiability warnings.
- Added synthetic single-parameter fitting workflows for C-V fixed charge,
  fixed-voltage programming-time response, pulse-defined memory window, and
  retention fraction.
- Added an explicit paired program/erase protocol and zero-dwell readout
  semantics.
- Added backward-Euler stabilization for long-time retention occupancy
  integration and numerical refinement audits for the retained synthetic
  benchmarks.

### Electro-optical fitting and photo-capture qualification

- Added device-level binding of `photo_capture_efficiency`.
- Added electro-optical programming-time prediction with illumination during
  programming and dark zero-dwell readout.
- Added single-condition and shared multi-condition
  `photo_capture_efficiency` fitting.
- Added full joint-Jacobian local uncertainty and identifiability diagnostics
  plus per-condition local sensitivity magnitudes.
- Added numerical timestep-sensitivity and cross-grid recovery validation for
  the synthetic photo-capture benchmark.
- Added independent validation qualification of the fitted photo-capture
  efficiency without re-optimization.
- Added auditable CALIBRATED and NOT_CALIBRATED qualification outcomes with
  training-collection, validation, protocol, criteria, and qualification
  hashes.
- Added an explicit synthetic software-validation example that exercises both
  qualification outcomes while making no experimental calibration claim.

### Validation and compatibility

- Expanded the local automated regression suite to **1091 passing tests** at
  the v0.11.0 release-validation checkpoint.
- Preserved the v0.10.0 electrical, retention, optical, and electro-optical
  regression baselines.
- Preserved the distinction between software verification, parameter fitting,
  qualification, and experimental calibration.
- Kept optional global-search initialization and additional independent
  experimental datasets outside the required v0.11.0 scientific scope.

## v0.10.0 — Optical Programming

NCMemSim v0.10.0 introduces wavelength-dependent optical and
photo-assisted programming capabilities for Ge/GeSn nanocrystal
nonvolatile-memory structures.

### Highlights

- Added monochromatic optical-source modelling for LED and laser sources.
- Added photon-energy and incident photon-flux calculations.
- Added compact wavelength-dependent optical models for Ge and GeSn.
- Added direct-Gamma, indirect-L, phonon-assisted, and Urbach-tail
  absorption contributions.
- Added temperature-dependent phonon occupation for indirect absorption.
- Added Beer-Lambert absorption through nanocrystal floating-gate layers.
- Added effective nanocrystal absorption using the NC volume fraction.
- Added absorbed photon flux and volumetric photogeneration diagnostics.
- Added absorbed-photon-rate-per-nanocrystal calculations.
- Added configurable photo-assisted 0->1 and 1->2 charge-state
  transition rates.
- Added electrical + optical transition-rate coupling in the occupancy
  engine.
- Integrated optical programming directly into Simulator.relax_voltage().
- Added optical diagnostics to voltage sweeps and C-V simulations.
- Added SWIR wavelength-sweep validation for Ge and GeSn.
- Added electrical, optical, and electro-optical programming benchmarks.
- Added SWIR-assisted programming-voltage-reduction validation.

### SWIR benchmark

A compact benchmark using GeSn with 8% Sn, 5 nm nanocrystals,
a 15 nm floating-gate layer, 1000 W/m^2 incident optical power density,
and a 1 ms programming interval demonstrates wavelength-dependent
photo-assisted voltage reduction.

For a common target occupation:

| Wavelength | V_dark | V_light | Delta V |
|---:|---:|---:|---:|
| 1300 nm | 3.9124 V | 3.8343 V | 0.078071 V |
| 1550 nm | 3.9124 V | 3.8238 V | 0.088539 V |
| 1700 nm | 3.9124 V | 3.8193 V | 0.093025 V |

The spectral ordering of the voltage reduction follows the calculated
photo-transition rate:

1700 nm > 1550 nm > 1300 nm.

The photo-capture efficiency used for this voltage-reduction benchmark
(1e-10) is a benchmark coupling parameter selected to place the dark and
illuminated programming curves in a common comparison range. It is not
an experimentally calibrated material parameter.

Consequently, the voltage-reduction values demonstrate the behaviour
and internal consistency of the compact model and should not be
interpreted as absolute experimental predictions.

### Optical-model scope

The current optical model is intentionally compact. In particular:

- optical absorption is evaluated independently of gate voltage;
- field-dependent Franz-Keldysh and Stark effects are not yet included;
- state filling is not included;
- strain and nanocrystal quantum-confinement corrections are not
  explicitly included in the compact absorption model;
- the HfO2 matrix is treated as optically transparent in the modelled
  spectral range;
- sequential optical attenuation through multiple floating gates is
  not yet modelled;
- absolute absorption amplitudes and photo-capture efficiencies remain
  provisional unless independently calibrated.

The GeSn direct-gap model uses literature-based composition dependence.
The compact absorption formulation separates direct, indirect
phonon-assisted, and Urbach-tail contributions.

### Validation

v0.10.0 extends the automated validation suite through Phase E6:

- E1 — optical sources
- E2 — optical material response
- E3 — optical absorption
- E4 — photo-assisted transition kinetics
- E5 — simulator, sweep, and C-V integration
- E6 — SWIR spectral and programming benchmarks

Current validation status:

**194 tests passed on Python 3.13.12.**

The existing electrical regression and multistate-memory tests remain
green, preserving compatibility with the validated pre-optical model.

## [0.9.1] - 2026-09-09

### Repository Polish — R1: cleanup

- Added Apache License 2.0, repository ignore rules and editor configuration.
- Centralized version metadata and defined an explicit public package API.
- Removed generated cache artifacts from release packages.

### Repository Polish — R2: professional documentation

- Added a complete README, vision, contribution, conduct and citation files.
- Added MkDocs structure and substantive installation, quick-start, architecture, physics, materials, validation, API, developer and roadmap documentation.

### Repository Polish — R3: GitHub infrastructure

- Added CI, documentation and tagged-release GitHub Actions workflows.
- Added issue templates, pull-request template, Dependabot and CODEOWNERS.

### Repository Polish — R4: scientific documentation

- Added dedicated scope, device-state, electrostatics, transport-retention, reproducibility, workflow and glossary chapters.
- Reorganized documentation around scientific assumptions, validation and reproducible workflows.

### Repository Polish — R5: assets and branding

- Added logo, banner and reusable SVG diagrams for device stacks, software architecture, transport and scientific workflow.
- Integrated visual assets into README and MkDocs documentation.

### Repository Polish — R6: release engineering

- Added the release gate, first-publication procedure and security policy.
- Finalized executable CI, GitHub Pages and tagged-release workflows.
- Added tag/version verification and automated wheel/source-distribution release assets.
- Expanded GitHub issue and pull-request templates for scientific-software traceability.
- Consolidated the cumulative R1–R6 project into the final `v0.9.1` release.

## 0.4.0 — Phase D1

- Removed the one-FG-only simulator guard.
- Added traceable FG IDs, physical layer names, and centre coordinates to states.
- Added strict state/device and grid-size validation.
- Added independent transient evolution for 1–3 floating gates.
- Added per-FG charge, occupation, field, and transmission outputs.
- Added two-dimensional per-FG sweep histories.
- Preserved the legacy scalar API and one-FG numerical regression.
- Added seven Phase-D1 tests; complete suite: 34 passed.

## 0.3.0 — Phase C

- Replaced the flat material module with a scalable material package.
- Added parameter provenance, units, and status tracking.
- Added versioned Ge and GeSn models and a registry.
- Added configurable interpolation and bowing parameters.
- Added band-alignment and compact optical-material interfaces.
- Added reproducibility manifests and the Developer Guide.
- Preserved Phase B public imports and regression behavior.

## 6.0.0-alpha2 — Phase B

- Migrated v5.3 electrostatics into `ElectrostaticsEngine`.
- Migrated trapezoidal WKB into `TunnelingEngine`.
- Migrated distributed P0/P1/P2 kinetics into `OccupancyEngine`.
- Added `PhysicsModel`, `DeviceState`, and a modular one-FG `Simulator`.
- Added a v5.3 reference device with effective FG permittivity 18 and original barriers.
- Added regression tests for capacitance, flat-band voltage, charging energy, WKB, probability stepping, one-voltage relaxation, and a compact C–V sweep.

## 0.5.0 - Phase D2

- Added `CouplingModel`, `CompactCouplingModel`, and `CouplingResult`.
- Added centroid-based electrostatic sensitivity factors for 2/3-FG devices.
- Preserved the validated one-FG relation `Delta VFB = -QFG/Cox` exactly.
- Added per-FG flat-band-shift contributions and a diagonal D2 coupling matrix.
- Added a 1-D displacement-field solver with floating-gate sheet charges.
- Connected local per-FG fields to multi-FG WKB rate calculations.
- Extended transient and sweep results with D2 coupling diagnostics.

## 0.6.0 — Phase D3

- Added `FieldSolver1D` and immutable `FieldProfile`.
- Added complete one-dimensional potential and electric-field profiles.
- Added local potential and local field values at every floating-gate centroid.
- Added sheet-charge displacement jumps at FG centroids.
- Integrated field profiles into `ElectrostaticsResult`, simulator outputs, sweep outputs and `FloatingGateState`.
- Preserved the validated one-FG kinetic path and all Phase A–D2 regression tests.

## 0.7.0 - Phase D4

- Added a graph-like transport layer with `TransportNode`, `TunnelLink`, and `TunnelNetwork`.
- Added nearest-neighbour FG↔FG WKB transport with conservative electron redistribution.
- Added substrate↔nearest-FG diagnostic links without double-counting the existing substrate kinetics.
- Added per-link transmission, directional rates, fields, potential differences, and electron fluxes.
- Integrated transport into transient relaxation and voltage-sweep results.
- Added Phase D4 example and regression tests.

## 0.8.0 - Phase D5

- Added `RetentionConfig`, `RetentionSolver`, and `RetentionResult`.
- Added adaptive geometrically growing time steps with logarithmic output sampling.
- Recomputed electrostatics, local fields, substrate kinetics, and inter-FG transport at every retention step.
- Added per-FG charge, occupation, local field, flat-band drift, and transport histories.
- Added automatic quasi-equilibrium detection and optional early termination.
- Added charge-retention and charge-loss convenience properties.
- Added Phase D5 example and regression tests.

## 0.9.0 - Phase D6

- Added deterministic golden regression cases for one-, two-, and three-FG devices and retention.
- Added physics-consistency validation APIs for states, materials, fields, and charge conservation.
- Added reproducibility schema v2 with runtime metadata and canonical SHA-256 hashes.
- Added benchmark instrumentation for execution time and peak traced memory.
- Added a Scientific Validation Pack, validation report, scripts, and GitHub Actions workflow.
