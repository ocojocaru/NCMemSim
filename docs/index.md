![NCMemSim — Nanocrystal Memory Simulation Platform](assets/banner.svg)

> **Release context:** Included in published NCMemSim v1.10.0. See [current platform status](platform_status.md) for implemented extensions and limits. Earlier phase/version statements identify their original checkpoint or retained default path.

# NCMemSim

**Published v1.12.0 status:** U7 is complete. Published 2026-12-04.
Isolated first-order electron–hole Coulomb diagnostics under declared uniform
screening, selected-channel studies and strict direct-Coulomb reports are available.
Candidate, PR, main and tag checks passed; wheel and source distribution are published.
Version DOI: [10.5281/zenodo.24834624](https://doi.org/10.5281/zenodo.24834624).
See the [v1.12 checklist](v1_12_release_checklist.md).

Previous published stable: `1.10.0`, dated 2026-11-05. S7 is complete.
Explicit electron barrier diagnostics, opt-in direct inter-FG integration and strict
isolated reports are published with wheel and sdist. Version DOI:
[10.5281/zenodo.23973765](https://doi.org/10.5281/zenodo.23973765).
See the [v1.10 checklist](v1_10_release_checklist.md). P4B/P5B/P6B remain deferred.

**Published v1.11.0 status:** T7 is complete. Published 2026-11-16.
Phase T adds finite spherical-well confinement, opt-in Ge optical
composition and reproducible confinement reports. Version DOI [10.5281/zenodo.24273310](https://doi.org/10.5281/zenodo.24273310).

Previous published stable: `1.9.0`, dated 2026-10-26. R7 is complete;
version DOI: [10.5281/zenodo.23664613](https://doi.org/10.5281/zenodo.23664613).

Previous published stable: `1.8.0`, dated 2026-10-20. Q7 is complete;
version DOI: [10.5281/zenodo.23510004](https://doi.org/10.5281/zenodo.23510004).

Previous Published stable release: `1.7.0`, dated 2026-10-12. P7 is complete for infrastructure and numerical diagnostics; experimental P4B/P5B/P6B remain deferred. Version-specific DOI: [10.5281/zenodo.23316663](https://doi.org/10.5281/zenodo.23316663).

Previous published stable release: `1.6.0`, dated 2026-10-08. O7 is complete; Version-specific DOI: [10.5281/zenodo.23235484](https://doi.org/10.5281/zenodo.23235484).

Previous stable release: `1.5.0`, dated 2026-10-06. Phase N7 is complete; Version-specific DOI: [10.5281/zenodo.23189313](https://doi.org/10.5281/zenodo.23189313).

Previous stable release: `1.4.0`, dated 2026-10-02. Phase M7 is complete; Version-specific DOI: [10.5281/zenodo.23102549](https://doi.org/10.5281/zenodo.23102549).

<a href="https://doi.org/10.5281/zenodo.23078330"><img src="https://zenodo.org/badge/1314843497.svg" alt="DOI"></a>

The [Concept DOI](https://doi.org/10.5281/zenodo.23078330) represents all published
versions. The [v1.2.0 DOI](https://doi.org/10.5281/zenodo.23078331) identifies that
release specifically. The [v1.3.0 DOI](https://doi.org/10.5281/zenodo.23079171) identifies the published v1.3.0 release.

**NCMemSim** is a modular compact multiphysics platform for distributed
floating-gate nanocrystal memories based on Ge, GeSn, and high-k dielectric
stacks.

NCMemSim v1.0.0 preserves the electrical, retention, optical, electro-optical,
fitting and calibration baseline while adding deterministic design-space
exploration and DTCO. Typed experiment definitions, Cartesian sweeps, explicit
metrics and constraints, Pareto fronts, grid sensitivity and reproducible
reports are covered by dedicated Phase G tests and installed distribution
checks. See [DTCO](dtco.md) for contracts, examples and scientific limits.

The platform supports one to three floating gates, local one-dimensional
electrostatics, compact WKB transport, charge redistribution, retention
simulation, deterministic regression references, reproducibility metadata,
and compact Ge/GeSn optical programming models.

Version `0.13.0` completes Phase H.
[Robust DTCO](robust_dtco.md) provides H1 bounded definitions and H2
reproducible independent sampling with exact manifests. H3 propagates the
stored samples through isolated candidates, and H4 adds descriptive statistics
and separate feasibility/failure accounting. H5 adds linked nominal comparisons
and explicit robust Pareto objectives. H6 adds linked reports and an electrical
reference. H7 candidate regression, supported-Python CI, documentation audit
and clean installed distributions have passed; final publication follows release preparation.

Version `0.14.0` implements Phase I:
[Scientific workflow integration](scientific_workflows.md). I0 freezes scope
and contracts for linking fitting/qualification to nominal and Robust DTCO;
I1 supplies immutable source evidence; I2 adds explicit fitted-parameter application
and full evaluator contexts with fresh execution state. I3 supplies the synthetic
electrical reference, and I4 the electro-optical reference; I5 verifies their integration; I6 supplies linked reports and portable exports.
Simulator physics is unchanged.

Version `1.0.0` is the first stable scientific-software release. It freezes the
reviewed public API and result/archive contracts, retains explicit scientific
scope limits, and is backed by full regression, strict documentation, clean
installed distributions, and supported-runtime CI evidence.

Version `1.1.0` completes Phase J and is the current stable release. The
[advanced transport](advanced_transport.md) J1 contract adds immutable,
opt-in trap specifications, J2 implements the selected compact TAT kernel,
and J3 adds explicit image-force interface corrections with preserved raw
barriers. J4 supplies an additive composite engine with explicit link
attachments, direct/TAT accounting and link-local failures. The default
`TransportEngine` and the v1.0.0 WKB/retention baseline remain unchanged. J5
adds controlled electrical/retention references, local sensitivity with
explicit density/capture-cross-section confounding, and DTCO/Robust DTCO
execution without calibration or yield claims. J6 adds integrity-checked,
mechanism-resolved report bundles with explicit parameter provenance plus
standalone normal and deliberate-failure references. J7a API/result review and
J7b local preflight, J7c release-identity alignment, and the exact-candidate
local and remote gates all passed before release tagging.

Version `1.2.0` completes Phase K.
Release `1.3.0` adds explicit MODEL/TAT-density variability and
strict reproducibility bundles. Phase L7 release checks passed and v1.3.0 is published;
see the [v1.3 release checklist](v1_3_release_checklist.md). K7a API/result compatibility review, K7b local preflight, K7c release-identity alignment, and the exact-candidate local and remote validation gates all passed before release tagging.

## Start here

- New users: [Installation](installation.md) and [Quick start](quickstart.md)
- Researchers: [Scientific scope and assumptions](scientific_scope.md)
- Optical modelling: [Optical programming](optics.md)
- Model developers: [Software architecture](architecture.md) and [Developer guide](developer.md)
- Advanced transport development: [Phase J scope and contracts](advanced_transport.md)
- Reproducibility: [Validation](validation.md) and [Reproducibility and benchmarking](reproducibility.md)

## Model map

```text
Device and materials
        ↓
State initialization: P0, P1, P2 for each FG
        ↓
Electrostatics and local field profile
        ↓
Occupancy kinetics + WKB transport
        ↓
Optional optical absorption + photo-assisted transitions
        ↓
Conservative inter-FG redistribution
        ↓
C-V, transient, retention, and electro-optical outputs
        ↓
Validation, golden references, benchmarks, manifest
```

## Scientific positioning

NCMemSim is intended for mechanism studies and DTCO, not as a full
multidimensional TCAD replacement.

Its value lies in explicit assumptions, modular physics, transparent per-FG
state variables, deterministic regression testing, and a workflow that can be
calibrated against experiment.

### Current status

The v0.11.0 release adds the Phase F experimental fitting and calibration
layer while retaining the Phase E optical-programming implementation and its
regression baseline.

Phase G / v0.12.0 adds deterministic, reproducible design-space exploration
with explicit variables, units, constraints, metrics and provenance, stable
experiment definitions, multi-objective Pareto analysis, grid sensitivity
and exportable reports. G0–G7 implementation and validation are complete;
v0.12.0 is tagged and published, and the DTCO branch is integrated in `main`.

The Phase D electrical framework includes:

- multi-floating-gate state dynamics;
- electrostatic coupling;
- local field profiles;
- inter-FG transport;
- retention;
- validation;
- golden-reference regression;
- benchmarking;
- reproducibility support.

Phase E adds:

- monochromatic optical sources;
- wavelength-dependent Ge/GeSn optical response;
- direct-Gamma absorption;
- indirect phonon-assisted absorption;
- Urbach-tail absorption;
- Beer-Lambert floating-gate absorption;
- absorbed photon flux and generation;
- photo-assisted 0 -> 1 and 1 -> 2 transitions;
- combined electrical and optical programming;
- optical support in relaxation, voltage sweeps, and C-V simulation;
- SWIR wavelength and programming benchmarks;
- SWIR programming-voltage-reduction validation.

Phase F adds:

- structured experimental optical and device-observable datasets;
- deterministic bounded least-squares fitting;
- local uncertainty and identifiability diagnostics;
- explicit FITTED versus CALIBRATED provenance;
- independent-validation calibration qualification;
- GeSn near-edge real-data fitting with a preserved NOT_CALIBRATED holdout
  result;
- synthetic device-level electrical, retention, and electro-optical recovery
  workflows;
- multi-condition photo-capture fitting and auditable qualification.


Phase G adds canonical binding/unit contracts, deterministic Cartesian sweeps,
metrics and feasibility constraints, Pareto fronts, adjacent-grid sensitivity,
and reproducible report exports.

The stable-release preparation passed more than 2200 tests, including the
retained Phase G/H/I suites and stability-contract checks. It also passed strict
documentation and clean installed distributions locally on Python 3.13, plus
the Python 3.11–3.13 CI matrix and Documentation workflow.

Regression against the retained V5.3 electrical reference remains part of the
validation suite. The legacy timestep inconsistency identified during v0.9.1
release validation remains corrected and covered by regression testing.

The v0.10.0 optical model is a compact physics model. Absolute optical
absorption amplitudes and photo-capture efficiencies are not yet experimentally
calibrated, and the current implementation does not include effects such as
Franz-Keldysh absorption, Stark shifts, state filling, explicit
strain-dependent absorption, nanocrystal quantum-confinement corrections, or
sequential optical attenuation through multiple floating gates.
