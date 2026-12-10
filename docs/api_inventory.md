# API source inventory

Generated from the audited source baseline. [Compatibility preparation](api_compatibility.md)
and [result contracts](api_results.md) distinguish observed behavior from v1.0 approval.

Coverage: 156 package source modules; 801 explicit export paths; 267 distinct documented Python import paths.

Source signatures retain `self`/`cls` and unevaluated defaults. Dataclass fields below are
declared fields, not a synthesized inherited constructor. Properties are shown as methods
with their decorators. Public spelling alone does not approve an internal helper.

The [JSON inventory](api_inventory.json) includes structured parameters, field defaults,
assignment expressions and documented imports for compatibility review.

## ncmemsim

`ncmemsim/__init__.py`

Explicit exports: `__version__`, `BenchmarkRecord`, `CVResult`, `CompactCouplingModel`, `CouplingModel`, `CouplingResult`, `Device`, `DeviceBuilder`, `DeviceState`, `ElectrostaticsEngine`, `ElectrostaticsResult`, `FieldProfile`, `FieldSolver1D`, `FloatingGateLayer`, `FloatingGateState`, `HFO2`, `KineticsConfig`, `Layer`, `LightSource`, `LinkTransportResult`, `Material`, `NanocrystalMaterial`, `NodeKind`, `OccupancyEngine`, `PhysicsModel`, `RateArrays`, `RetentionConfig`, `RetentionResult`, `RetentionSolver`, `SILICON`, `SIO2`, `SemiconductorConfig`, `SimulationConfig`, `Simulator`, `SweepResult`, `TransportConfig`, `TransportEngine`, `TransportNode`, `TransportStepResult`, `TunnelLink`, `TunnelNetwork`, `TunnelingConfig`, `TunnelingEngine`, `ValidationIssue`, `ValidationReport`, `benchmark_case`, `build_golden_suite`, `build_reproducibility_manifest`, `compare_golden`, `make_ge`, `make_gesn`, `make_v53_reference_device`, `run_benchmark_suite`, `validate_device_physics`, `validate_field_profile`, `validate_internal_charge_conservation`, `validate_probabilities`, `validate_simulation`, `write_benchmark_report`, `write_golden_suite`


## ncmemsim._version

`ncmemsim/_version.py`

No explicit export list; documented entry points need individual approval.


## ncmemsim.barrier_contracts

`ncmemsim/barrier_contracts.py`

Explicit exports: `BarrierProvenance`, `BarrierSegment`, `BarrierProfile`, `BarrierEvaluationSpec`, `barrier_energy_eV_to_J`

- `barrier_energy_eV_to_J(energy_eV)`
### BarrierProvenance

Bases: `_Owned`.

Constructor: `__init__(self, parameter_status, source, evidence, applicability, limitations)`.

- `from_dict(cls, raw)`; `classmethod`.

### BarrierSegment

Bases: `_Owned`.

Constructor: `__init__(self, segment_id, length_m, start_potential_energy_J, end_potential_energy_J, effective_mass_m0, provenance)`.

- `from_dict(cls, raw)`; `classmethod`.

### BarrierProfile

Bases: `_Owned`.

Constructor: `__init__(self, profile_id, segments, incident_energy_J, energy_reference, axis_origin, positive_axis_direction, traversal_direction, source_contact, destination_contact, applicability, limitations)`.

- `total_length_m(self)`; `property`.
- `reversed(self)`.
- `from_dict(cls, raw)`; `classmethod`.

### BarrierEvaluationSpec

Bases: `_Owned`.

Constructor: `__init__(self, profile, exponent_atol, exponent_rtol, reference_scope)`.

- `from_dict(cls, raw)`; `classmethod`.


## ncmemsim.barrier_evaluation

`ncmemsim/barrier_evaluation.py`

Explicit exports: `BarrierEvaluationResult`, `evaluate_barrier_profile`

### BarrierEvaluationResult

Bases: `_Owned`.

Constructor: `__init__(self, request)`.

- `summary(self)`; `property`.
- `segments(self)`; `property`.
- `from_dict(cls, raw)`; `classmethod`.

- `evaluate_barrier_profile(request)`

## ncmemsim.barrier_reporting

`ncmemsim/barrier_reporting.py`

Explicit exports: `BarrierStudyReport`, `write_barrier_study_report`, `load_barrier_study_bundle`

### BarrierStudyReport

Bases: `_Owned`.

Constructor: `__init__(self, title, cases)`.

- `from_dict(cls, raw)`; `classmethod`.

- `write_barrier_study_report(report, destination)`
- `load_barrier_study_bundle(destination)`

## ncmemsim.barrier_transport

`ncmemsim/barrier_transport.py`

Explicit exports: `BarrierTransportContext`, `BarrierLinkAttachment`, `BarrierTransportSpec`, `ProfiledLinkTransportResult`, `ProfiledTransportStepResult`, `BarrierTransportEngine`

### BarrierTransportContext

Bases: `_Owned`.

Constructor: `__init__(self, snapshot)`.

- `snapshot(self)`; `property`.
- `from_dict(cls, raw)`; `classmethod`.

### BarrierLinkAttachment

Bases: `_Owned`.

Constructor: `__init__(self, link_id, request, segment_layer_names)`.

- `from_dict(cls, raw)`; `classmethod`.

### BarrierTransportSpec

Bases: `_Owned`.

Constructor: `__init__(self, context_hash, attachments=(), enabled=False)`.

- `from_dict(cls, raw)`; `classmethod`.

### ProfiledLinkTransportResult

Bases: none.

Decorators: `_dataclass(frozen=True)`.

- Field `baseline: _Link`; required declaration.
- Field `selected: _Link`; required declaration.
- Field `status: str`; required declaration.
- Field `context: BarrierTransportContext`; required declaration.
- Field `provider_id: str`; required declaration.
- Field `specification_hash: str`; required declaration.
- Field `attachment_hash: str | None`; default expression `None`.
- Field `evaluation: object | None`; default expression `None`.
- Field `failure: str | None`; default expression `None`.
- `link_id(self)`; `property`.
- `kind(self)`; `property`.
- `field_V_m(self)`; `property`.
- `potential_difference_V(self)`; `property`.
- `transmission(self)`; `property`.
- `forward_rate_Hz(self)`; `property`.
- `backward_rate_Hz(self)`; `property`.
- `net_electron_flux_m2_s(self)`; `property`.
- `left_fg_index(self)`; `property`.
- `right_fg_index(self)`; `property`.
- `to_dict(self)`.

### ProfiledTransportStepResult

Bases: none.

Decorators: `_dataclass(frozen=True)`.

- Field `baseline: _Step`; required declaration.
- Field `context: BarrierTransportContext`; required declaration.
- Field `specification: BarrierTransportSpec`; required declaration.
- Field `provider_id: str`; required declaration.
- Field `links: tuple[ProfiledLinkTransportResult, ...]`; required declaration.
- Field `net_electron_flux_by_fg_m2_s: _np.ndarray`; required declaration.
- `inter_fg_fluxes_m2_s(self)`; `property`.
- `to_dict(self)`.

### BarrierTransportEngine

Bases: none.

Constructor: `__init__(self, baseline, provider=None, provider_id=None)`.

- `config(self)`; `property`.
- `tunneling(self)`; `property`.
- `build_network(self, device)`.
- `capture_context(self, device, state, field_profile, occupancy_engine)`.
- `evaluate(self, device, state, field_profile, occupancy_engine)`.
- `step(self, device, state, field_profile, occupancy_engine, dt_s)`.


## ncmemsim.benchmark

`ncmemsim/benchmark.py`

No explicit export list; documented entry points need individual approval.

### BenchmarkRecord

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `case: str`; required declaration.
- Field `n_fgs: int`; required declaration.
- Field `elapsed_s: float`; required declaration.
- Field `peak_memory_bytes: int`; required declaration.
- Field `qfg_C_m2: float`; required declaration.

- `benchmark_case(n_fgs: int, repeats: int=3) -> BenchmarkRecord`
- `run_benchmark_suite(repeats: int=3) -> list[BenchmarkRecord]`
- `write_benchmark_report(path: str | Path, repeats: int=3) -> Path`

## ncmemsim.builder

`ncmemsim/builder.py`

No explicit export list; documented entry points need individual approval.

- `seq(v, n, label)`
- `mats(v, n)`
### DeviceBuilder

Bases: none.

- `v1(n_fgs, nc_material=None, control_hfo2_nm=35.0, control_sio2_nm=3.0, fg_thickness_nm=15.0, inter_fg_sio2_nm=4.0, inter_fg_hfo2_nm=4.0, tunnel_hfo2_nm=10.0, tunnel_sio2_nm=2.0, nc_diameter_nm=5.0, nc_volume_fraction=0.6, active_fraction=0.22, name=None)`; `staticmethod`.
- `v2(n_fgs, nc_material=None, control_sio2_nm=20.0, fg_thickness_nm=12.0, inter_fg_sio2_nm=4.0, tunnel_sio2_nm=8.0, nc_diameter_nm=5.0, nc_volume_fraction=0.6, active_fraction=0.22, name=None)`; `staticmethod`.


## ncmemsim.calibration

`ncmemsim/calibration.py`

Explicit exports: `CalibrationCriteria`, `CalibrationCriterionResult`, `CalibrationQualification`, `qualify_calibration`

### CalibrationCriteria

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `max_validation_rmse: float | None`; default expression `None`.
- Field `max_validation_mae: float | None`; default expression `None`.
- Field `min_validation_r2: float | None`; default expression `None`.
- Field `max_scaled_condition_number: float | None`; default expression `None`.
- Field `require_distinct_validation_dataset: bool`; default expression `True`.
- Field `require_local_identifiability: bool`; default expression `True`.
- Field `require_covariance: bool`; default expression `True`.
- `to_dict(self) -> dict[str, Any]`.
- `criteria_hash(self) -> str`.

### CalibrationCriterionResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `passed: bool`; required declaration.
- Field `observed_value: float | bool | str | None`; required declaration.
- Field `comparison: str`; required declaration.
- Field `threshold: float | bool | str | None`; required declaration.
- Field `notes: str | None`; default expression `None`.
- `to_dict(self) -> dict[str, Any]`.

### CalibrationQualification

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `fit_dataset_hash: str`; required declaration.
- Field `validation_dataset_hash: str`; required declaration.
- Field `criteria: CalibrationCriteria`; required declaration.
- Field `validation_objective: ObjectiveEvaluation`; required declaration.
- Field `uncertainty_diagnostics: FitUncertaintyDiagnostics`; required declaration.
- Field `criterion_results: tuple[CalibrationCriterionResult, ...]`; required declaration.
- `eligible_for_calibration(self) -> bool`; `property`.
- `failed_criteria(self) -> tuple[str, ...]`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `qualification_hash(self) -> str`.

- `qualify_calibration(fit_result: DeterministicFitResult, uncertainty_diagnostics: FitUncertaintyDiagnostics, *, fit_dataset_hash: str, validation_dataset_hash: str, validation_objective: ObjectiveEvaluation, criteria: CalibrationCriteria) -> CalibrationQualification`

## ncmemsim.composition

`ncmemsim/composition.py`

No explicit export list; documented entry points need individual approval.

- `eps_r_gesn(x_sn: float, bowing: float=0.0) -> float`
- `bandgap_gesn_eV(x_sn: float, bowing: float=2.4) -> float`
- `effective_mass_gesn_m0(x_sn: float, bowing: float=0.0) -> float`
- `barrier_gesn_eV(x_sn: float, phi_ge_eV: float, phi_sn_eV: float, bowing: float=0.0) -> float`

## ncmemsim.constants

`ncmemsim/constants.py`

No explicit export list; documented entry points need individual approval.


## ncmemsim.coulomb_reporting

`ncmemsim/coulomb_reporting.py`

Explicit exports: `CoulombStudyReport`, `write_coulomb_study_bundle`, `load_coulomb_study_bundle`

### CoulombStudyReport

Bases: `_Owned`.

Constructor: `__init__(self, title, cases)`.

- `from_dict(cls, raw)`; `classmethod`.

- `write_coulomb_study_bundle(report, destination)`
- `load_coulomb_study_bundle(destination)`

## ncmemsim.coupling

`ncmemsim/coupling.py`

No explicit export list; documented entry points need individual approval.

### CouplingResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `qfg_by_fg_C_m2: np.ndarray`; required declaration.
- Field `sensitivity_factors: np.ndarray`; required declaration.
- Field `coefficients_m2_F: np.ndarray`; required declaration.
- Field `delta_vfb_by_fg_V: np.ndarray`; required declaration.
- Field `delta_vfb_V: float`; required declaration.
- Field `matrix_m2_F: np.ndarray`; required declaration.

### CouplingModel

Bases: none.

- `sensitivity_factors(self, device) -> np.ndarray`.
- `evaluate(self, device, qfg_by_fg_C_m2, cox_F_m2: float) -> CouplingResult`.

### CompactCouplingModel

Bases: `CouplingModel`.

Constructor: `__init__(self, *, legacy_single_fg: bool=False)`.

- `sensitivity_factors(self, device) -> np.ndarray`.
- `evaluate(self, device, qfg_by_fg_C_m2, cox_F_m2: float) -> CouplingResult`.


## ncmemsim.device

`ncmemsim/device.py`

No explicit export list; documented entry points need individual approval.

### Device

Bases: none.

Decorators: `dataclass`.

- Field `name: str`; required declaration.
- Field `architecture: str`; required declaration.
- Field `layers: list`; required declaration.
- Field `gate_work_function_eV: float`; default expression `4.8`.
- Field `substrate_doping_m3: float`; default expression `1e+21`.
- Field `temperature_K: float`; default expression `300.0`.
- Field `metadata: dict[str, Any]`; default expression `field(default_factory=dict)`.
- `validate(self)`.
- `floating_gates(self)`.
- `number_of_fgs(self)`.
- `total_thickness_nm(self)`.
- `layer_positions_nm(self)`.
- `get_layer(self, name)`.
- `electrical_thickness_nm(self)`.
- `equivalent_dielectric_capacitance_F_m2(self)`.
- `to_dict(self)`.


## ncmemsim.device_calibration

`ncmemsim/device_calibration.py`

Explicit exports: `DeviceCalibrationContext`, `DeviceCalibrationSpec`, `DeviceFitParameterBinding`, `DeviceFitTarget`, `apply_device_calibration_parameters`

### DeviceFitTarget

Bases: `str`, `Enum`.

- Assignment `FG_ELECTRICALLY_ACTIVE_FRACTION = 'fg.electrically_active_fraction'`.
- Assignment `FG_NC_VOLUME_FRACTION = 'fg.nc_volume_fraction'`.
- Assignment `FG_NC_DIAMETER_NM = 'fg.nc_diameter_nm'`.
- Assignment `FG_PHI_BARRIER_PROG_EV = 'fg.phi_barrier_prog_eV'`.
- Assignment `FG_PHI_BARRIER_ERASE_EV = 'fg.phi_barrier_erase_eV'`.
- Assignment `KINETICS_NU0_HZ = 'kinetics.nu0_Hz'`.
- Assignment `KINETICS_NU1_HZ = 'kinetics.nu1_Hz'`.
- Assignment `KINETICS_NU2_HZ = 'kinetics.nu2_Hz'`.
- Assignment `KINETICS_CAPACITANCE_EPS_R = 'kinetics.capacitance_eps_r'`.
- Assignment `TUNNELING_INJECTION_ENERGY_EV = 'tunneling.injection_energy_eV'`.
- Assignment `TUNNELING_OXIDE_EFFECTIVE_MASS_M0 = 'tunneling.oxide_effective_mass_m0'`.
- Assignment `TUNNELING_FIELD_COUPLING_FACTOR = 'tunneling.field_coupling_factor'`.
- Assignment `TUNNELING_ACTIVATION_BETA_V_INV = 'tunneling.activation_beta_V_inv'`.
- Assignment `PHOTO_CAPTURE_EFFICIENCY = 'photo.photo_capture_efficiency'`.
- Assignment `SIMULATION_QFIX_C_M2 = 'simulation.qfix_C_m2'`.
- Assignment `SIMULATION_QIT_C_M2 = 'simulation.qit_C_m2'`.

### DeviceFitParameterBinding

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `parameter_name: str`; required declaration.
- Field `target: DeviceFitTarget`; required declaration.
- Field `fg_index: int | None`; default expression `None`.
- `canonical_unit(self) -> str | None`; `property`.
- `target_key(self) -> str`; `property`.
- `to_dict(self) -> dict`.

### DeviceCalibrationSpec

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `parameter_set: FitParameterSet`; required declaration.
- Field `bindings: tuple[DeviceFitParameterBinding, ...]`; required declaration.
- Field `name: str`; default expression `'device-calibration-v1'`.
- Field `notes: str | None`; default expression `None`.
- `identifiability_warnings(self) -> tuple[str, ...]`; `property`.
- `to_dict(self) -> dict`.
- `specification_hash(self) -> str`.

### DeviceCalibrationContext

Bases: none.

Decorators: `dataclass`.

- Field `device: Device`; required declaration.
- Field `physics: PhysicsModel`; required declaration.
- Field `simulation_config: SimulationConfig`; required declaration.
- Field `specification_hash: str`; required declaration.
- Field `parameter_values: dict[str, float]`; required declaration.
- Field `identifiability_warnings: tuple[str, ...]`; required declaration.
- Field `photo_config: PhotoTransitionConfig | None`; default expression `None`.
- `parameter_application_manifest(self) -> dict`.
- `parameter_application_hash(self) -> str`.

- `apply_device_calibration_parameters(base_device: Device, base_physics: PhysicsModel, base_simulation_config: SimulationConfig, spec: DeviceCalibrationSpec, values: np.ndarray | Sequence[float], *, base_photo_config: PhotoTransitionConfig | None=None) -> DeviceCalibrationContext`

## ncmemsim.device_fit

`ncmemsim/device_fit.py`

Explicit exports: `CVCalibrationProtocol`, `DeviceCVFitResult`, `fit_single_parameter_cv_dataset`

### CVCalibrationProtocol

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `vmin_V: float`; default expression `-3.0`.
- Field `vmax_V: float`; default expression `3.0`.
- Field `points: int`; default expression `121`.
- `to_dict(self) -> dict`.
- `protocol_hash(self) -> str`.

### DeviceCVFitResult

Bases: none.

Decorators: `dataclass`.

- Field `dataset_id: str`; required declaration.
- Field `dataset_hash: str`; required declaration.
- Field `calibration_specification_hash: str`; required declaration.
- Field `protocol: CVCalibrationProtocol`; required declaration.
- Field `numerical_result: DeterministicFitResult`; required declaration.
- Field `objective: DeviceObjectiveEvaluation`; required declaration.
- Field `fitted_context: DeviceCalibrationContext`; required declaration.
- Field `cv_result: CVResult`; required declaration.
- `fitted_parameter_values(self) -> dict[str, float]`; `property`.
- `scientific_status(self) -> str`; `property`.
- `to_dict(self) -> dict`.

- `fit_single_parameter_cv_dataset(dataset: DeviceObservableDataset, *, base_device: Device, base_physics: PhysicsModel, base_simulation_config: SimulationConfig, calibration_spec: DeviceCalibrationSpec, protocol: CVCalibrationProtocol, least_squares_config: LeastSquaresConfig | None=None) -> DeviceCVFitResult`

## ncmemsim.device_objectives

`ncmemsim/device_objectives.py`

Explicit exports: `DeviceObjectiveEvaluation`, `evaluate_cv_objective`, `evaluate_memory_window_vs_program_voltage_objective`, `evaluate_memory_window_vs_programming_time_objective`, `evaluate_retention_objective`, `interpolate_without_extrapolation`

### DeviceObjectiveEvaluation

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `dataset_id: str`; required declaration.
- Field `dataset_hash: str`; required declaration.
- Field `independent_variable_name: str`; required declaration.
- Field `observable_name: str`; required declaration.
- Field `predicted_values: np.ndarray`; required declaration.
- Field `objective: ObjectiveEvaluation`; required declaration.
- Field `simulation_point_count: int`; required declaration.
- Field `interpolation_used: bool`; required declaration.
- Field `unmodeled_condition_names: tuple[str, ...]`; default expression `()`.
- `to_dict(self) -> dict`.

- `interpolate_without_extrapolation(experimental_x: np.ndarray | Sequence[float], simulation_x: np.ndarray | Sequence[float], simulation_y: np.ndarray | Sequence[float]) -> tuple[np.ndarray, bool]`
- `evaluate_cv_objective(dataset: DeviceObservableDataset, result: CVResult) -> DeviceObjectiveEvaluation`
- `evaluate_memory_window_vs_program_voltage_objective(dataset: DeviceObservableDataset, *, program_voltages_V: np.ndarray | Sequence[float], cv_results: Sequence[CVResult], program_pulse_width_s: float) -> DeviceObjectiveEvaluation`
- `evaluate_memory_window_vs_programming_time_objective(dataset: DeviceObservableDataset, *, programming_times_s: np.ndarray | Sequence[float], cv_results: Sequence[CVResult], program_voltage_V: float) -> DeviceObjectiveEvaluation`
- `evaluate_retention_objective(dataset: DeviceObservableDataset, result: RetentionResult, *, retention_gate_voltage_V: float) -> DeviceObjectiveEvaluation`

## ncmemsim.device_photo_experiment

`ncmemsim/device_photo_experiment.py`

Explicit exports: `SamplePlaneIllumination`, `DevicePhotoExperiment`, `DevicePhotoPrediction`, `build_device_photo_experiment`, `predict_device_photo_experiment`

### SamplePlaneIllumination

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `wavelength_nm: float`; required declaration.
- Field `sample_power_W: float`; required declaration.
- Field `uniform_spot_area_m2: float`; required declaration.
- Field `exposure_time_s: float`; required declaration.
- Field `evidence: SpectralEvidence`; required declaration.
- Field `delivery_statement: str`; required declaration.
- `source(self)`; `property`.
- `summary(self)`; `property`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

### DevicePhotoExperiment

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `illumination: SamplePlaneIllumination`; required declaration.
- Field `spectral_context: SpectralSimulationContext`; required declaration.
- Field `protocol: SpectralPulseProtocol`; required declaration.
- Field `capture_efficiency: float`; required declaration.
- Field `initial_state_json: str`; required declaration.
- Field `device_area_m2: float`; required declaration.
- Field `initial_preparation_evidence: str`; required declaration.
- Field `assumptions: str`; required declaration.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

- `build_device_photo_experiment(name, resolution, illumination: SamplePlaneIllumination, protocol: SpectralPulseProtocol, *, capture_efficiency: float, initial_state: DeviceState, device_area_m2: float, initial_preparation_evidence: str, assumptions: str, direction: str, passive_layers: tuple, wavelength_min_nm: float, wavelength_max_nm: float, evidence: SpectralEvidence)`
### DevicePhotoPrediction

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `record_json: str`; required declaration.
- `summary(self)`; `property`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

- `predict_device_photo_experiment(experiment: DevicePhotoExperiment)`

## ncmemsim.dtco

`ncmemsim/dtco/__init__.py`

Explicit exports: `DTCOReport`, `build_dtco_report`, `write_dtco_report`, `SensitivityEligibility`, `SensitivityAnalysisSpec`, `SensitivityEdge`, `SensitivityAnalysisResult`, `analyze_sensitivity`, `ParetoAnalysisResult`, `ParetoAnalysisSpec`, `ParetoPointResult`, `analyze_pareto`, `ConstraintEvaluation`, `ConstraintOperator`, `MetricAnalysisResult`, `MetricAnalysisSpec`, `MetricConstraint`, `MetricDefinition`, `MetricPointResult`, `ObjectiveDirection`, `analyze_sweep`, `SweepPoint`, `SweepPointResult`, `SweepResult`, `iter_cartesian_points`, `run_cartesian_sweep`, `AppliedExperimentPoint`, `BindingApplicationError`, `BindingScope`, `DesignVariable`, `DesignVariableRole`, `ExperimentSpec`, `OperatingBindingError`, `OperatingProtocol`, `ParameterBinding`, `ScalarValue`, `apply_device_binding`, `apply_device_bindings`, `apply_experiment_design_point`, `apply_experiment_point`, `apply_operating_binding`, `apply_operating_bindings`, `VariationKind`, `VariationProvenance`, `UniformVariation`, `TruncatedNormalVariation`, `VariationDefinition`, `SamplingSpec`, `SampleManifest`, `SamplingError`, `sample_variations`, `SamplePoint`, `SamplePointResult`, `PropagationResult`, `propagate_samples`, `SampleAnalysisSpec`, `SampleMetricPointResult`, `SampleAnalysisResult`, `analyze_samples`, `NominalResult`, `NominalComparison`, `evaluate_nominal`, `compare_nominal`, `RobustStatistic`, `RobustFailurePolicy`, `RobustObjective`, `RobustParetoSpec`, `RobustParetoResult`, `analyze_robust_pareto`, `RobustDTCOReport`, `build_robust_dtco_report`, `write_robust_dtco_report`


## ncmemsim.dtco.binding

`ncmemsim/dtco/binding.py`

Explicit exports: `BindingApplicationError`, `apply_device_binding`, `apply_device_bindings`, `apply_experiment_design_point`

### BindingApplicationError

Bases: `ValueError`.


- `apply_device_binding(base_device: Device, binding: ParameterBinding, value: ScalarValue) -> Device`
- `apply_device_bindings(base_device: Device, assignments: Iterable[tuple[ParameterBinding, ScalarValue]]) -> Device`
- `apply_experiment_design_point(spec: ExperimentSpec, base_device: Device, values_by_name: Mapping[str, ScalarValue]) -> Device`

## ncmemsim.dtco.metrics

`ncmemsim/dtco/metrics.py`

Explicit exports: `ObjectiveDirection`, `ConstraintOperator`, `MetricDefinition`, `MetricConstraint`, `MetricAnalysisSpec`, `ConstraintEvaluation`, `MetricPointResult`, `MetricAnalysisResult`, `analyze_sweep`

### ObjectiveDirection

Bases: `str`, `Enum`.

- Assignment `MINIMIZE = 'minimize'`.
- Assignment `MAXIMIZE = 'maximize'`.

### ConstraintOperator

Bases: `str`, `Enum`.

- Assignment `LE = '<='`.
- Assignment `GE = '>='`.

### MetricDefinition

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `path: tuple[str | int, ...]`; required declaration.
- Field `unit: str`; required declaration.
- Field `direction: ObjectiveDirection | None`; default expression `None`.
- `extract(self, output: dict[str, Any]) -> int | float`.
- `to_dict(self) -> dict[str, Any]`.
- `definition_hash(self) -> str`; `property`.

### MetricConstraint

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `metric_name: str`; required declaration.
- Field `operator: ConstraintOperator`; required declaration.
- Field `threshold: int | float`; required declaration.
- Field `unit: str`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `definition_hash(self) -> str`; `property`.

### MetricAnalysisSpec

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `metrics: tuple[MetricDefinition, ...]`; required declaration.
- Field `constraints: tuple[MetricConstraint, ...]`; default expression `()`.
- `to_dict(self) -> dict[str, Any]`.
- `definition_hash(self) -> str`; `property`.

### ConstraintEvaluation

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `constraint: MetricConstraint`; required declaration.
- Field `value: int | float`; required declaration.
- `satisfied(self) -> bool`; `property`.
- `to_dict(self) -> dict[str, Any]`.

### MetricPointResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `source: SweepPointResult`; required declaration.
- Field `status: str`; required declaration.
- Field `metric_values: tuple[tuple[str, int | float], ...]`; default expression `()`.
- Field `constraints: tuple[ConstraintEvaluation, ...]`; default expression `()`.
- Field `failure_stage: str | None`; default expression `None`.
- Field `error_type: str | None`; default expression `None`.
- Field `error_message: str | None`; default expression `None`.
- `metrics(self) -> dict[str, int | float]`; `property`.
- `to_dict(self) -> dict[str, Any]`.

### MetricAnalysisResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `spec: MetricAnalysisSpec`; required declaration.
- Field `source_sweep: SweepResult`; required declaration.
- Field `points: tuple[MetricPointResult, ...]`; required declaration.
- `feasible_count(self) -> int`; `property`.
- `infeasible_count(self) -> int`; `property`.
- `failure_count(self) -> int`; `property`.
- `analysis_hash(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `to_json(self) -> str`.
- `result_hash(self) -> str`; `property`.

- `analyze_sweep(sweep: SweepResult, spec: MetricAnalysisSpec) -> MetricAnalysisResult`

## ncmemsim.dtco.operating

`ncmemsim/dtco/operating.py`

Explicit exports: `AppliedExperimentPoint`, `OperatingBindingError`, `OperatingProtocol`, `apply_experiment_point`, `apply_operating_binding`, `apply_operating_bindings`

### OperatingBindingError

Bases: `ValueError`.


### AppliedExperimentPoint

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `device: Device`; required declaration.
- Field `operating_protocol: OperatingProtocol`; required declaration.
- Field `values_by_name: tuple[tuple[str, ScalarValue], ...]`; required declaration.

- `apply_operating_binding(base_protocol: OperatingProtocol, binding: ParameterBinding, value: ScalarValue) -> OperatingProtocol`
- `apply_operating_bindings(base_protocol: OperatingProtocol, assignments: Iterable[tuple[ParameterBinding, ScalarValue]]) -> OperatingProtocol`
- `apply_experiment_point(spec: ExperimentSpec, base_device: Device, base_protocol: OperatingProtocol, values_by_name: Mapping[str, ScalarValue]) -> AppliedExperimentPoint`

## ncmemsim.dtco.pareto

`ncmemsim/dtco/pareto.py`

Explicit exports: `ParetoAnalysisSpec`, `ParetoPointResult`, `ParetoAnalysisResult`, `analyze_pareto`

### ParetoAnalysisSpec

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `objective_names: tuple[str, ...]`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `definition_hash(self) -> str`; `property`.

### ParetoPointResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `source: MetricPointResult`; required declaration.
- Field `rank: int | None`; required declaration.
- Field `objective_values: tuple[tuple[str, int | float], ...]`; default expression `()`.
- `exclusion_reason(self) -> str | None`; `property`.
- `to_dict(self) -> dict[str, Any]`.

### ParetoAnalysisResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `spec: ParetoAnalysisSpec`; required declaration.
- Field `source_analysis: MetricAnalysisResult`; required declaration.
- Field `points: tuple[ParetoPointResult, ...]`; required declaration.
- Field `fronts: tuple[tuple[int, ...], ...]`; required declaration.
- `pareto_indices(self) -> tuple[int, ...]`; `property`.
- `ranked_count(self) -> int`; `property`.
- `excluded_count(self) -> int`; `property`.
- `analysis_hash(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `to_json(self) -> str`.
- `result_hash(self) -> str`; `property`.

- `analyze_pareto(analysis: MetricAnalysisResult, spec: ParetoAnalysisSpec | None=None) -> ParetoAnalysisResult`

## ncmemsim.dtco.propagation

`ncmemsim/dtco/propagation.py`

Explicit exports: `SamplePoint`, `SamplePointResult`, `PropagationResult`, `propagate_samples`

### SamplePoint

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `manifest_hash: str`; required declaration.
- Field `index: int`; required declaration.
- Field `values_by_name: tuple[tuple[str, ScalarValue], ...]`; required declaration.
- `assignments(self) -> dict[str, ScalarValue]`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `point_hash(self) -> str`; `property`.

### SamplePointResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `point: SamplePoint`; required declaration.
- Field `status: str`; required declaration.
- Field `output_json: str | None`; default expression `None`.
- Field `failure_stage: str | None`; default expression `None`.
- Field `error_type: str | None`; default expression `None`.
- Field `error_message: str | None`; default expression `None`.
- `output(self) -> dict[str, Any] | None`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `result_hash(self) -> str`; `property`.

### PropagationResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `manifest: SampleManifest`; required declaration.
- Field `study_json: str`; required declaration.
- Field `points: tuple[SamplePointResult, ...]`; required declaration.
- `nominal_hash(self) -> str`; `property`.
- `study_hash(self) -> str`; `property`.
- `success_count(self) -> int`; `property`.
- `failure_count(self) -> int`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `to_json(self) -> str`.
- `result_hash(self) -> str`; `property`.

- `propagate_samples(manifest: SampleManifest, base_device: Device, evaluator: SampleEvaluator, *, evaluation_id: str, evaluation_parameters: dict[str, Any] | None=None, base_protocol: OperatingProtocol | None=None) -> PropagationResult`

## ncmemsim.dtco.reporting

`ncmemsim/dtco/reporting.py`

Explicit exports: `DTCOReport`, `build_dtco_report`, `write_dtco_report`

### DTCOReport

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `payload_json: str`; required declaration.
- `report_hash(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `to_json(self) -> str`.
- `from_json(cls, value: str) -> DTCOReport`; `classmethod`.
- `points_csv(self) -> str`.
- `sensitivity_csv(self) -> str`.
- `to_markdown(self) -> str`.

- `build_dtco_report(analysis: MetricAnalysisResult, *, name: str='DTCO report', pareto: ParetoAnalysisResult | None=None, sensitivity: SensitivityAnalysisResult | None=None, metadata: dict[str, Any] | None=None) -> DTCOReport`
- `write_dtco_report(report: DTCOReport, output_dir: str | Path) -> tuple[Path, ...]`

## ncmemsim.dtco.robust

`ncmemsim/dtco/robust.py`

Explicit exports: `NominalResult`, `NominalComparison`, `evaluate_nominal`, `compare_nominal`, `RobustStatistic`, `RobustFailurePolicy`, `RobustObjective`, `RobustParetoSpec`, `RobustParetoResult`, `analyze_robust_pareto`

### NominalResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `nominal_json: str`; required declaration.
- Field `evaluation_json: str`; required declaration.
- Field `status: str`; required declaration.
- Field `output_json: str | None`; default expression `None`.
- Field `failure_stage: str | None`; default expression `None`.
- Field `error_type: str | None`; default expression `None`.
- Field `error_message: str | None`; default expression `None`.
- Field `runtime_json: str`; default expression `field(init=False, repr=False)`.
- `nominal_hash(self) -> str`; `property`.
- `output(self) -> dict[str, Any] | None`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `result_hash(self) -> str`; `property`.

- `evaluate_nominal(base_device: Device, evaluator: Callable, *, evaluation_id: str, evaluation_parameters: dict[str, Any] | None=None, base_protocol: OperatingProtocol | None=None) -> NominalResult`
### NominalComparison

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `source: SampleAnalysisResult`; required declaration.
- Field `nominal: NominalResult`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `to_json(self) -> str`.
- `result_hash(self) -> str`; `property`.

- `compare_nominal(source: SampleAnalysisResult, nominal: NominalResult) -> NominalComparison`
### RobustStatistic

Bases: `str`, `Enum`.

- Assignment `MEAN = 'mean'`.
- Assignment `MINIMUM = 'minimum'`.
- Assignment `MAXIMUM = 'maximum'`.
- Assignment `STANDARD_DEVIATION = 'standard_deviation'`.
- Assignment `QUANTILE = 'quantile'`.

### RobustFailurePolicy

Bases: `str`, `Enum`.

- Assignment `REQUIRE_NO_FAILURES = 'require_no_failures'`.
- Assignment `ALLOW_ASSESSED_WITH_FAILURES = 'allow_assessed_with_failures'`.

### RobustObjective

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `metric_name: str`; required declaration.
- Field `unit: str`; required declaration.
- Field `direction: ObjectiveDirection`; required declaration.
- Field `statistic: RobustStatistic`; required declaration.
- Field `quantile: float | None`; default expression `None`.
- `to_dict(self) -> dict[str, Any]`.

### RobustParetoSpec

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `objectives: tuple[RobustObjective, ...]`; required declaration.
- Field `failure_policy: RobustFailurePolicy`; required declaration.
- Field `minimum_assessed_count: int`; required declaration.
- Field `minimum_observed_feasible_fraction: float`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `definition_hash(self) -> str`; `property`.

### RobustParetoResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `spec: RobustParetoSpec`; required declaration.
- Field `sources: tuple[SampleAnalysisResult, ...]`; required declaration.
- `fronts(self) -> tuple[tuple[int, ...], ...]`; `property`.
- `pareto_indices(self) -> tuple[int, ...]`; `property`.
- `analysis_hash(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `to_json(self) -> str`.
- `result_hash(self) -> str`; `property`.

- `analyze_robust_pareto(sources, spec: RobustParetoSpec) -> RobustParetoResult`

## ncmemsim.dtco.robust_reporting

`ncmemsim/dtco/robust_reporting.py`

Explicit exports: `RobustDTCOReport`, `build_robust_dtco_report`, `write_robust_dtco_report`

### RobustDTCOReport

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `payload_json: str`; required declaration.
- `report_hash(self)`; `property`.
- `to_dict(self)`.
- `to_json(self)`.
- `from_json(cls, value)`; `classmethod`.
- `samples_csv(self)`.
- `statistics_csv(self)`.
- `nominal_csv(self)`.
- `robust_csv(self)`.
- `to_markdown(self)`.

- `build_robust_dtco_report(analyses, *, name, nominal_comparisons=None, robust_pareto=None, metadata=None)`
- `write_robust_dtco_report(report, output_dir)`

## ncmemsim.dtco.sample_analysis

`ncmemsim/dtco/sample_analysis.py`

Explicit exports: `SampleAnalysisSpec`, `SampleMetricPointResult`, `SampleAnalysisResult`, `analyze_samples`

### SampleMetricPointResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `source: SamplePointResult`; required declaration.
- Field `status: str`; required declaration.
- Field `metric_values: tuple[tuple[str, int | float], ...]`; default expression `()`.
- Field `constraints: tuple[ConstraintEvaluation, ...]`; default expression `()`.
- Field `failure_stage: str | None`; default expression `None`.
- Field `error_type: str | None`; default expression `None`.
- Field `error_message: str | None`; default expression `None`.
- `metrics(self) -> dict[str, int | float]`; `property`.
- `to_dict(self) -> dict[str, Any]`.

### SampleAnalysisSpec

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `metrics: MetricAnalysisSpec`; required declaration.
- Field `quantiles: tuple[float, ...]`; default expression `(0.05, 0.5, 0.95)`.
- `to_dict(self) -> dict[str, Any]`.
- `definition_hash(self) -> str`; `property`.

### SampleAnalysisResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `spec: SampleAnalysisSpec`; required declaration.
- Field `source: PropagationResult`; required declaration.
- Field `points: tuple[SampleMetricPointResult, ...]`; required declaration.
- Field `runtime_json: str`; default expression `field(init=False, repr=False)`.
- `total_count(self) -> int`; `property`.
- `assessed_count(self) -> int`; `property`.
- `feasible_count(self) -> int`; `property`.
- `infeasible_count(self) -> int`; `property`.
- `failure_count(self) -> int`; `property`.
- `observed_feasible_fraction_all_attempted(self) -> float`; `property`.
- `conditional_feasible_fraction_assessed(self) -> float | None`; `property`.
- `failure_fraction_all_attempted(self) -> float`; `property`.
- `metric_statistics(self) -> tuple[dict[str, Any], ...]`; `property`.
- `analysis_hash(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `to_json(self) -> str`.
- `result_hash(self) -> str`; `property`.

- `analyze_samples(source: PropagationResult, spec: SampleAnalysisSpec) -> SampleAnalysisResult`

## ncmemsim.dtco.sampling

`ncmemsim/dtco/sampling.py`

No explicit export list; documented entry points need individual approval.

### SamplingSpec

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `variations: tuple[VariationDefinition, ...]`; required declaration.
- Field `seed: int`; required declaration.
- Field `sample_count: int`; required declaration.
- Field `max_draws_per_value: int`; default expression `10000`.
- `to_dict(self) -> dict[str, Any]`.
- `spec_hash(self) -> str`; `property`.

### SamplingError

Bases: `ValueError`.

Constructor: `__init__(self, sample_index: int, variation_name: str, attempts: int)`.


### SampleManifest

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `spec: SamplingSpec`; required declaration.
- Field `values: tuple[tuple[float, ...], ...]`; required declaration.
- Field `runtime: tuple[tuple[str, str], ...]`; required declaration.
- `manifest_hash(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `to_json(self) -> str`.
- `from_json(cls, text: str) -> SampleManifest`; `classmethod`.

- `sample_variations(spec: SamplingSpec) -> SampleManifest`

## ncmemsim.dtco.sensitivity

`ncmemsim/dtco/sensitivity.py`

Explicit exports: `SensitivityEligibility`, `SensitivityAnalysisSpec`, `SensitivityEdge`, `SensitivityAnalysisResult`, `analyze_sensitivity`

### SensitivityEligibility

Bases: `str`, `Enum`.

- Assignment `ASSESSED = 'assessed'`.
- Assignment `FEASIBLE_ONLY = 'feasible_only'`.

### SensitivityAnalysisSpec

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `axis_names: tuple[str, ...]`; required declaration.
- Field `metric_names: tuple[str, ...]`; required declaration.
- Field `eligibility: SensitivityEligibility`; default expression `SensitivityEligibility.ASSESSED`.
- `to_dict(self) -> dict[str, Any]`.
- `definition_hash(self) -> str`; `property`.

### SensitivityEdge

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `axis_name: str`; required declaration.
- Field `metric_name: str`; required declaration.
- Field `left_index: int`; required declaration.
- Field `right_index: int`; required declaration.
- Field `left_value: int | float`; required declaration.
- Field `right_value: int | float`; required declaration.
- Field `status: str`; required declaration.
- Field `slope: float | None`; default expression `None`.
- Field `reason: str | None`; default expression `None`.
- Field `error_type: str | None`; default expression `None`.
- `to_dict(self) -> dict[str, Any]`.

### SensitivityAnalysisResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `spec: SensitivityAnalysisSpec`; required declaration.
- Field `source_analysis: MetricAnalysisResult`; required declaration.
- Field `edges: tuple[SensitivityEdge, ...]`; required declaration.
- `summaries(self) -> tuple[dict[str, Any], ...]`; `property`.
- `analysis_hash(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `to_json(self) -> str`.
- `result_hash(self) -> str`; `property`.

- `analyze_sensitivity(analysis: MetricAnalysisResult, spec: SensitivityAnalysisSpec | None=None) -> SensitivityAnalysisResult`

## ncmemsim.dtco.spec

`ncmemsim/dtco/spec.py`

Explicit exports: `BindingScope`, `DesignVariable`, `DesignVariableRole`, `ExperimentSpec`, `ParameterBinding`, `ScalarValue`

### BindingScope

Bases: `str`, `Enum`.

- Assignment `DEVICE = 'device'`.
- Assignment `OPERATING = 'operating'`.
- Assignment `MODEL = 'model'`.

### DesignVariableRole

Bases: `str`, `Enum`.

- Assignment `GEOMETRY = 'geometry'`.
- Assignment `MATERIAL = 'material'`.
- Assignment `ELECTRICAL = 'electrical'`.
- Assignment `OPTICAL = 'optical'`.
- Assignment `MODEL = 'model'`.

### ParameterBinding

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `scope: BindingScope`; required declaration.
- Field `path: tuple[str, ...]`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `binding_id(self) -> str`; `property`.

### DesignVariable

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `binding: ParameterBinding`; required declaration.
- Field `values: tuple[ScalarValue, ...]`; required declaration.
- Field `role: DesignVariableRole`; required declaration.
- Field `unit: str | None`; default expression `None`.
- Field `provenance: ParameterProvenance | None`; default expression `None`.
- `is_numeric(self) -> bool`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `definition_hash(self) -> str`; `property`.

### ExperimentSpec

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `base_device_hash: str`; required declaration.
- Field `variables: tuple[DesignVariable, ...]`; required declaration.
- Field `base_device_name: str | None`; default expression `None`.
- Field `description: str | None`; default expression `None`.
- Field `schema_version: str`; default expression `'dtco-experiment-v1'`.
- Field `base_operating_hash: str | None`; default expression `None`.
- Field `base_operating_kind: str | None`; default expression `None`.
- `from_device(cls, *, name: str, device: 'Device', variables: Iterable[DesignVariable], description: str | None=None, operating_protocol: Any | None=None) -> 'ExperimentSpec'`; `classmethod`.
- `to_dict(self) -> dict[str, Any]`.
- `experiment_hash(self) -> str`; `property`.
- `design_point_count(self) -> int`; `property`.
- `matches_device(self, device: 'Device') -> bool`.
- `require_matching_device(self, device: 'Device') -> None`.
- `matches_operating(self, operating_protocol: Any) -> bool`.
- `require_matching_operating(self, operating_protocol: Any) -> None`.


## ncmemsim.dtco.sweep

`ncmemsim/dtco/sweep.py`

Explicit exports: `SweepPoint`, `SweepPointResult`, `SweepResult`, `iter_cartesian_points`, `run_cartesian_sweep`

### SweepPoint

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `experiment_hash: str`; required declaration.
- Field `index: int`; required declaration.
- Field `values_by_name: tuple[tuple[str, ScalarValue], ...]`; required declaration.
- `assignments(self) -> dict[str, ScalarValue]`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `point_hash(self) -> str`; `property`.

- `iter_cartesian_points(spec: ExperimentSpec) -> Iterator[SweepPoint]`
### SweepPointResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `point: SweepPoint`; required declaration.
- Field `status: str`; required declaration.
- Field `output_json: str | None`; default expression `None`.
- Field `failure_stage: str | None`; default expression `None`.
- Field `error_type: str | None`; default expression `None`.
- Field `error_message: str | None`; default expression `None`.
- `output(self) -> dict[str, Any] | None`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `result_hash(self) -> str`; `property`.

### SweepResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `experiment_json: str`; required declaration.
- Field `evaluation_json: str`; required declaration.
- Field `points: tuple[SweepPointResult, ...]`; required declaration.
- `experiment_hash(self) -> str`; `property`.
- `success_count(self) -> int`; `property`.
- `failure_count(self) -> int`; `property`.
- `sweep_hash(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `to_json(self) -> str`.
- `result_hash(self) -> str`; `property`.

- `run_cartesian_sweep(spec: ExperimentSpec, base_device: Device, evaluator: Evaluator, *, evaluation_id: str, evaluation_parameters: dict[str, Any] | None=None, base_protocol: OperatingProtocol | None=None) -> SweepResult`

## ncmemsim.dtco.variation

`ncmemsim/dtco/variation.py`

No explicit export list; documented entry points need individual approval.

### VariationKind

Bases: `str`, `Enum`.

- Assignment `FABRICATION = 'fabrication'`.
- Assignment `PARAMETER_ESTIMATION = 'parameter_estimation'`.

### UniformVariation

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `lower: float`; required declaration.
- Field `upper: float`; required declaration.
- `to_dict(self) -> dict[str, Any]`.

### TruncatedNormalVariation

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `lower: float`; required declaration.
- Field `upper: float`; required declaration.
- Field `mean: float`; required declaration.
- Field `standard_deviation: float`; required declaration.
- `to_dict(self) -> dict[str, Any]`.

### VariationProvenance

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `source: str`; required declaration.
- Field `applicability: str`; required declaration.
- Field `notes: str | None`; default expression `None`.
- `to_dict(self) -> dict[str, Any]`.

### VariationDefinition

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `binding: ParameterBinding`; required declaration.
- Field `distribution: UniformVariation | TruncatedNormalVariation`; required declaration.
- Field `unit: str`; required declaration.
- Field `kind: VariationKind`; required declaration.
- Field `provenance: VariationProvenance`; required declaration.
- `validate_context(self, device: Device, protocol: OperatingProtocol | None=None) -> None`.
- `to_dict(self) -> dict[str, Any]`.
- `definition_hash(self) -> str`; `property`.


## ncmemsim.electro_optical_program_protocol

`ncmemsim/electro_optical_program_protocol.py`

Explicit exports: `ElectroOpticalProgramPulseReadProtocol`, `ElectroOpticalProgramPulseReadResult`, `run_electro_optical_program_pulse_read`

### ElectroOpticalProgramPulseReadProtocol

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `electrical_protocol: ProgramPulseReadProtocol`; required declaration.
- Field `light_source: LightSource`; required declaration.
- Field `photo_weights: PhotoTransitionWeights`; required declaration.
- Field `occupancy_integrator: str`; default expression `'explicit_euler'`.
- `to_dict(self) -> dict[str, Any]`.
- `protocol_hash(self) -> str`.

### ElectroOpticalProgramPulseReadResult

Bases: none.

Decorators: `dataclass`.

- Field `protocol: ElectroOpticalProgramPulseReadProtocol`; required declaration.
- Field `photo_config: PhotoTransitionConfig`; required declaration.
- Field `initial_state: DeviceState`; required declaration.
- Field `programmed_state: DeviceState`; required declaration.
- Field `read_state: DeviceState`; required declaration.
- Field `delta_vfb_V: float`; required declaration.
- Field `delta_vfb_by_fg_V: np.ndarray`; required declaration.
- Field `qfg_C_m2: float`; required declaration.
- Field `qfg_by_fg_C_m2: np.ndarray`; required declaration.
- Field `mean_occupation: float`; required declaration.
- Field `mean_occupation_by_fg: np.ndarray`; required declaration.
- Field `absorbed_photon_flux_m2_s: float`; required declaration.
- Field `absorbed_photon_flux_by_fg_m2_s: np.ndarray`; required declaration.
- Field `photo_transition_rate_s: float`; required declaration.
- Field `photo_transition_rate_by_fg_s: np.ndarray`; required declaration.
- `to_dict(self) -> dict[str, Any]`.

- `run_electro_optical_program_pulse_read(simulator: Simulator, protocol: ElectroOpticalProgramPulseReadProtocol, *, photo_config: PhotoTransitionConfig, initial_state: DeviceState | None=None) -> ElectroOpticalProgramPulseReadResult`

## ncmemsim.electrostatics

`ncmemsim/electrostatics.py`

No explicit export list; documented entry points need individual approval.

### SemiconductorConfig

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `silicon_eps_r: float`; default expression `11.7`.
- Field `intrinsic_density_m3: float`; default expression `1e+16`.
- Field `electron_affinity_eV: float`; default expression `4.05`.
- Field `bandgap_eV: float`; default expression `1.12`.
- Field `psi_max_V: float`; default expression `0.9`.
- Field `transition_voltage_V: float`; default expression `0.65`.
- Field `transition_width_V: float`; default expression `0.22`.
- Field `accumulation_factor: float`; default expression `40.0`.

### ElectrostaticsResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `cox_F_m2: float`; required declaration.
- Field `vfb0_V: float`; required declaration.
- Field `qfg_C_m2: float`; required declaration.
- Field `vfb_V: float`; required declaration.
- Field `veff_V: float`; required declaration.
- Field `capacitance_F_m2: float`; required declaration.
- Field `qfg_by_fg_C_m2: np.ndarray | None`; default expression `None`.
- Field `coupling: CouplingResult | None`; default expression `None`.
- Field `local_fields_by_fg_V_m: np.ndarray | None`; default expression `None`.
- Field `local_potentials_by_fg_V: np.ndarray | None`; default expression `None`.
- Field `field_profile: FieldProfile | None`; default expression `None`.
- `delta_vfb_V(self) -> float`; `property`.
- `delta_vfb_by_fg_V(self) -> np.ndarray`; `property`.

### ElectrostaticsEngine

Bases: none.

Constructor: `__init__(self, semiconductor: SemiconductorConfig | None=None, coupling_model: CouplingModel | None=None, field_solver: FieldSolver1D | None=None)`.

- `equivalent_capacitance(self, device) -> float`.
- `fermi_potential(self, device) -> float`.
- `flatband_zero(self, device, qfix_C_m2: float=0.0, qit_C_m2: float=0.0) -> float`.
- `dynamic_flatband(vfb0_V: float, qfg_C_m2: float, cox_F_m2: float) -> float`; `staticmethod`.
- `surface_potential_proxy(self, veff_V)`.
- `semiconductor_capacitance(self, veff_V, cox_F_m2: float, substrate_doping_m3: float)`.
- `mos_capacitance(self, veff_V, device)`.
- `evaluate(self, device, gate_voltage_V: float, qfg_C_m2, qfix_C_m2: float=0.0, qit_C_m2: float=0.0) -> ElectrostaticsResult`.
- `voltage_drops(self, device, applied_voltage_V: float) -> dict[str, float]`.
- `local_fields_V_m(self, device, applied_voltage_V: float) -> dict[str, float]`.
- `field_profile(self, device, applied_voltage_V: float, qfg_by_fg_C_m2=None) -> FieldProfile`.
- `local_fields_at_fgs_V_m(self, device, applied_voltage_V: float, qfg_by_fg_C_m2=None) -> np.ndarray`.


## ncmemsim.ensemble

`ncmemsim/ensemble/__init__.py`

Explicit exports: `ConstantDistribution`, `DistributionSpec`, `FiniteDiscreteDistribution`, `LogNormalDistribution`, `NormalDistribution`, `TruncatedNormalDistribution`, `UniformDistribution`, `PhysicalDomain`, `StochasticVariable`, `EnsembleSpec`, `distribution_from_dict`, `RNGSpec`, `SamplingError`, `sample_distribution`, `EnsembleSample`, `IndependentDependence`, `SamplingSpec`, `SampleGenerationError`, `SampleManifest`, `generate_sample_manifest`, `MatrixCorrelation`, `RealizationIdentity`, `SampleDomainValidationError`, `validate_sample_domain`, `AppliedRealization`, `RealizationAssignment`, `apply_sample_to_context`, `EnsembleExecutionResult`, `RealizationExecutionPoint`, `execute_sample_manifest`, `EnsembleMetricAnalysisResult`, `EnsembleMetricPointResult`, `analyze_ensemble_execution`, `EnsemblePopulationStatistics`, `EnsembleStatisticsSpec`, `MetricPopulationSummary`, `summarize_ensemble_metrics`, `EnsembleFeasibilitySummary`, `NominalMetricComparison`, `NominalMetricReference`, `summarize_ensemble_feasibility`, `EnsembleConstraint`, `EnsembleConstraintEvaluation`, `EnsembleDTCOStudy`, `EnsembleEligibilityResult`, `EnsembleObjective`, `EnsembleParetoAnalysisResult`, `EnsembleParetoPointResult`, `EnsembleScalarDefinition`, `EnsembleScalarEvaluation`, `EnsembleScalarKind`, `analyze_ensemble_pareto`, `evaluate_ensemble_constraint`, `evaluate_ensemble_eligibility`, `evaluate_ensemble_scalar`, `EnsembleReport`, `EnsembleReportStudy`, `build_ensemble_report`, `write_ensemble_report`


## ncmemsim.ensemble._serialization

`ncmemsim/ensemble/_serialization.py`

Explicit exports: `parameter_binding_from_dict`, `parameter_provenance_from_dict`, `strict_fields`

- `strict_fields(data: dict[str, Any], *, label: str, required: set[str], optional: set[str] | None=None) -> None`
- `parameter_binding_from_dict(data: dict[str, Any]) -> ParameterBinding`
- `parameter_provenance_from_dict(data: dict[str, Any]) -> ParameterProvenance`

## ncmemsim.ensemble.correlation

`ncmemsim/ensemble/correlation.py`

Explicit exports: `DEFAULT_CORRELATION_TOLERANCE`, `DEPENDENCE_SCHEMA_VERSION`, `DependenceSpec`, `GAUSSIAN_COPULA_KIND`, `GAUSSIAN_COPULA_REPRESENTATION`, `IndependentDependence`, `MatrixCorrelation`, `dependence_from_dict`

### IndependentDependence

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `kind: str`; default expression `'independent'`.
- Field `schema_version: str`; default expression `DEPENDENCE_SCHEMA_VERSION`.
- `to_dict(self) -> dict[str, Any]`.
- `from_dict(cls, data: dict[str, Any]) -> 'IndependentDependence'`; `classmethod`.
- `definition_hash(self) -> str`; `property`.

### MatrixCorrelation

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `variable_names: tuple[str, ...]`; required declaration.
- Field `matrix: tuple[tuple[float, ...], ...]`; required declaration.
- Field `provenance: ParameterProvenance`; required declaration.
- Field `applicability: str`; required declaration.
- Field `numerical_tolerance: float`; default expression `DEFAULT_CORRELATION_TOLERANCE`.
- Field `kind: str`; default expression `GAUSSIAN_COPULA_KIND`.
- Field `representation: str`; default expression `GAUSSIAN_COPULA_REPRESENTATION`.
- Field `schema_version: str`; default expression `DEPENDENCE_SCHEMA_VERSION`.
- `to_dict(self) -> dict[str, Any]`.
- `from_dict(cls, data: dict[str, Any]) -> 'MatrixCorrelation'`; `classmethod`.
- `definition_hash(self) -> str`; `property`.

- `dependence_from_dict(data: dict[str, Any]) -> DependenceSpec`

## ncmemsim.ensemble.distributions

`ncmemsim/ensemble/distributions.py`

Explicit exports: `ConstantDistribution`, `DistributionSpec`, `FiniteDiscreteDistribution`, `LogNormalDistribution`, `NormalDistribution`, `TruncatedNormalDistribution`, `UniformDistribution`, `distribution_from_dict`

### ConstantDistribution

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `value: float`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `definition_hash(self) -> str`; `property`.

### NormalDistribution

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `mean: float`; required declaration.
- Field `standard_deviation: float`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `definition_hash(self) -> str`; `property`.

### TruncatedNormalDistribution

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `mean: float`; required declaration.
- Field `standard_deviation: float`; required declaration.
- Field `lower: float`; required declaration.
- Field `upper: float`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `definition_hash(self) -> str`; `property`.

### UniformDistribution

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `lower: float`; required declaration.
- Field `upper: float`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `definition_hash(self) -> str`; `property`.

### LogNormalDistribution

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `median: float`; required declaration.
- Field `geometric_standard_deviation: float`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `definition_hash(self) -> str`; `property`.

### FiniteDiscreteDistribution

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `values: tuple[float, ...]`; required declaration.
- Field `probabilities: tuple[float, ...]`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `definition_hash(self) -> str`; `property`.

- `distribution_from_dict(data: dict[str, Any]) -> 'DistributionSpec'`

## ncmemsim.ensemble.dtco

`ncmemsim/ensemble/dtco.py`

Explicit exports: `EnsembleConstraint`, `EnsembleConstraintEvaluation`, `EnsembleDTCOStudy`, `EnsembleEligibilityResult`, `EnsembleObjective`, `EnsembleParetoAnalysisResult`, `EnsembleParetoPointResult`, `EnsembleScalarDefinition`, `EnsembleScalarEvaluation`, `EnsembleScalarKind`, `analyze_ensemble_pareto`, `evaluate_ensemble_constraint`, `evaluate_ensemble_eligibility`, `evaluate_ensemble_scalar`

### EnsembleScalarKind

Bases: `str`, `Enum`.

- Assignment `MEAN = 'mean'`.
- Assignment `STANDARD_DEVIATION = 'standard_deviation'`.
- Assignment `MINIMUM = 'minimum'`.
- Assignment `MAXIMUM = 'maximum'`.
- Assignment `MEDIAN = 'median'`.
- Assignment `QUANTILE = 'quantile'`.
- Assignment `COVERAGE_FRACTION = 'coverage_fraction'`.
- Assignment `SIMULATED_PASS_FRACTION = 'simulated_pass_fraction'`.
- Assignment `ENSEMBLE_FEASIBILITY_FRACTION = 'ensemble_feasibility_fraction'`.
- Assignment `FAILURE_FRACTION = 'failure_fraction'`.

### EnsembleDTCOStudy

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `design_point: SweepPoint`; required declaration.
- Field `source: EnsembleFeasibilitySummary`; required declaration.
- `experiment_hash(self) -> str`; `property`.
- `point_hash(self) -> str`; `property`.
- `index(self) -> int`; `property`.
- `assignments(self) -> dict[str, ScalarValue]`; `property`.
- `source_result_hash(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `study_hash(self) -> str`; `property`.

### EnsembleScalarDefinition

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `kind: EnsembleScalarKind`; required declaration.
- Field `unit: str`; required declaration.
- Field `metric_name: str | None`; default expression `None`.
- Field `quantile: float | None`; default expression `None`.
- `to_dict(self) -> dict[str, Any]`.
- `definition_hash(self) -> str`; `property`.

### EnsembleScalarEvaluation

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `study: EnsembleDTCOStudy`; required declaration.
- Field `definition: EnsembleScalarDefinition`; required declaration.
- Field `status: str`; required declaration.
- Field `value: float | None`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `evaluation_hash(self) -> str`; `property`.

- `evaluate_ensemble_scalar(study: EnsembleDTCOStudy, definition: EnsembleScalarDefinition) -> EnsembleScalarEvaluation`
### EnsembleConstraint

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `scalar: EnsembleScalarDefinition`; required declaration.
- Field `operator: ConstraintOperator`; required declaration.
- Field `threshold: int | float`; required declaration.
- Field `unit: str`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `definition_hash(self) -> str`; `property`.

### EnsembleConstraintEvaluation

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `constraint: EnsembleConstraint`; required declaration.
- Field `scalar_evaluation: EnsembleScalarEvaluation`; required declaration.
- Field `status: str`; required declaration.
- `study(self) -> EnsembleDTCOStudy`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `evaluation_hash(self) -> str`; `property`.

- `evaluate_ensemble_constraint(study: EnsembleDTCOStudy, constraint: EnsembleConstraint) -> EnsembleConstraintEvaluation`
### EnsembleEligibilityResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `study: EnsembleDTCOStudy`; required declaration.
- Field `evaluations: tuple[EnsembleConstraintEvaluation, ...]`; required declaration.
- Field `status: str`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `result_hash(self) -> str`; `property`.

- `evaluate_ensemble_eligibility(study: EnsembleDTCOStudy, constraints) -> EnsembleEligibilityResult`
### EnsembleObjective

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `scalar: EnsembleScalarDefinition`; required declaration.
- Field `direction: ObjectiveDirection`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `definition_hash(self) -> str`; `property`.

### EnsembleParetoPointResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `source: EnsembleEligibilityResult`; required declaration.
- Field `rank: int | None`; required declaration.
- Field `objective_values: tuple[tuple[str, float], ...]`; default expression `()`.
- Field `exclusion_reason: str | None`; default expression `None`.
- `study(self) -> EnsembleDTCOStudy`; `property`.
- `objectives(self) -> dict[str, float]`; `property`.
- `to_dict(self) -> dict[str, Any]`.

### EnsembleParetoAnalysisResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `objectives: tuple[EnsembleObjective, ...]`; required declaration.
- Field `source_results: tuple[EnsembleEligibilityResult, ...]`; required declaration.
- Field `points: tuple[EnsembleParetoPointResult, ...]`; required declaration.
- Field `fronts: tuple[tuple[int, ...], ...]`; required declaration.
- `pareto_indices(self) -> tuple[int, ...]`; `property`.
- `ranked_count(self) -> int`; `property`.
- `excluded_count(self) -> int`; `property`.
- `definition_hash(self) -> str`; `property`.
- `analysis_hash(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `result_hash(self) -> str`; `property`.

- `analyze_ensemble_pareto(source_results, objectives, *, name: str='pareto') -> EnsembleParetoAnalysisResult`

## ncmemsim.ensemble.execution

`ncmemsim/ensemble/execution.py`

Explicit exports: `EXECUTION_SCHEMA_VERSION`, `EnsembleEvaluator`, `EnsembleExecutionResult`, `RealizationExecutionPoint`, `execute_sample_manifest`

### RealizationExecutionPoint

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `identity: RealizationIdentity`; required declaration.
- Field `status: str`; required declaration.
- Field `assignments: tuple[RealizationAssignment, ...]`; default expression `()`.
- Field `realized_device_hash: str | None`; default expression `None`.
- Field `realized_operating_hash: str | None`; default expression `None`.
- Field `realized_context_json: str | None`; default expression `None`.
- Field `output_json: str | None`; default expression `None`.
- Field `failure_stage: str | None`; default expression `None`.
- Field `failure_category: str | None`; default expression `None`.
- Field `error_type: str | None`; default expression `None`.
- Field `error_message: str | None`; default expression `None`.
- `output(self) -> dict[str, Any] | None`; `property`.
- `realized_context(self) -> dict[str, Any] | None`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `result_hash(self) -> str`; `property`.

### EnsembleExecutionResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `manifest: SampleManifest`; required declaration.
- Field `execution_json: str`; required declaration.
- Field `points: tuple[RealizationExecutionPoint, ...]`; required declaration.
- `success_count(self) -> int`; `property`.
- `failure_count(self) -> int`; `property`.
- `execution_hash(self) -> str`; `property`.
- `nominal_hash(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `to_json(self) -> str`.
- `result_hash(self) -> str`; `property`.

- `execute_sample_manifest(manifest: SampleManifest, base_device: Device, evaluator: EnsembleEvaluator, *, evaluation_id: str, evaluation_parameters: dict[str, Any] | None=None, base_operating_protocol: OperatingProtocol | None=None) -> EnsembleExecutionResult`

## ncmemsim.ensemble.feasibility

`ncmemsim/ensemble/feasibility.py`

Explicit exports: `EnsembleFeasibilitySummary`, `NominalMetricComparison`, `NominalMetricReference`, `summarize_ensemble_feasibility`

### NominalMetricReference

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `metric_name: str`; required declaration.
- Field `unit: str`; required declaration.
- Field `nominal_value: float`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `reference_hash(self) -> str`; `property`.

### NominalMetricComparison

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `reference: NominalMetricReference`; required declaration.
- Field `denominator: int`; required declaration.
- Field `population_mean: float | None`; required declaration.
- Field `population_median: float | None`; required declaration.
- Field `mean_delta: float | None`; required declaration.
- Field `median_delta: float | None`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `comparison_hash(self) -> str`; `property`.

### EnsembleFeasibilitySummary

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `source: EnsemblePopulationStatistics`; required declaration.
- Field `nominal_references: tuple[NominalMetricReference, ...]`; required declaration.
- Field `comparisons: tuple[NominalMetricComparison, ...]`; required declaration.
- Field `runtime_json: str`; default expression `field(init=False, repr=False)`.
- `attempted_count(self) -> int`; `property`.
- `assessed_count(self) -> int`; `property`.
- `feasible_count(self) -> int`; `property`.
- `infeasible_count(self) -> int`; `property`.
- `failed_count(self) -> int`; `property`.
- `simulated_pass_fraction(self) -> float`; `property`.
- `ensemble_feasibility_fraction(self) -> float | None`; `property`.
- `failure_fraction(self) -> float`; `property`.
- `runtime(self) -> dict[str, str]`; `property`.
- `analysis_hash(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `result_hash(self) -> str`; `property`.

- `summarize_ensemble_feasibility(source: EnsemblePopulationStatistics, nominal_references: tuple[NominalMetricReference, ...]=()) -> EnsembleFeasibilitySummary`

## ncmemsim.ensemble.metrics

`ncmemsim/ensemble/metrics.py`

Explicit exports: `EnsembleMetricAnalysisResult`, `EnsembleMetricPointResult`, `analyze_ensemble_execution`

### EnsembleMetricPointResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `source: RealizationExecutionPoint`; required declaration.
- Field `status: str`; required declaration.
- Field `metric_values: tuple[tuple[str, float], ...]`; default expression `()`.
- Field `constraints: tuple[ConstraintEvaluation, ...]`; default expression `()`.
- Field `failure_stage: str | None`; default expression `None`.
- Field `failure_category: str | None`; default expression `None`.
- Field `error_type: str | None`; default expression `None`.
- Field `error_message: str | None`; default expression `None`.
- `metrics(self) -> dict[str, float]`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `result_hash(self) -> str`; `property`.

### EnsembleMetricAnalysisResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `spec: MetricAnalysisSpec`; required declaration.
- Field `source: EnsembleExecutionResult`; required declaration.
- Field `points: tuple[EnsembleMetricPointResult, ...]`; required declaration.
- `analysis_hash(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `result_hash(self) -> str`; `property`.

- `analyze_ensemble_execution(execution: EnsembleExecutionResult, spec: MetricAnalysisSpec) -> EnsembleMetricAnalysisResult`

## ncmemsim.ensemble.model_analysis

`ncmemsim/ensemble/model_analysis.py`

Explicit exports: `ModelPopulationAnalysis`, `analyze_model_execution`

### ModelPopulationAnalysis

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `source: ModelExecutionResult`; required declaration.
- Field `metric_spec: MetricAnalysisSpec`; required declaration.
- Field `statistics_spec: EnsembleStatisticsSpec`; default expression `field(default_factory=EnsembleStatisticsSpec)`.
- Field `nominal_references: tuple[NominalMetricReference, ...]`; default expression `()`.
- Field `runtime: tuple[tuple[str, str], ...]`; default expression `field(default_factory=lambda: tuple(sorted(_runtime().items())))`.
- `counts(self) -> dict[str, int]`; `property`.
- `fractions(self) -> dict[str, dict[str, int | float | None]]`; `property`.
- `analysis_hash(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `from_dict(cls, data: dict[str, Any]) -> ModelPopulationAnalysis`; `classmethod`.
- `to_json(self) -> str`.
- `from_json(cls, text: str) -> ModelPopulationAnalysis`; `classmethod`.

- `analyze_model_execution(source: ModelExecutionResult, metric_spec: MetricAnalysisSpec, *, statistics_spec: EnsembleStatisticsSpec | None=None, nominal_references: tuple[NominalMetricReference, ...]=()) -> ModelPopulationAnalysis`

## ncmemsim.ensemble.model_contracts

`ncmemsim/ensemble/model_contracts.py`

Explicit exports: `trap_density_binding`, `TransportModelContext`, `TrapDensityVariable`, `ModelVariabilitySpec`

- `trap_density_binding(link_id: str, species_name: str) -> ParameterBinding`
### TransportModelContext

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `advanced_transport: AdvancedTransportSpec`; required declaration.
- `resolve_density(self, binding: ParameterBinding) -> float`.
- `to_dict(self) -> dict[str, Any]`.
- `from_dict(cls, data: dict[str, Any]) -> TransportModelContext`; `classmethod`.
- `context_hash(self) -> str`; `property`.

### TrapDensityVariable

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `binding: ParameterBinding`; required declaration.
- Field `distribution: Any`; required declaration.
- Field `physical_domain: PhysicalDomain`; required declaration.
- Field `provenance: ParameterProvenance`; required declaration.
- Field `applicability: str`; required declaration.
- Field `nominal_value: float | None`; default expression `None`.
- Field `unit: str`; default expression `'m^-3'`.
- `to_dict(self) -> dict[str, Any]`.
- `from_dict(cls, data: dict[str, Any]) -> TrapDensityVariable`; `classmethod`.
- `definition_hash(self) -> str`; `property`.

### ModelVariabilitySpec

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `base_device_hash: str`; required declaration.
- Field `model_context: TransportModelContext`; required declaration.
- Field `variables: tuple[TrapDensityVariable | StochasticVariable, ...]`; required declaration.
- Field `base_operating_hash: str | None`; default expression `None`.
- Field `base_operating_kind: str | None`; default expression `None`.
- `from_device(cls, *, name: str, device: Device, model_context: TransportModelContext, variables: tuple[TrapDensityVariable | StochasticVariable, ...], operating_protocol: Any | None=None) -> ModelVariabilitySpec`; `classmethod`.
- `to_dict(self) -> dict[str, Any]`.
- `from_dict(cls, data: dict[str, Any]) -> ModelVariabilitySpec`; `classmethod`.
- `definition_hash(self) -> str`; `property`.


## ncmemsim.ensemble.model_dtco

`ncmemsim/ensemble/model_dtco.py`

Explicit exports: `ModelDTCOStudy`, `ModelEligibilityResult`, `ModelParetoAnalysis`, `evaluate_model_scalar`, `evaluate_model_eligibility`, `analyze_model_pareto`

### ModelDTCOStudy

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `design_point: SweepPoint`; required declaration.
- Field `source: ModelPopulationAnalysis`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `from_dict(cls, data: dict[str, Any]) -> ModelDTCOStudy`; `classmethod`.
- `study_hash(self) -> str`; `property`.

- `evaluate_model_scalar(study: ModelDTCOStudy, definition: EnsembleScalarDefinition) -> dict[str, Any]`
### ModelEligibilityResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `study: ModelDTCOStudy`; required declaration.
- Field `constraints: tuple[EnsembleConstraint, ...]`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `from_dict(cls, data: dict[str, Any], *, study: ModelDTCOStudy) -> ModelEligibilityResult`; `classmethod`.
- `status(self) -> str`; `property`.

- `evaluate_model_eligibility(study: ModelDTCOStudy, constraints=()) -> ModelEligibilityResult`
### ModelParetoAnalysis

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `sources: tuple[ModelEligibilityResult, ...]`; required declaration.
- Field `objectives: tuple[EnsembleObjective, ...]`; required declaration.
- Field `name: str`; default expression `'model-pareto'`.
- `to_dict(self) -> dict[str, Any]`.
- `from_dict(cls, data: dict[str, Any]) -> ModelParetoAnalysis`; `classmethod`.
- `to_json(self) -> str`.
- `from_json(cls, text: str) -> ModelParetoAnalysis`; `classmethod`.

- `analyze_model_pareto(sources, objectives, *, name='model-pareto') -> ModelParetoAnalysis`

## ncmemsim.ensemble.model_execution

`ncmemsim/ensemble/model_execution.py`

Explicit exports: `AppliedModelRealization`, `apply_model_sample_to_context`, `ModelExecutionPoint`, `ModelExecutionResult`, `execute_model_sample_manifest`

### AppliedModelRealization

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `sample: EnsembleSample`; required declaration.
- Field `device: Device`; required declaration.
- Field `operating_protocol: Any`; required declaration.
- Field `model_context: TransportModelContext`; required declaration.
- Field `assignments: tuple[RealizationAssignment, ...]`; required declaration.
- `context_payload(self) -> dict[str, Any]`.

- `apply_model_sample_to_context(spec: ModelSamplingSpec, sample: EnsembleSample, base_device: Device, base_operating_protocol: Any=None) -> AppliedModelRealization`
### ModelExecutionPoint

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `record_json: str`; required declaration.
- `status(self) -> str`; `property`.
- `failure_stage(self) -> str | None`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `from_dict(cls, data: dict[str, Any]) -> ModelExecutionPoint`; `classmethod`.

### ModelExecutionResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `manifest: ModelSampleManifest`; required declaration.
- Field `execution_json: str`; required declaration.
- Field `points: tuple[ModelExecutionPoint, ...]`; required declaration.
- `success_count(self) -> int`; `property`.
- `failure_count(self) -> int`; `property`.
- `result_hash(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `from_dict(cls, data: dict[str, Any]) -> ModelExecutionResult`; `classmethod`.
- `to_json(self) -> str`.
- `from_json(cls, text: str) -> ModelExecutionResult`; `classmethod`.

- `execute_model_sample_manifest(manifest: ModelSampleManifest, base_device: Device, evaluator: Callable[[AppliedModelRealization, dict[str, Any]], dict[str, Any]], *, evaluation_id: str, workflow_context: dict[str, Any], base_operating_protocol: Any=None) -> ModelExecutionResult`

## ncmemsim.ensemble.model_reporting

`ncmemsim/ensemble/model_reporting.py`

Explicit exports: `ModelReportStudy`, `ModelReport`, `build_model_report`, `write_model_report`, `load_model_report_bundle`

### ModelReportStudy

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `population: ModelPopulationAnalysis`; required declaration.
- Field `dtco: ModelEligibilityResult | None`; default expression `None`.
- `to_dict(self) -> dict[str, Any]`.
- `from_dict(cls, data: dict[str, Any]) -> ModelReportStudy`; `classmethod`.

### ModelReport

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `studies: tuple[ModelReportStudy, ...]`; required declaration.
- Field `pareto: ModelParetoAnalysis | None`; default expression `None`.
- Field `limitations: tuple[str, ...]`; default expression `()`.
- Field `evidence_json: str`; default expression `'{}'`.
- `to_dict(self) -> dict[str, Any]`.
- `report_hash(self) -> str`; `property`.
- `from_dict(cls, data: dict[str, Any]) -> ModelReport`; `classmethod`.
- `to_json(self) -> str`.
- `from_json(cls, text: str) -> ModelReport`; `classmethod`.

- `build_model_report(name: str, studies, *, pareto: ModelParetoAnalysis | None=None, limitations=(), evidence=None) -> ModelReport`
- `write_model_report(report: ModelReport, destination: str | Path) -> Path`
- `load_model_report_bundle(destination: str | Path) -> ModelReport`

## ncmemsim.ensemble.model_sampling

`ncmemsim/ensemble/model_sampling.py`

Explicit exports: `ModelSamplingSpec`, `ModelSampleManifest`, `generate_model_sample_manifest`

### ModelSamplingSpec

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `study: ModelVariabilitySpec`; required declaration.
- Field `rng: RNGSpec`; required declaration.
- Field `sample_count: int`; required declaration.
- Field `dependence: IndependentDependence | MatrixCorrelation`; default expression `field(default_factory=IndependentDependence)`.
- Field `max_draws_per_value: int`; default expression `10000`.
- `variable_names(self) -> tuple[str, ...]`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `from_dict(cls, data: dict[str, Any]) -> ModelSamplingSpec`; `classmethod`.
- `definition_hash(self) -> str`; `property`.

### ModelSampleManifest

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `sampling_spec: ModelSamplingSpec`; required declaration.
- Field `samples: tuple[EnsembleSample, ...]`; required declaration.
- Field `runtime: tuple[tuple[str, str], ...]`; required declaration.
- `manifest_hash(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `from_dict(cls, data: dict[str, Any]) -> ModelSampleManifest`; `classmethod`.
- `to_json(self) -> str`.
- `from_json(cls, text: str) -> ModelSampleManifest`; `classmethod`.

- `generate_model_sample_manifest(spec: ModelSamplingSpec) -> ModelSampleManifest`

## ncmemsim.ensemble.realization

`ncmemsim/ensemble/realization.py`

Explicit exports: `REALIZATION_ID_SCHEMA_VERSION`, `RealizationIdentity`, `SampleDomainValidationError`, `validate_sample_domain`, `AppliedRealization`, `RealizationAssignment`, `apply_sample_to_context`

### SampleDomainValidationError

Bases: `ValueError`.

Constructor: `__init__(self, *, sampling_spec_hash: str, sample_id: str, sample_index: int, variable_name: str, value: float, physical_domain: PhysicalDomain) -> None`.


- `validate_sample_domain(sample: EnsembleSample, sampling_spec: SamplingSpec) -> None`
### RealizationIdentity

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `sampling_spec_hash: str`; required declaration.
- Field `ensemble_spec_hash: str`; required declaration.
- Field `sample_id: str`; required declaration.
- Field `sample_hash: str`; required declaration.
- Field `sample_index: int`; required declaration.
- Field `base_device_hash: str`; required declaration.
- Field `base_operating_hash: str | None`; required declaration.
- Field `schema_version: str`; default expression `REALIZATION_ID_SCHEMA_VERSION`.
- `from_sample(cls, sampling_spec: SamplingSpec, sample: EnsembleSample) -> 'RealizationIdentity'`; `classmethod`.
- `realization_id(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `from_dict(cls, data: dict[str, Any]) -> 'RealizationIdentity'`; `classmethod`.

### RealizationAssignment

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `variable_name: str`; required declaration.
- Field `binding: ParameterBinding`; required declaration.
- Field `unit: str`; required declaration.
- Field `value: float`; required declaration.
- `to_dict(self) -> dict[str, Any]`.

### AppliedRealization

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `identity: RealizationIdentity`; required declaration.
- Field `device: Device`; required declaration.
- Field `operating_protocol: OperatingProtocol | None`; required declaration.
- Field `assignments: tuple[RealizationAssignment, ...]`; required declaration.
- Field `realized_device_hash: str`; required declaration.
- Field `realized_operating_hash: str | None`; required declaration.
- `require_integrity(self) -> None`.

- `apply_sample_to_context(sampling_spec: SamplingSpec, sample: EnsembleSample, base_device: Device, base_operating_protocol: OperatingProtocol | None=None) -> AppliedRealization`

## ncmemsim.ensemble.reporting

`ncmemsim/ensemble/reporting.py`

Explicit exports: `EnsembleReport`, `EnsembleReportStudy`, `build_ensemble_report`, `write_ensemble_report`

### EnsembleReportStudy

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `execution: EnsembleExecutionResult`; required declaration.
- Field `metric_analysis: EnsembleMetricAnalysisResult`; required declaration.
- Field `population_statistics: EnsemblePopulationStatistics`; required declaration.
- Field `feasibility: EnsembleFeasibilitySummary`; required declaration.
- Field `study: EnsembleDTCOStudy`; required declaration.
- Field `eligibility: EnsembleEligibilityResult`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `result_hash(self) -> str`; `property`.

### EnsembleReport

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `payload_json: str`; required declaration.
- `report_hash(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `to_json(self) -> str`.
- `samples_csv(self) -> str`.
- `statistics_csv(self) -> str`.
- `feasibility_csv(self) -> str`.
- `eligibility_csv(self) -> str`.
- `pareto_csv(self) -> str`.
- `to_markdown(self) -> str`.
- `from_json(cls, value: str) -> 'EnsembleReport'`; `classmethod`.

- `build_ensemble_report(studies: Iterable[EnsembleReportStudy], *, name: str='Phase K ensemble report', pareto: EnsembleParetoAnalysisResult | None=None, metadata: dict[str, Any] | None=None) -> EnsembleReport`
- `write_ensemble_report(report: EnsembleReport, output_dir: str | Path) -> tuple[Path, ...]`

## ncmemsim.ensemble.rng

`ncmemsim/ensemble/rng.py`

Explicit exports: `BIT_GENERATOR`, `RNG_ALGORITHM`, `RNG_FAMILY`, `RNG_SCHEMA_VERSION`, `RNGSpec`

### RNGSpec

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `seed: int`; required declaration.
- Field `family: str`; default expression `RNG_FAMILY`.
- Field `bit_generator: str`; default expression `BIT_GENERATOR`.
- Field `algorithm: str`; default expression `RNG_ALGORITHM`.
- Field `schema_version: str`; default expression `RNG_SCHEMA_VERSION`.
- `to_dict(self) -> dict[str, Any]`.
- `from_dict(cls, data: dict[str, Any]) -> 'RNGSpec'`; `classmethod`.
- `definition_hash(self) -> str`; `property`.
- `create_generator(self) -> np.random.Generator`.


## ncmemsim.ensemble.sampling

`ncmemsim/ensemble/sampling.py`

Explicit exports: `EnsembleSample`, `SAMPLING_ORDER`, `SAMPLING_PRECISION`, `SAMPLING_SCHEMA_VERSION`, `SAMPLE_ID_SCHEMA_VERSION`, `SAMPLE_SCHEMA_VERSION`, `SCALAR_SAMPLING_ALGORITHM`, `SamplingError`, `SamplingSpec`, `sample_distribution`, `MANIFEST_SCHEMA_VERSION`, `SAMPLE_TABLE_SCHEMA_VERSION`, `SampleGenerationError`, `SampleManifest`, `generate_sample_manifest`

### SamplingError

Bases: `ValueError`.

Constructor: `__init__(self, family: str, reason: str, *, attempts: int | None=None) -> None`.


- `sample_distribution(distribution: DistributionSpec, rng: np.random.Generator, *, max_draws_per_value: int=10000) -> float`
### SamplingSpec

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `ensemble_spec: EnsembleSpec`; required declaration.
- Field `rng: RNGSpec`; required declaration.
- Field `sample_count: int`; required declaration.
- Field `dependence: DependenceSpec`; default expression `field(default_factory=IndependentDependence)`.
- Field `max_draws_per_value: int`; default expression `10000`.
- Field `scalar_sampling_algorithm: str`; default expression `SCALAR_SAMPLING_ALGORITHM`.
- Field `order: str`; default expression `SAMPLING_ORDER`.
- Field `precision: str`; default expression `SAMPLING_PRECISION`.
- Field `schema_version: str`; default expression `SAMPLING_SCHEMA_VERSION`.
- `dependence_sampling_algorithm(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `from_dict(cls, data: dict[str, Any]) -> 'SamplingSpec'`; `classmethod`.
- `definition_hash(self) -> str`; `property`.

### EnsembleSample

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `sampling_spec_hash: str`; required declaration.
- Field `sample_index: int`; required declaration.
- Field `variable_names: tuple[str, ...]`; required declaration.
- Field `values: tuple[float, ...]`; required declaration.
- Field `schema_version: str`; default expression `SAMPLE_SCHEMA_VERSION`.
- `from_values(cls, sampling_spec: SamplingSpec, sample_index: int, values: tuple[float, ...] | list[float]) -> 'EnsembleSample'`; `classmethod`.
- `sample_id(self) -> str`; `property`.
- `sample_hash(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `from_dict(cls, data: dict[str, Any]) -> 'EnsembleSample'`; `classmethod`.
- `require_matches_spec(self, sampling_spec: SamplingSpec) -> None`.

### SampleGenerationError

Bases: `ValueError`.

Constructor: `__init__(self, sampling_spec_hash: str, sample_index: int, variable_name: str, cause: SamplingError) -> None`.


### SampleManifest

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `sampling_spec: SamplingSpec`; required declaration.
- Field `samples: tuple[EnsembleSample, ...]`; required declaration.
- Field `runtime: tuple[tuple[str, str], ...]`; required declaration.
- Field `schema_version: str`; default expression `MANIFEST_SCHEMA_VERSION`.
- `sample_table_hash(self) -> str`; `property`.
- `manifest_hash(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `from_dict(cls, data: dict[str, Any]) -> 'SampleManifest'`; `classmethod`.
- `to_json(self) -> str`.
- `from_json(cls, text: str) -> 'SampleManifest'`; `classmethod`.

- `generate_sample_manifest(sampling_spec: SamplingSpec) -> SampleManifest`

## ncmemsim.ensemble.spec

`ncmemsim/ensemble/spec.py`

Explicit exports: `PhysicalDomain`, `StochasticVariable`

### PhysicalDomain

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `lower: float | None`; default expression `None`.
- Field `upper: float | None`; default expression `None`.
- Field `lower_inclusive: bool`; default expression `True`.
- Field `upper_inclusive: bool`; default expression `True`.
- `from_dict(cls, data: dict[str, Any]) -> 'PhysicalDomain'`; `classmethod`.
- `contains(self, value: float) -> bool`.
- `to_dict(self) -> dict[str, Any]`.
- `definition_hash(self) -> str`; `property`.

### StochasticVariable

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `binding: ParameterBinding`; required declaration.
- Field `distribution: DistributionSpec`; required declaration.
- Field `unit: str`; required declaration.
- Field `physical_domain: PhysicalDomain`; required declaration.
- Field `provenance: ParameterProvenance`; required declaration.
- Field `applicability: str`; required declaration.
- Field `nominal_value: float | None`; default expression `None`.
- Field `nominal_value_source: str`; default expression `'binding_context'`.
- Field `schema_version: str`; default expression `'ensemble-variable-v1'`.
- `from_dict(cls, data: dict[str, Any]) -> 'StochasticVariable'`; `classmethod`.
- `to_dict(self) -> dict[str, Any]`.
- `definition_hash(self) -> str`; `property`.


## ncmemsim.ensemble.specification

`ncmemsim/ensemble/specification.py`

Explicit exports: `EnsembleSpec`

### EnsembleSpec

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `base_device_hash: str`; required declaration.
- Field `variables: tuple[StochasticVariable, ...]`; required declaration.
- Field `base_device_name: str | None`; default expression `None`.
- Field `description: str | None`; default expression `None`.
- Field `base_operating_hash: str | None`; default expression `None`.
- Field `base_operating_kind: str | None`; default expression `None`.
- Field `schema_version: str`; default expression `'ensemble-spec-v1'`.
- `from_device(cls, *, name: str, device: Device, variables: Iterable[StochasticVariable], description: str | None=None, operating_protocol: Any | None=None) -> 'EnsembleSpec'`; `classmethod`.
- `from_dict(cls, data: dict[str, Any]) -> 'EnsembleSpec'`; `classmethod`.
- `to_dict(self) -> dict[str, Any]`.
- `definition_hash(self) -> str`; `property`.
- `variable_names(self) -> tuple[str, ...]`; `property`.
- `matches_device(self, device: Device) -> bool`.
- `require_matching_device(self, device: Device) -> None`.
- `matches_operating(self, operating_protocol: Any) -> bool`.
- `require_matching_operating(self, operating_protocol: Any) -> None`.


## ncmemsim.ensemble.statistics

`ncmemsim/ensemble/statistics.py`

Explicit exports: `EnsemblePopulationStatistics`, `EnsembleStatisticsSpec`, `MetricPopulationSummary`

### EnsembleStatisticsSpec

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `quantiles: tuple[float, ...]`; default expression `(0.05, 0.5, 0.95)`.
- `to_dict(self) -> dict[str, Any]`.
- `definition_hash(self) -> str`; `property`.

### MetricPopulationSummary

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `metric_name: str`; required declaration.
- Field `unit: str`; required declaration.
- Field `denominator: int`; required declaration.
- Field `sample_indices: tuple[int, ...]`; required declaration.
- Field `realization_ids: tuple[str, ...]`; required declaration.
- Field `minimum: float | None`; required declaration.
- Field `maximum: float | None`; required declaration.
- Field `mean: float | None`; required declaration.
- Field `variance: float | None`; required declaration.
- Field `standard_deviation: float | None`; required declaration.
- Field `median: float | None`; required declaration.
- Field `quantiles: tuple[tuple[float, float | None], ...]`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `summary_hash(self) -> str`; `property`.

### EnsemblePopulationStatistics

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `spec: EnsembleStatisticsSpec`; required declaration.
- Field `source: EnsembleMetricAnalysisResult`; required declaration.
- Field `metric_statistics: tuple[MetricPopulationSummary, ...]`; required declaration.
- Field `runtime_json: str`; default expression `field(init=False, repr=False)`.
- `runtime(self) -> dict[str, str]`; `property`.
- `attempted_count(self) -> int`; `property`.
- `assessed_count(self) -> int`; `property`.
- `feasible_count(self) -> int`; `property`.
- `infeasible_count(self) -> int`; `property`.
- `failed_count(self) -> int`; `property`.
- `coverage_fraction(self) -> float`; `property`.
- `analysis_hash(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `result_hash(self) -> str`; `property`.

- `summarize_ensemble_metrics(source: EnsembleMetricAnalysisResult, spec: EnsembleStatisticsSpec) -> EnsemblePopulationStatistics`

## ncmemsim.experimental

`ncmemsim/experimental.py`

Explicit exports: `ConditionValue`, `DeviceObservableDataset`, `ExperimentalCondition`, `ExperimentalDatasetMetadata`, `OpticalAbsorptionDataset`

### ExperimentalDatasetMetadata

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `dataset_id: str`; required declaration.
- Field `source: str`; required declaration.
- Field `doi: str | None`; default expression `None`.
- Field `sample_id: str | None`; default expression `None`.
- Field `temperature_K: float | None`; default expression `None`.
- Field `temperature_description: str | None`; default expression `None`.
- Field `notes: str | None`; default expression `None`.
- `to_dict(self) -> dict[str, Any]`.

### OpticalAbsorptionDataset

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `wavelength_nm: np.ndarray`; required declaration.
- Field `absorption_coefficient_m_inv: np.ndarray`; required declaration.
- Field `sn_fraction: float`; required declaration.
- Field `metadata: ExperimentalDatasetMetadata`; required declaration.
- Field `absorption_uncertainty_m_inv: np.ndarray | None`; default expression `None`.
- `n_points(self) -> int`; `property`.
- `has_uncertainty(self) -> bool`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `dataset_hash(self) -> str`.

### ExperimentalCondition

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `value: ConditionValue`; required declaration.
- Field `unit: str | None`; default expression `None`.
- `to_dict(self) -> dict[str, Any]`.

### DeviceObservableDataset

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `independent_variable_name: str`; required declaration.
- Field `independent_variable_unit: str | None`; required declaration.
- Field `independent_values: np.ndarray`; required declaration.
- Field `observable_name: str`; required declaration.
- Field `observable_unit: str | None`; required declaration.
- Field `observed_values: np.ndarray`; required declaration.
- Field `metadata: ExperimentalDatasetMetadata`; required declaration.
- Field `observed_uncertainty: np.ndarray | None`; default expression `None`.
- Field `conditions: tuple[ExperimentalCondition, ...]`; default expression `()`.
- `n_points(self) -> int`; `property`.
- `has_uncertainty(self) -> bool`; `property`.
- `condition_dict(self) -> dict[str, ConditionValue]`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `dataset_hash(self) -> str`.


## ncmemsim.fieldsolver

`ncmemsim/fieldsolver.py`

No explicit export list; documented entry points need individual approval.

### FieldProfile

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `z_nm: np.ndarray`; required declaration.
- Field `potential_V: np.ndarray`; required declaration.
- Field `electric_field_V_m: np.ndarray`; required declaration.
- Field `segment_layer_names: tuple[str, ...]`; required declaration.
- Field `local_fields_by_fg_V_m: np.ndarray`; required declaration.
- Field `local_potentials_by_fg_V: np.ndarray`; required declaration.
- Field `gate_side_displacement_C_m2: float`; required declaration.
- `total_voltage_V(self) -> float`; `property`.
- `field_at_nm(self, z_nm: float) -> float`.
- `potential_at_nm(self, z_nm: float) -> float`.

### FieldSolver1D

Bases: none.

- `solve(self, device, applied_voltage_V: float, qfg_by_fg_C_m2=None) -> FieldProfile`.


## ncmemsim.finite_confinement_context

`ncmemsim/finite_confinement_context.py`

Explicit exports: `FiniteConfinementOpticalBinding`, `FiniteConfinementOpticalContext`

### FiniteConfinementOpticalBinding

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `layer_name: str`; required declaration.
- Field `gap_kind: GapKind`; required declaration.
- Field `hole_branch: str`; required declaration.
- Field `electron: FiniteConfinementRequest`; required declaration.
- Field `hole: FiniteConfinementRequest`; required declaration.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

### FiniteConfinementOpticalContext

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `structural_context: StructuralOpticalContext`; required declaration.
- Field `bindings: tuple[FiniteConfinementOpticalBinding, ...]`; default expression `()`.
- `projection(self)`; `property`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.
- `optical_model(self, layer_name)`.


## ncmemsim.finite_confinement_reporting

`ncmemsim/finite_confinement_reporting.py`

Explicit exports: `FiniteConfinementStudyReport`, `write_finite_confinement_study_bundle`, `load_finite_confinement_study_bundle`

### FiniteConfinementStudyReport

Bases: `_Owned`.

Constructor: `__init__(self, title, cases)`.

- `from_dict(cls, raw)`; `classmethod`.

- `write_finite_confinement_study_bundle(report, destination)`
- `load_finite_confinement_study_bundle(destination)`

## ncmemsim.fit_diagnostics

`ncmemsim/fit_diagnostics.py`

Explicit exports: `FitUncertaintyDiagnostics`, `analyze_fit_uncertainty`

### FitUncertaintyDiagnostics

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `parameter_names: tuple[str, ...]`; required declaration.
- Field `n_observations: int`; required declaration.
- Field `n_parameters: int`; required declaration.
- Field `degrees_of_freedom: int`; required declaration.
- Field `jacobian_rank: int`; required declaration.
- Field `active_bound_count: int`; required declaration.
- Field `scaled_singular_values: np.ndarray`; required declaration.
- Field `scaled_condition_number: float`; required declaration.
- Field `residual_variance: float | None`; required declaration.
- Field `covariance_matrix: np.ndarray | None`; required declaration.
- Field `standard_errors: np.ndarray | None`; required declaration.
- Field `correlation_matrix: np.ndarray | None`; required declaration.
- `jacobian_full_rank(self) -> bool`; `property`.
- `locally_identifiable(self) -> bool`; `property`.
- `bound_constrained(self) -> bool`; `property`.
- `covariance_available(self) -> bool`; `property`.
- `parameter_standard_errors(self) -> dict[str, float] | None`; `property`.
- `to_dict(self) -> dict[str, Any]`.

- `analyze_fit_uncertainty(result: DeterministicFitResult) -> FitUncertaintyDiagnostics`

## ncmemsim.fitting

`ncmemsim/fitting.py`

Explicit exports: `DeterministicFitResult`, `FitParameter`, `FitParameterSet`, `LeastSquaresConfig`, `ObjectiveEvaluation`, `evaluate_least_squares_objective`, `least_squares_residuals`, `run_least_squares_fit`

### FitParameter

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `initial_value: float`; required declaration.
- Field `lower_bound: float`; required declaration.
- Field `upper_bound: float`; required declaration.
- Field `unit: str | None`; default expression `None`.
- Field `description: str | None`; default expression `None`.
- `contains(self, value: float) -> bool`.
- `to_dict(self) -> dict[str, Any]`.

### FitParameterSet

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `parameters: tuple[FitParameter, ...]`; required declaration.
- `n_parameters(self) -> int`; `property`.
- `names(self) -> tuple[str, ...]`; `property`.
- `initial_values(self) -> np.ndarray`; `property`.
- `lower_bounds(self) -> np.ndarray`; `property`.
- `upper_bounds(self) -> np.ndarray`; `property`.
- `validate_values(self, values: np.ndarray | Sequence[float]) -> np.ndarray`.
- `values_to_dict(self, values: np.ndarray | Sequence[float]) -> dict[str, float]`.
- `to_dict(self) -> dict[str, Any]`.
- `specification_hash(self) -> str`.

### LeastSquaresConfig

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `ftol: float`; default expression `1e-08`.
- Field `xtol: float`; default expression `1e-08`.
- Field `gtol: float`; default expression `1e-08`.
- Field `max_nfev: int`; default expression `1000`.
- `to_dict(self) -> dict[str, Any]`.
- `configuration_hash(self) -> str`.

### DeterministicFitResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `parameter_set: FitParameterSet`; required declaration.
- Field `config: LeastSquaresConfig`; required declaration.
- Field `initial_values: np.ndarray`; required declaration.
- Field `fitted_values: np.ndarray`; required declaration.
- Field `objective_residuals: np.ndarray`; required declaration.
- Field `success: bool`; required declaration.
- Field `status: int`; required declaration.
- Field `message: str`; required declaration.
- Field `nfev: int`; required declaration.
- Field `njev: int | None`; required declaration.
- Field `optimality: float`; required declaration.
- Field `active_mask: np.ndarray`; required declaration.
- Field `scipy_version: str`; required declaration.
- Field `jacobian: np.ndarray | None`; default expression `None`.
- `objective_sum_squares(self) -> float`; `property`.
- `cost(self) -> float`; `property`.
- `parameter_specification_hash(self) -> str`; `property`.
- `solver_configuration_hash(self) -> str`; `property`.
- `initial_parameters(self) -> dict[str, float]`; `property`.
- `fitted_parameters(self) -> dict[str, float]`; `property`.
- `to_dict(self) -> dict[str, Any]`.

### ObjectiveEvaluation

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `residuals: np.ndarray`; required declaration.
- Field `objective_residuals: np.ndarray`; required declaration.
- Field `weighted: bool`; required declaration.
- Field `residual_sum_squares: float`; required declaration.
- Field `objective_sum_squares: float`; required declaration.
- Field `root_mean_square_error: float`; required declaration.
- Field `mean_absolute_error: float`; required declaration.
- Field `coefficient_of_determination: float | None`; required declaration.
- `n_points(self) -> int`; `property`.
- `to_dict(self) -> dict[str, Any]`.

- `least_squares_residuals(observed: np.ndarray | Sequence[float], predicted: np.ndarray | Sequence[float], *, uncertainty: np.ndarray | Sequence[float] | None=None) -> np.ndarray`
- `evaluate_least_squares_objective(observed: np.ndarray | Sequence[float], predicted: np.ndarray | Sequence[float], *, uncertainty: np.ndarray | Sequence[float] | None=None) -> ObjectiveEvaluation`
- `run_least_squares_fit(parameter_set: FitParameterSet, residual_function: ResidualFunction, *, config: LeastSquaresConfig | None=None) -> DeterministicFitResult`

## ncmemsim.golden

`ncmemsim/golden.py`

No explicit export list; documented entry points need individual approval.

- `reference_case(n_fgs: int) -> dict[str, Any]`
- `retention_reference_case() -> dict[str, Any]`
- `build_golden_suite() -> dict[str, Any]`
- `write_golden_suite(path: str | Path) -> Path`
- `compare_golden(actual: dict[str, Any], expected: dict[str, Any], rtol: float=1e-10, atol: float=1e-13) -> list[str]`

## ncmemsim.hashing

`ncmemsim/hashing.py`

Explicit exports: `canonical_hash`

- `canonical_hash(value: Any) -> str`

## ncmemsim.independent_data

`ncmemsim/independent_data.py`

Explicit exports: `AcquisitionLineage`, `UncertaintyBudget`, `ExperimentalDataPackage`, `IndependentStudySplit`, `AcquisitionGap`

### AcquisitionLineage

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `study_id: str`; required declaration.
- Field `specimen_id: str | None`; required declaration.
- Field `acquisition_id: str | None`; required declaration.
- Field `acquisition_roots: tuple[str, ...]`; required declaration.
- Field `observation_groups: tuple[str, ...]`; required declaration.
- Field `observation_ids: tuple[str, ...]`; required declaration.
- Field `observation_artifact_sha256: tuple[str, ...]`; required declaration.
- Field `data_kind: str`; required declaration.
- Field `source_locator: str`; required declaration.
- Field `source_doi: str | None`; default expression `None`.
- Field `transformations: tuple[str, ...]`; default expression `()`.
- Field `shared_systematic_ids: tuple[str, ...]`; default expression `()`.
- Field `redistribution_terms: str | None`; default expression `None`.
- Field `temperature_K: float | None`; default expression `None`.
- Field `temperature_standard_uncertainty_K: float | None`; default expression `None`.
- Field `material_description: str | None`; default expression `None`.
- Field `specimen_characterization: str | None`; default expression `None`.
- Field `measurement_geometry: str | None`; default expression `None`.
- Field `instrument_and_calibration: str | None`; default expression `None`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

### UncertaintyBudget

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `observable_unit: str | None`; required declaration.
- Field `independent_unit: str | None`; required declaration.
- Field `observable_origin: str`; required declaration.
- Field `standard_uncertainty: tuple[float, ...] | None`; required declaration.
- Field `independent_policy: str`; required declaration.
- Field `independent_standard_uncertainty: tuple[float, ...] | None`; required declaration.
- Field `correlation_policy: str`; required declaration.
- Field `covariance: tuple[tuple[float, ...], ...] | None`; required declaration.
- Field `sources: tuple[str, ...]`; required declaration.
- Field `notes: str`; required declaration.
- Field `missing_components: tuple[str, ...]`; default expression `()`.
- Field `legacy_uncertainty_role: str`; default expression `'unknown'`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

### ExperimentalDataPackage

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `dataset_evidence: DatasetEvidence`; required declaration.
- Field `lineage: AcquisitionLineage`; required declaration.
- Field `uncertainty: UncertaintyBudget`; required declaration.
- Field `applicability: str`; required declaration.
- Field `reviewer: str | None`; default expression `None`.
- Field `review_notes: str | None`; default expression `None`.
- Field `acquisition_gaps: tuple[str, ...]`; default expression `()`.
- `summary(self)`; `property`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

### IndependentStudySplit

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `training: tuple[ExperimentalDataPackage, ...]`; required declaration.
- Field `validation: tuple[ExperimentalDataPackage, ...]`; required declaration.
- Field `reviewer: str | None`; default expression `None`.
- Field `review_notes: str | None`; default expression `None`.
- Field `shared_systematics_assessment: str | None`; default expression `None`.
- `summary(self)`; `property`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

### AcquisitionGap

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `candidate_id: str`; required declaration.
- Field `source_url: str`; required declaration.
- Field `missing_evidence: tuple[str, ...]`; required declaration.
- Field `reason: str`; required declaration.
- Field `decision: str`; default expression `'pending'`.
- Field `source_doi: str | None`; default expression `None`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.


## ncmemsim.independent_optical_fit

`ncmemsim/independent_optical_fit.py`

Explicit exports: `OpticalFitSpecification`, `OpticalTrainingContext`, `OpticalTrainingFitResult`, `predict_optical_training`, `fit_optical_training`

### OpticalFitSpecification

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `parameter_set: FitParameterSet`; required declaration.
- Field `solver_config: LeastSquaresConfig`; required declaration.
- Field `wavelength_min_nm: float`; required declaration.
- Field `wavelength_max_nm: float`; required declaration.
- Field `sample_form: str`; required declaration.
- Field `assumption_review: str`; required declaration.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

### OpticalTrainingContext

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `data_package: ExperimentalDataPackage`; required declaration.
- Field `specification: OpticalFitSpecification`; required declaration.
- Field `mode: str`; required declaration.
- `summary(self)`; `property`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

- `predict_optical_training(context: OpticalTrainingContext, values=None)`
### OpticalTrainingFitResult

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `record_json: str`; required declaration.
- `summary(self)`; `property`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

- `fit_optical_training(context: OpticalTrainingContext)`

## ncmemsim.independent_optical_validation

`ncmemsim/independent_optical_validation.py`

Explicit exports: `OpticalHoldoutCriteria`, `OpticalHoldoutPlan`, `OpticalHoldoutEvaluation`, `review_optical_holdout_admission`, `evaluate_optical_holdout`

### OpticalHoldoutCriteria

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `max_rmse_m_inv: float`; required declaration.
- Field `max_whitened_rmse: float`; required declaration.
- Field `max_abs_marginal_standardized_residual: float`; required declaration.
- Field `min_observations: int`; required declaration.
- Field `require_local_identifiability: bool`; default expression `True`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

### OpticalHoldoutPlan

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `training_context: OpticalTrainingContext`; required declaration.
- Field `criteria: OpticalHoldoutCriteria`; required declaration.
- Field `mode: str`; required declaration.
- Field `predeclaration_evidence: str`; required declaration.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

- `review_optical_holdout_admission(split: IndependentStudySplit)`
### OpticalHoldoutEvaluation

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `record_json: str`; required declaration.
- `summary(self)`; `property`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

- `evaluate_optical_holdout(plan: OpticalHoldoutPlan, training_fit: OpticalTrainingFitResult, split: IndependentStudySplit)`

## ncmemsim.interoperability

`ncmemsim/interoperability.py`

Explicit exports: `InteroperabilitySource`, `InteroperabilityDataset`, `ObservableMapping`, `convert_interoperability_data`

### InteroperabilitySource

Bases: `_Owned`.

Constructor: `__init__(self, source_id, file_sha256, simulator, simulator_version, models, citation)`.

- `from_dict(cls, raw)`; `classmethod`.

### InteroperabilityDataset

Bases: `_Owned`.

Constructor: `__init__(self, dataset_id, source, metadata, columns, exclusions)`.

- `from_dict(cls, raw)`; `classmethod`.

### ObservableMapping

Bases: `_Owned`.

Constructor: `__init__(self, dataset_hash, column, target_quantity, target_unit, sign, offset, area_operation, rationale)`.

- `from_dict(cls, raw)`; `classmethod`.

- `convert_interoperability_data(dataset, mapping)`

## ncmemsim.interoperability_comparison

`ncmemsim/interoperability_comparison.py`

Explicit exports: `InteroperabilityComparison`, `compare_interoperability_data`

### InteroperabilityComparison

Bases: `_Owned`.

Constructor: `__init__(self, reference, candidate, mappings, target_metadata, applicability_review, axis_atol, axis_rtol, atol, rtol)`.

- `from_dict(cls, raw)`; `classmethod`.

- `compare_interoperability_data(comparison)`

## ncmemsim.io

`ncmemsim/io.py`

Explicit exports: `load_cv_csv`, `load_memory_window_vs_program_voltage_csv`, `load_memory_window_vs_programming_time_csv`, `load_optical_absorption_csv`, `load_retention_charge_fraction_csv`, `load_retention_delta_vfb_csv`

- `load_optical_absorption_csv(path: str | Path, *, sn_fraction: float, metadata: ExperimentalDatasetMetadata) -> OpticalAbsorptionDataset`
- `load_cv_csv(path: str | Path, *, metadata: ExperimentalDatasetMetadata, sweep_direction: str, measurement_frequency_Hz: float | None=None) -> DeviceObservableDataset`
- `load_memory_window_vs_program_voltage_csv(path: str | Path, *, metadata: ExperimentalDatasetMetadata, program_pulse_width_s: float, measurement_frequency_Hz: float | None=None) -> DeviceObservableDataset`
- `load_memory_window_vs_programming_time_csv(path: str | Path, *, metadata: ExperimentalDatasetMetadata, program_voltage_V: float, measurement_frequency_Hz: float | None=None) -> DeviceObservableDataset`
- `load_retention_delta_vfb_csv(path: str | Path, *, metadata: ExperimentalDatasetMetadata, retention_gate_voltage_V: float, measurement_frequency_Hz: float | None=None) -> DeviceObservableDataset`
- `load_retention_charge_fraction_csv(path: str | Path, *, metadata: ExperimentalDatasetMetadata, retention_gate_voltage_V: float, measurement_frequency_Hz: float | None=None) -> DeviceObservableDataset`

## ncmemsim.kinetics

`ncmemsim/kinetics.py`

No explicit export list; documented entry points need individual approval.

### KineticsConfig

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `nu0_Hz: float`; default expression `1000000000000.0`.
- Field `nu1_Hz: float`; default expression `10000000000.0`.
- Field `nu2_Hz: float`; default expression `3000000000.0`.
- Field `capacitance_eps_r: float`; default expression `8.0`.
- Field `density_profile: str`; default expression `'front_loaded'`.

### RateArrays

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `r01: np.ndarray`; required declaration.
- Field `r12: np.ndarray`; required declaration.
- Field `r21: np.ndarray`; required declaration.
- Field `r10: np.ndarray`; required declaration.
- Field `tprog: np.ndarray`; required declaration.
- Field `terase: np.ndarray`; required declaration.
- Field `field_V_m: np.ndarray`; required declaration.

### OccupancyEngine

Bases: none.

Constructor: `__init__(self, tunneling_engine, config: KineticsConfig | None=None)`.

- `nanocrystal_volume(diameter_m)`; `staticmethod`.
- `nanocrystal_density(self, diameter_m, volume_fraction)`.
- `effective_density(self, diameter_m, volume_fraction, active_fraction)`.
- `nc_capacitance(self, diameter_m)`.
- `charging_energy_J(self, diameter_m)`.
- `gamma_c(self, diameter_m, temperature_K)`.
- `grid(fg)`; `staticmethod`.
- `density_profile(self, fg, x_m)`.
- `rates(self, fg, x_m, veff_V: float, tunnel_base_distance_m: float, temperature_K: float, field_V_m: float | None=None) -> RateArrays`.
- `step(state: FloatingGateState, rates: RateArrays, dt_s: float) -> FloatingGateState`; `staticmethod`.
- `step_backward_euler(state: FloatingGateState, rates: RateArrays, dt_s: float) -> FloatingGateState`; `staticmethod`.
- `charge_density_C_m3(state, density_m3)`; `staticmethod`.
- `total_charge_C_m2(rho_C_m3, dx_m)`; `staticmethod`.
- `combine_rates(electrical: RateArrays, photo) -> RateArrays`; `staticmethod`.


## ncmemsim.layers

`ncmemsim/layers.py`

No explicit export list; documented entry points need individual approval.

### Layer

Bases: none.

Decorators: `dataclass`.

- Field `name: str`; required declaration.
- Field `material: Material`; required declaration.
- Field `thickness_nm: float`; required declaration.
- Field `role: str`; required declaration.
- Field `metadata: dict[str, Any]`; default expression `field(default_factory=dict)`.
- `validate(self)`.
- `eps_r(self)`; `property`.
- `to_dict(self)`.

### FloatingGateLayer

Bases: none.

Decorators: `dataclass`.

- Field `name: str`; required declaration.
- Field `matrix_material: Material`; required declaration.
- Field `thickness_nm: float`; required declaration.
- Field `nc_material: NanocrystalMaterial`; required declaration.
- Field `nc_diameter_nm: float`; required declaration.
- Field `nc_volume_fraction: float`; required declaration.
- Field `electrically_active_fraction: float`; required declaration.
- Field `spatial_profile: str`; default expression `'uniform'`.
- Field `grid_points: int`; default expression `31`.
- Field `metadata: dict[str, Any]`; default expression `field(default_factory=dict)`.
- `validate(self)`.
- `eps_r(self)`; `property`.
- `role(self)`; `property`.
- `to_dict(self)`.


## ncmemsim.materials

`ncmemsim/materials/__init__.py`

Explicit exports: `Material`, `NanocrystalMaterial`, `HFO2`, `SIO2`, `SILICON`, `make_ge`, `make_gesn`, `GeSnModel`, `GeSnParameterSet`, `MaterialProperty`, `ParameterProvenance`, `ParameterStatus`, `registry`, `MaterialRegistry`, `BarrierModel`, `BandAlignmentResult`, `CompactOpticalMaterialModel`, `OpticalPoint`


## ncmemsim.materials.band_alignment

`ncmemsim/materials/band_alignment/__init__.py`

Explicit exports: `BarrierModel`, `BandAlignmentResult`


## ncmemsim.materials.band_alignment.barriers

`ncmemsim/materials/band_alignment/barriers.py`

No explicit export list; documented entry points need individual approval.

### BandAlignmentResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `conduction_barrier_eV: float`; required declaration.
- Field `valence_barrier_eV: float | None`; required declaration.
- Field `model: str`; required declaration.

### BarrierModel

Bases: none.

- `affinity_rule(nc: NanocrystalMaterial, oxide: Material) -> BandAlignmentResult`; `staticmethod`.
- `calibrated(conduction_barrier_eV: float, valence_barrier_eV: float | None=None) -> BandAlignmentResult`; `staticmethod`.


## ncmemsim.materials.base

`ncmemsim/materials/base.py`

No explicit export list; documented entry points need individual approval.

### Material

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `eps_r: float`; required declaration.
- Field `electron_affinity_eV: float | None`; default expression `None`.
- Field `bandgap_eV: float | None`; default expression `None`.
- Field `electron_effective_mass_m0: float | None`; default expression `None`.
- Field `hole_effective_mass_m0: float | None`; default expression `None`.
- Field `metadata: dict[str, Any]`; default expression `field(default_factory=dict)`.
- Field `properties: Mapping[str, MaterialProperty]`; default expression `field(default_factory=dict)`.
- `property_manifest(self) -> dict[str, Any]`.
- `to_dict(self) -> dict[str, Any]`.

### NanocrystalMaterial

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `sn_fraction: float`; required declaration.
- Field `eps_r_nc: float`; required declaration.
- Field `effective_mass_m0: float`; required declaration.
- Field `phi_barrier_prog_eV: float`; required declaration.
- Field `phi_barrier_erase_eV: float`; required declaration.
- Field `bandgap_eV: float | None`; default expression `None`.
- Field `electron_affinity_eV: float | None`; default expression `None`.
- Field `metadata: dict[str, Any]`; default expression `field(default_factory=dict)`.
- Field `properties: Mapping[str, MaterialProperty]`; default expression `field(default_factory=dict)`.
- Field `model_name: str`; default expression `'NanocrystalMaterial'`.
- Field `model_version: str`; default expression `'default-v1'`.
- `property_manifest(self) -> dict[str, Any]`.
- `to_dict(self) -> dict[str, Any]`.


## ncmemsim.materials.database

`ncmemsim/materials/database.py`

No explicit export list; documented entry points need individual approval.

- `get_base_property(material: str, property_name: str) -> MaterialProperty`

## ncmemsim.materials.electron_hole_coulomb

`ncmemsim/materials/electron_hole_coulomb.py`

Explicit exports: `evaluate_electron_hole_coulomb`

- `evaluate_electron_hole_coulomb(electron, hole, *, relative_permittivity, screening_evidence)`

## ncmemsim.materials.finite_confinement

`ncmemsim/materials/finite_confinement.py`

Explicit exports: `FiniteConfinementResult`, `evaluate_finite_confinement`

### FiniteConfinementResult

Bases: none.

Decorators: `_dataclass(frozen=True, slots=True)`.

- Field `request: _Request`; required declaration.
- Field `status: str`; required declaration.
- Field `reason: str | None`; default expression `None`.
- Field `rho: float | None`; default expression `None`.
- Field `beta: float | None`; default expression `None`.
- Field `threshold_residual: float | None`; default expression `None`.
- Field `x_bracket: tuple[float, float] | None`; default expression `None`.
- Field `depth_fraction_bracket: tuple[float, float] | None`; default expression `None`.
- Field `iterations: int`; default expression `0`.
- Field `x: float | None`; default expression `None`.
- Field `y: float | None`; default expression `None`.
- Field `scaled_matching_residual: float | None`; default expression `None`.
- Field `energy_J: float | None`; default expression `None`.
- Field `penetration_depth_m: float | None`; default expression `None`.
- Field `inside_probability: float | None`; default expression `None`.
- Field `outside_probability: float | None`; default expression `None`.
- `to_dict(self)`.

- `evaluate_finite_confinement(request)`

## ncmemsim.materials.finite_confinement_contracts

`ncmemsim/materials/finite_confinement_contracts.py`

Explicit exports: `FiniteConfinementRequest`, `confinement_depth_eV_to_J`

- `confinement_depth_eV_to_J(depth_eV)`
### FiniteConfinementRequest

Bases: `_Archive`.

Decorators: `_dataclass(frozen=True, slots=True)`.

- Field `carrier: str`; required declaration.
- Field `dot_material: str`; required declaration.
- Field `host_material: str`; required declaration.
- Field `radius_m: float`; required declaration.
- Field `inside_mass_m0: float`; required declaration.
- Field `outside_mass_m0: float`; required declaration.
- Field `depth_J: float`; required declaration.
- Field `temperature_K: float`; required declaration.
- Field `radius_evidence: _Evidence`; required declaration.
- Field `inside_mass_evidence: _Evidence`; required declaration.
- Field `outside_mass_evidence: _Evidence`; required declaration.
- Field `depth_evidence: _Evidence`; required declaration.
- Field `applicability: _Evidence`; required declaration.
- `numerical_policy(self)`; `property`.
- `to_dict(self)`.
- `from_dict(cls, raw)`; `classmethod`.


## ncmemsim.materials.interpolation

`ncmemsim/materials/interpolation.py`

No explicit export list; documented entry points need individual approval.

- `validate_fraction(x: float) -> float`
- `linear(x: float, a: float, b: float) -> float`
- `bowing(x: float, a: float, b: float, bowing_parameter: float=0.0) -> float`
- `vegard(x: float, a: float, b: float, bowing_parameter: float=0.0) -> float`

## ncmemsim.materials.models

`ncmemsim/materials/models/__init__.py`

Explicit exports: `make_ge`, `make_gesn`, `GeSnModel`, `GeSnParameterSet`


## ncmemsim.materials.models.ge

`ncmemsim/materials/models/ge.py`

No explicit export list; documented entry points need individual approval.

- `make_ge(*, phi_barrier_prog_eV: float=2.8, phi_barrier_erase_eV: float=2.8, parameter_set: str='default-v1') -> NanocrystalMaterial`

## ncmemsim.materials.models.gesn

`ncmemsim/materials/models/gesn.py`

No explicit export list; documented entry points need individual approval.

### GeSnParameterSet

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; default expression `'default-v1'`.
- Field `eps_bowing: float`; default expression `0.0`.
- Field `bandgap_bowing_eV: float`; default expression `2.4`.
- Field `affinity_bowing_eV: float`; default expression `0.0`.
- Field `mass_bowing_m0: float`; default expression `0.0`.
- Field `barrier_bowing_eV: float`; default expression `0.0`.
- Field `phi_ge_prog_eV: float`; default expression `2.8`.
- Field `phi_sn_prog_eV: float`; default expression `2.0`.
- Field `phi_ge_erase_eV: float`; default expression `2.8`.
- Field `phi_sn_erase_eV: float`; default expression `2.0`.

### GeSnModel

Bases: none.

Constructor: `__init__(self, composition: float, parameter_set: GeSnParameterSet | None=None)`.

- `build(self) -> NanocrystalMaterial`.

- `make_gesn(sn_fraction: float, **kwargs) -> NanocrystalMaterial`

## ncmemsim.materials.optics

`ncmemsim/materials/optics/__init__.py`

Explicit exports: `CompactOpticalMaterialModel`, `CompositeGeSnAbsorptionModel`, `EvaluationDomainStatus`, `GESN_NEAR_EDGE_FIT_PARAMETER_NAMES`, `GeSnAbsorptionParameterSet`, `GeSnNearEdgeCalibrationResult`, `GeSnNearEdgeFitResult`, `GeSnNearEdgeParameterSet`, `GeSnNearEdgeReferenceModel`, `GeSnOpticalParameterSet`, `NearEdgeBranch`, `NearEdgeOpticalPoint`, `OpticalPoint`, `OpticalValidationDomain`, `TRAN_2016_NEAR_EDGE_DOMAIN`, `TRAN_2016_NEAR_EDGE_PARAMETERS`, `direct_gap_gesn_eV`, `fit_gesn_near_edge_absorption`, `indirect_gap_gesn_eV`, `photon_energy_eV`, `phonon_occupation`, `predict_gesn_near_edge_absorption_m_inv`, `qualify_gesn_near_edge_fit`


## ncmemsim.materials.optics.domain

`ncmemsim/materials/optics/domain.py`

No explicit export list; documented entry points need individual approval.

### EvaluationDomainStatus

Bases: `str`, `Enum`.

- Assignment `WITHIN_VALIDATION_DOMAIN = 'within_validation_domain'`.
- Assignment `EXTRAPOLATED = 'extrapolated'`.

### OpticalValidationDomain

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `sn_fraction_min: float`; required declaration.
- Field `sn_fraction_max: float`; required declaration.
- Field `wavelength_min_nm: float`; required declaration.
- Field `wavelength_max_nm: float`; required declaration.
- Field `temperature_note: str | None`; default expression `None`.
- Field `doi: str | None`; default expression `None`.
- `classify(self, *, sn_fraction: float, wavelength_nm: float) -> EvaluationDomainStatus`.
- `contains(self, *, sn_fraction: float, wavelength_nm: float) -> bool`.
- `to_dict(self) -> dict[str, Any]`.


## ncmemsim.materials.optics.models

`ncmemsim/materials/optics/models.py`

No explicit export list; documented entry points need individual approval.

### OpticalPoint

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `wavelength_nm: float`; required declaration.
- Field `photon_energy_eV: float`; required declaration.
- Field `absorption_coefficient_m_inv: float`; required declaration.
- Field `direct_gap_eV: float | None`; default expression `None`.
- Field `indirect_gap_eV: float | None`; default expression `None`.
- Field `alpha_direct_m_inv: float | None`; default expression `None`.
- Field `alpha_indirect_m_inv: float | None`; default expression `None`.
- Field `alpha_urbach_m_inv: float | None`; default expression `None`.
- Field `refractive_index: float | None`; default expression `None`.
- Field `extinction_coefficient: float | None`; default expression `None`.
- Field `provenance: Mapping[str, ParameterProvenance] | None`; default expression `None`.

### GeSnOpticalParameterSet

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; default expression `'gesn-optical-300K-v1'`.
- Field `temperature_K: float`; default expression `300.0`.
- Field `ge_direct_gap_eV: float`; default expression `0.7985`.
- Field `alpha_sn_direct_gap_eV: float`; default expression `-0.413`.
- Field `direct_gap_bowing_eV: float`; default expression `2.89`.
- Field `ge_indirect_gap_eV: float`; default expression `0.664`.
- Field `alpha_sn_indirect_gap_eV: float`; default expression `0.092`.
- Field `indirect_gap_bowing_eV: float`; default expression `0.89`.
- Field `absorption_prefactor_m_inv_eV_sqrt: float`; default expression `10000000.0`.
- Field `broadening_eV: float`; default expression `0.0`.

- `photon_energy_eV(wavelength_nm: float) -> float`
- `direct_gap_gesn_eV(sn_fraction: float, parameters: GeSnOpticalParameterSet | None=None) -> float`
- `indirect_gap_gesn_eV(sn_fraction: float, parameters: GeSnOpticalParameterSet | None=None) -> float`
### CompactOpticalMaterialModel

Bases: none.

Constructor: `__init__(self, parameters: GeSnOpticalParameterSet | None=None)`.

- `direct_gap_property(self, material: NanocrystalMaterial) -> MaterialProperty`.
- `indirect_gap_property(self, material: NanocrystalMaterial) -> MaterialProperty`.
- `evaluate(self, material: NanocrystalMaterial, wavelength_nm: float) -> OpticalPoint`.

### GeSnAbsorptionParameterSet

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; default expression `'gesn-absorption-compact-v1'`.
- Field `direct_prefactor_A: float`; default expression `10000000.0`.
- Field `indirect_prefactor_A: float`; default expression `1000000.0`.
- Field `phonon_energy_eV: float`; default expression `0.027`.
- Field `urbach_energy_eV: float`; default expression `0.012`.
- Field `urbach_edge_alpha_m_inv: float`; default expression `100000.0`.
- Field `temperature_K: float`; default expression `300.0`.

- `urbach_absorption_m_inv(photon_energy_eV: float, direct_gap_eV: float, parameters: GeSnAbsorptionParameterSet) -> float`
- `indirect_absorption_m_inv(photon_energy_eV: float, indirect_gap_eV: float, parameters: GeSnAbsorptionParameterSet) -> float`
- `direct_absorption_m_inv(photon_energy_eV: float, direct_gap_eV: float, parameters: GeSnAbsorptionParameterSet) -> float`
### CompositeGeSnAbsorptionModel

Bases: none.

Constructor: `__init__(self, optical_parameters: GeSnOpticalParameterSet | None=None, absorption_parameters: GeSnAbsorptionParameterSet | None=None)`.

- `evaluate(self, material: NanocrystalMaterial, wavelength_nm: float) -> OpticalPoint`.

- `phonon_occupation(phonon_energy_eV: float, temperature_K: float) -> float`

## ncmemsim.materials.optics.near_edge

`ncmemsim/materials/optics/near_edge.py`

No explicit export list; documented entry points need individual approval.

### GeSnNearEdgeParameterSet

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; default expression `TRAN_2016_PARAMETER_SET_NAME`.
- Field `direct_prefactor_A: float`; default expression `3680000.0`.
- Field `urbach_energy_eV: float`; default expression `0.01058`.
- Field `temperature_K: float`; default expression `300.0`.
- Field `provenance: Mapping[str, ParameterProvenance] | None`; default expression `None`.

### NearEdgeConnection

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `direct_gap_eV: float`; required declaration.
- Field `connection_offset_eV: float`; required declaration.
- Field `connection_energy_eV: float`; required declaration.
- Field `urbach_prefactor_m_inv: float`; required declaration.

- `derive_near_edge_connection(direct_gap_eV: float, parameters: GeSnNearEdgeParameterSet | None=None) -> NearEdgeConnection`
- `near_edge_direct_absorption_m_inv(photon_energy_eV: float, direct_gap_eV: float, parameters: GeSnNearEdgeParameterSet | None=None) -> float`
- `near_edge_urbach_absorption_m_inv(photon_energy_eV: float, direct_gap_eV: float, parameters: GeSnNearEdgeParameterSet | None=None) -> float`
### NearEdgeBranch

Bases: `str`, `Enum`.

- Assignment `URBACH = 'urbach'`.
- Assignment `DIRECT = 'direct'`.

### NearEdgeOpticalPoint

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `wavelength_nm: float`; required declaration.
- Field `photon_energy_eV: float`; required declaration.
- Field `absorption_coefficient_m_inv: float`; required declaration.
- Field `direct_gap_eV: float`; required declaration.
- Field `connection_energy_eV: float`; required declaration.
- Field `branch: NearEdgeBranch`; required declaration.
- Field `domain_status: EvaluationDomainStatus`; required declaration.
- Field `provenance: Mapping[str, ParameterProvenance]`; required declaration.

### GeSnNearEdgeReferenceModel

Bases: none.

Constructor: `__init__(self, parameters: GeSnNearEdgeParameterSet | None=None, validation_domain: OpticalValidationDomain | None=None) -> None`.

- `evaluate(self, material: NanocrystalMaterial, wavelength_nm: float) -> NearEdgeOpticalPoint`.


## ncmemsim.materials.optics.near_edge_calibration

`ncmemsim/materials/optics/near_edge_calibration.py`

Explicit exports: `GeSnNearEdgeCalibrationResult`, `qualify_gesn_near_edge_fit`

### GeSnNearEdgeCalibrationResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `fitted_parameter_set_name: str`; required declaration.
- Field `validation_dataset_id: str`; required declaration.
- Field `validation_dataset_hash: str`; required declaration.
- Field `qualification: CalibrationQualification`; required declaration.
- Field `predicted_absorption_m_inv: np.ndarray`; required declaration.
- Field `calibrated_parameter_set: GeSnNearEdgeParameterSet | None`; default expression `None`.
- `calibrated(self) -> bool`; `property`.
- `failed_criteria(self) -> tuple[str, ...]`; `property`.
- `to_dict(self) -> dict[str, Any]`.

- `qualify_gesn_near_edge_fit(fit_result: GeSnNearEdgeFitResult, validation_dataset: OpticalAbsorptionDataset, *, criteria: CalibrationCriteria, calibrated_parameter_set_name: str) -> GeSnNearEdgeCalibrationResult`

## ncmemsim.materials.optics.near_edge_fit

`ncmemsim/materials/optics/near_edge_fit.py`

Explicit exports: `GESN_NEAR_EDGE_FIT_PARAMETER_NAMES`, `GeSnNearEdgeFitResult`, `fit_gesn_near_edge_absorption`, `predict_gesn_near_edge_absorption_m_inv`

- `predict_gesn_near_edge_absorption_m_inv(wavelength_nm: np.ndarray | Sequence[float], *, sn_fraction: float, parameters: GeSnNearEdgeParameterSet) -> np.ndarray`
### GeSnNearEdgeFitResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `dataset_id: str`; required declaration.
- Field `dataset_hash: str`; required declaration.
- Field `fitted_parameter_set: GeSnNearEdgeParameterSet`; required declaration.
- Field `numerical_result: DeterministicFitResult`; required declaration.
- Field `objective: ObjectiveEvaluation`; required declaration.
- Field `uncertainty_diagnostics: FitUncertaintyDiagnostics`; required declaration.
- Field `predicted_absorption_m_inv: np.ndarray`; required declaration.
- `weighted(self) -> bool`; `property`.
- `fitted_parameters(self) -> dict[str, float]`; `property`.
- `parameter_standard_errors(self) -> dict[str, float] | None`; `property`.
- `parameter_correlation(self) -> dict[str, dict[str, float]] | None`; `property`.
- `to_dict(self) -> dict[str, Any]`.

- `fit_gesn_near_edge_absorption(dataset: OpticalAbsorptionDataset, parameter_set: FitParameterSet, *, fitted_parameter_set_name: str, config: LeastSquaresConfig | None=None, model_temperature_K: float | None=None) -> GeSnNearEdgeFitResult`

## ncmemsim.materials.presets

`ncmemsim/materials/presets.py`

No explicit export list; documented entry points need individual approval.


## ncmemsim.materials.provenance

`ncmemsim/materials/provenance.py`

No explicit export list; documented entry points need individual approval.

### ParameterStatus

Bases: `str`, `Enum`.

- Assignment `LITERATURE = 'literature'`.
- Assignment `LITERATURE_FITTED = 'literature_fitted'`.
- Assignment `CALIBRATED = 'calibrated'`.
- Assignment `ASSUMED = 'assumed'`.
- Assignment `ESTIMATED = 'estimated'`.
- Assignment `FITTED = 'fitted'`.
- Assignment `DERIVED = 'derived'`.

### ParameterProvenance

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `source: str`; required declaration.
- Field `status: ParameterStatus`; required declaration.
- Field `doi: str | None`; default expression `None`.
- Field `notes: str | None`; default expression `None`.
- Field `parameter_set: str`; default expression `'default-v1'`.
- Field `reported_uncertainty: float | None`; default expression `None`.
- Field `uncertainty_unit: str | None`; default expression `None`.
- `to_dict(self) -> dict[str, Any]`.

### MaterialProperty

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `value: float`; required declaration.
- Field `unit: str`; required declaration.
- Field `provenance: ParameterProvenance`; required declaration.
- Field `symbol: str | None`; default expression `None`.
- `to_dict(self) -> dict[str, Any]`.


## ncmemsim.materials.registry

`ncmemsim/materials/registry.py`

No explicit export list; documented entry points need individual approval.

### MaterialRegistry

Bases: none.

Constructor: `__init__(self) -> None`.

- `register(self, name: str, factory: Callable[..., Any], *, replace: bool=False) -> None`.
- `create(self, name: str, **kwargs: Any) -> Any`.
- `available(self) -> tuple[str, ...]`.


## ncmemsim.materials.structural

`ncmemsim/materials/structural.py`

Explicit exports: `StructuralEvidence`, `HydrostaticStrainDomain`, `ConfinementDomain`, `HydrostaticStrainGapShiftProfile`, `SphericalConfinementProfile`

### StructuralEvidence

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `source: str`; required declaration.
- Field `locator: str`; required declaration.
- Field `status: ParameterStatus`; required declaration.
- Field `notes: str`; required declaration.
- Field `doi: str | None`; default expression `None`.
- Field `reported_uncertainty: float | None`; default expression `None`.
- Field `uncertainty_unit: str | None`; default expression `None`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

### HydrostaticStrainDomain

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `material: str`; required declaration.
- Field `min_temperature_K: float`; required declaration.
- Field `max_temperature_K: float`; required declaration.
- Field `min_trace_strain: float`; required declaration.
- Field `max_trace_strain: float`; required declaration.
- Field `evidence: StructuralEvidence`; required declaration.
- `validate_point(self, *, temperature_K, trace_strain)`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

### ConfinementDomain

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `material: str`; required declaration.
- Field `min_temperature_K: float`; required declaration.
- Field `max_temperature_K: float`; required declaration.
- Field `min_radius_m: float`; required declaration.
- Field `max_radius_m: float`; required declaration.
- Field `evidence: StructuralEvidence`; required declaration.
- `validate_point(self, *, temperature_K, radius_m)`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

### HydrostaticStrainGapShiftProfile

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `layer_name: str`; required declaration.
- Field `gap_kind: GapKind`; required declaration.
- Field `domain: HydrostaticStrainDomain`; required declaration.
- Field `gap_deformation_potential_eV_per_trace: float`; required declaration.
- Field `coefficient_evidence: StructuralEvidence`; required declaration.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

### SphericalConfinementProfile

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `layer_name: str`; required declaration.
- Field `gap_kind: GapKind`; required declaration.
- Field `hole_branch: str`; required declaration.
- Field `domain: ConfinementDomain`; required declaration.
- Field `electron_mass_m0: float`; required declaration.
- Field `hole_mass_m0: float`; required declaration.
- Field `electron_mass_evidence: StructuralEvidence`; required declaration.
- Field `hole_mass_evidence: StructuralEvidence`; required declaration.
- Field `approximation_evidence: StructuralEvidence`; required declaration.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.


## ncmemsim.materials.structural_confinement

`ncmemsim/materials/structural_confinement.py`

Explicit exports: `SphericalKineticConfinementGapShiftResult`, `evaluate_spherical_kinetic_confinement_gap_shift`

### SphericalKineticConfinementGapShiftResult

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `profile: SphericalConfinementProfile`; required declaration.
- Field `unconfined_gap_eV: float`; required declaration.
- Field `unconfined_gap_evidence: StructuralEvidence`; required declaration.
- Field `temperature_K: float`; required declaration.
- Field `radius_m: float`; required declaration.
- `electron_confinement_energy_eV(self)`; `property`.
- `hole_confinement_energy_eV(self)`; `property`.
- `kinetic_gap_shift_eV(self)`; `property`.
- `confined_gap_eV(self)`; `property`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

- `evaluate_spherical_kinetic_confinement_gap_shift(profile: SphericalConfinementProfile, *, unconfined_gap_eV: float, unconfined_gap_evidence: StructuralEvidence, temperature_K: float, radius_m: float) -> SphericalKineticConfinementGapShiftResult`

## ncmemsim.materials.structural_strain

`ncmemsim/materials/structural_strain.py`

Explicit exports: `HydrostaticStrainGapShiftResult`, `evaluate_hydrostatic_strain_gap_shift`

### HydrostaticStrainGapShiftResult

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `profile: HydrostaticStrainGapShiftProfile`; required declaration.
- Field `unstrained_gap_eV: float`; required declaration.
- Field `unstrained_gap_evidence: StructuralEvidence`; required declaration.
- Field `temperature_K: float`; required declaration.
- Field `trace_strain: float`; required declaration.
- `gap_shift_eV(self)`; `property`.
- `shifted_gap_eV(self)`; `property`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

- `evaluate_hydrostatic_strain_gap_shift(profile: HydrostaticStrainGapShiftProfile, *, unstrained_gap_eV: float, unstrained_gap_evidence: StructuralEvidence, temperature_K: float, trace_strain: float) -> HydrostaticStrainGapShiftResult`

## ncmemsim.materials.temperature

`ncmemsim/materials/temperature.py`

Explicit exports: `ThermalMaterial`, `GapKind`, `ThermalEvidence`, `TemperatureDomain`, `CarrierStatisticsDomain`, `AnchoredVarshniProfile`, `IntrinsicDensityProfile`, `VarshniCoefficientRecord`, `reviewed_varshni_coefficients`, `profile_from_reviewed_record`

### ThermalMaterial

Bases: `str`, `Enum`.

- Assignment `SILICON = 'Si'`.
- Assignment `GERMANIUM = 'Ge'`.
- Assignment `GERMANIUM_TIN = 'GeSn'`.

### GapKind

Bases: `str`, `Enum`.

- Assignment `SUBSTRATE = 'substrate_electronic_gap'`.
- Assignment `GAMMA = 'optical_gamma_gap'`.
- Assignment `L = 'optical_l_gap'`.

### ThermalEvidence

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `source: str`; required declaration.
- Field `locator: str`; required declaration.
- Field `status: ParameterStatus`; required declaration.
- Field `notes: str`; required declaration.
- Field `doi: str | None`; default expression `None`.
- `to_dict(self) -> dict`.
- `from_dict(cls, data: dict) -> ThermalEvidence`; `classmethod`.

### TemperatureDomain

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `material: ThermalMaterial`; required declaration.
- Field `min_temperature_K: float`; required declaration.
- Field `max_temperature_K: float`; required declaration.
- Field `min_sn_fraction: float`; required declaration.
- Field `max_sn_fraction: float`; required declaration.
- Field `evidence: ThermalEvidence`; required declaration.
- Field `strain_state: str`; default expression `'unstrained'`.
- `check(self, temperature_K: float, sn_fraction: float) -> float`.
- `to_dict(self) -> dict`.
- `from_dict(cls, data: dict) -> TemperatureDomain`; `classmethod`.

### CarrierStatisticsDomain

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `min_doping_m3: float`; required declaration.
- Field `max_doping_m3: float`; required declaration.
- Field `minimum_doping_to_intrinsic_ratio: float`; required declaration.
- Field `evidence: ThermalEvidence`; required declaration.
- Field `assumption: str`; default expression `'constant_dos_mass_non_degenerate_fully_ionized'`.
- `check(self, doping_m3: float, intrinsic_density_m3: float) -> None`.
- `to_dict(self) -> dict`.
- `from_dict(cls, data: dict) -> CarrierStatisticsDomain`; `classmethod`.

### AnchoredVarshniProfile

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `gap_kind: GapKind`; required declaration.
- Field `domain: TemperatureDomain`; required declaration.
- Field `sn_fraction: float`; required declaration.
- Field `reference_temperature_K: float`; required declaration.
- Field `reference_gap_eV: float`; required declaration.
- Field `alpha_eV_K: float`; required declaration.
- Field `beta_K: float`; required declaration.
- Field `coefficient_evidence: ThermalEvidence`; required declaration.
- Field `reference_evidence: ThermalEvidence`; required declaration.
- `evaluate(self, temperature_K: float, *, sn_fraction: float | None=None) -> float`.
- `evaluate_property(self, temperature_K: float, *, sn_fraction: float | None=None) -> MaterialProperty`.
- `to_dict(self) -> dict`.
- `from_dict(cls, data: dict) -> AnchoredVarshniProfile`; `classmethod`.

### IntrinsicDensityProfile

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `gap_profile: AnchoredVarshniProfile`; required declaration.
- Field `reference_density_m3: float`; required declaration.
- Field `reference_evidence: ThermalEvidence`; required declaration.
- Field `statistics_domain: CarrierStatisticsDomain`; required declaration.
- `evaluate(self, temperature_K: float, *, substrate_doping_m3: float) -> float`.
- `evaluate_property(self, temperature_K: float, *, substrate_doping_m3: float) -> MaterialProperty`.
- `to_dict(self) -> dict`.
- `from_dict(cls, data: dict) -> IntrinsicDensityProfile`; `classmethod`.

### VarshniCoefficientRecord

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `material: ThermalMaterial`; required declaration.
- Field `gap_kind: GapKind`; required declaration.
- Field `zero_temperature_gap_eV: float`; required declaration.
- Field `alpha_eV_K: float`; required declaration.
- Field `beta_K: float`; required declaration.
- Field `evidence: ThermalEvidence`; required declaration.

- `reviewed_varshni_coefficients() -> tuple[VarshniCoefficientRecord, ...]`
- `profile_from_reviewed_record(record: VarshniCoefficientRecord, *, name: str, domain: TemperatureDomain, reference_temperature_K: float, reference_gap_eV: float, reference_evidence: ThermalEvidence) -> AnchoredVarshniProfile`

## ncmemsim.multilevel_analysis

`ncmemsim/multilevel_analysis.py`

Explicit exports: `MultilevelPreparation`, `MultilevelStudyPlan`, `MultilevelStudyResult`, `analyze_multilevel_results`, `run_multilevel_study`

### MultilevelPreparation

Bases: `_Archive`.

Decorators: `_dataclass(frozen=True)`.

- Field `level_id: str`; required declaration.
- Field `experiment: _Experiment`; required declaration.
- Field `readout_half_width_V: float`; required declaration.
- `to_dict(self)`.
- `from_dict(cls, raw)`; `classmethod`.

### MultilevelStudyPlan

Bases: `_Archive`.

Decorators: `_dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `levels: tuple[MultilevelPreparation, ...]`; required declaration.
- Field `minimum_margin_V: float`; required declaration.
- Field `interval_kind: str`; required declaration.
- Field `evidence: _Evidence`; required declaration.
- `to_dict(self)`.
- `from_dict(cls, raw)`; `classmethod`.

### MultilevelStudyResult

Bases: `_Archive`.

Decorators: `_dataclass(frozen=True)`.

- Field `record_json: str`; required declaration.
- `to_dict(self)`.
- `summary(self)`; `property`.
- `from_dict(cls, raw)`; `classmethod`.

- `analyze_multilevel_results(plan, results)`
- `run_multilevel_study(plan)`

## ncmemsim.multilevel_contracts

`ncmemsim/multilevel_contracts.py`

Explicit exports: `PulseSequenceEvidence`, `ElectricalPulseStep`, `DarkReadoutPolicy`, `WeightReferenceMapping`, `ElectricalPulseSequence`, `ElectricalSequenceExperiment`

### PulseSequenceEvidence

Bases: `_Archive`.

Decorators: `_dataclass(frozen=True)`.

- Field `source: str`; required declaration.
- Field `locator: str`; required declaration.
- Field `data_kind: str`; required declaration.
- Field `notes: str`; required declaration.
- `to_dict(self)`.
- `from_dict(cls, raw)`; `classmethod`.

### ElectricalPulseStep

Bases: `_Archive`.

Decorators: `_dataclass(frozen=True)`.

- Field `step_id: str`; required declaration.
- Field `role: str`; required declaration.
- Field `gate_voltage_V: float`; required declaration.
- Field `duration_s: float`; required declaration.
- Field `internal_dt_s: float`; required declaration.
- `to_dict(self)`.
- `from_dict(cls, raw)`; `classmethod`.

### DarkReadoutPolicy

Bases: `_Archive`.

Decorators: `_dataclass(frozen=True)`.

- Field `condition_id: str`; required declaration.
- Field `read_voltage_V: float`; required declaration.
- Field `evidence: PulseSequenceEvidence`; required declaration.
- `to_dict(self)`.
- `from_dict(cls, raw)`; `classmethod`.

### WeightReferenceMapping

Bases: `_Archive`.

Decorators: `_dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `context_hash: str`; required declaration.
- Field `readout_hash: str`; required declaration.
- Field `low_readout_V: float`; required declaration.
- Field `high_readout_V: float`; required declaration.
- Field `minimum_span_V: float`; required declaration.
- Field `low_preparation: str`; required declaration.
- Field `high_preparation: str`; required declaration.
- Field `applicability: str`; required declaration.
- Field `evidence: PulseSequenceEvidence`; required declaration.
- `to_dict(self)`.
- `from_dict(cls, raw)`; `classmethod`.

### ElectricalPulseSequence

Bases: `_Archive`.

Decorators: `_dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `steps: tuple[ElectricalPulseStep, ...]`; required declaration.
- Field `readout: DarkReadoutPolicy`; required declaration.
- Field `evidence: PulseSequenceEvidence`; required declaration.
- `to_dict(self)`.
- `from_dict(cls, raw)`; `classmethod`.

### ElectricalSequenceExperiment

Bases: `_Archive`.

Decorators: `_dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `context: _ResolvedThermalContext`; required declaration.
- Field `sequence: ElectricalPulseSequence`; required declaration.
- Field `initial_state_json: str`; required declaration.
- Field `weight_reference: WeightReferenceMapping | None`; default expression `None`.
- `from_state(cls, name, context, sequence, initial_state, weight_reference=None)`; `classmethod`.
- `initial_state(self)`; `property`.
- `to_dict(self)`.
- `from_dict(cls, raw)`; `classmethod`.


## ncmemsim.multilevel_ensemble

`ncmemsim/multilevel_ensemble.py`

Explicit exports: `MultilevelEnsemblePlan`, `MultilevelEnsembleResult`, `run_multilevel_ensemble`

### MultilevelEnsemblePlan

Bases: `_Archive`.

Decorators: `_dataclass(frozen=True)`.

- Field `study: _Study`; required declaration.
- Field `manifest: _Manifest`; required declaration.
- Field `delays_s: tuple[float, ...]`; required declaration.
- Field `retention_voltage_V: float`; required declaration.
- Field `internal_dt_s: float`; required declaration.
- Field `evidence: _Evidence`; required declaration.
- `to_dict(self)`.
- `from_dict(cls, raw)`; `classmethod`.

### MultilevelEnsembleResult

Bases: `_Archive`.

Decorators: `_dataclass(frozen=True)`.

- Field `record_json: str`; required declaration.
- `to_dict(self)`.
- `summary(self)`; `property`.
- `from_dict(cls, raw)`; `classmethod`.

- `run_multilevel_ensemble(plan)`

## ncmemsim.multilevel_execution

`ncmemsim/multilevel_execution.py`

Explicit exports: `ElectricalSequenceResult`, `run_electrical_sequence`

### ElectricalSequenceResult

Bases: `_Archive`.

Decorators: `_dataclass(frozen=True)`.

- Field `record_json: str`; required declaration.
- `to_dict(self)`.
- `summary(self)`; `property`.
- `final_state(self)`; `property`.
- `from_dict(cls, raw)`; `classmethod`.

- `run_electrical_sequence(experiment)`

## ncmemsim.multilevel_optical

`ncmemsim/multilevel_optical.py`

Explicit exports: `OpticalSequenceExperiment`, `OpticalSequenceResult`, `MatchedOpticalSequenceResult`, `run_optical_sequence`, `run_matched_optical_sequence`

### OpticalSequenceExperiment

Bases: `_Archive`.

Decorators: `_dataclass(frozen=True)`.

- Field `electrical: _Experiment`; required declaration.
- Field `spectral_context: _Context`; required declaration.
- Field `illuminated_step_ids: tuple[str, ...]`; required declaration.
- Field `capture_efficiency: float`; required declaration.
- Field `transition_weights: tuple[float, float, float, float]`; required declaration.
- Field `illuminated_area_m2: float`; required declaration.
- `to_dict(self)`.
- `from_dict(cls, raw)`; `classmethod`.

### OpticalSequenceResult

Bases: `_Archive`.

Decorators: `_dataclass(frozen=True)`.

- Field `record_json: str`; required declaration.
- `to_dict(self)`.
- `summary(self)`; `property`.
- `final_state(self)`; `property`.
- `from_dict(cls, raw)`; `classmethod`.

- `run_optical_sequence(experiment)`
### MatchedOpticalSequenceResult

Bases: `_Archive`.

Decorators: `_dataclass(frozen=True)`.

- Field `record_json: str`; required declaration.
- `to_dict(self)`.
- `summary(self)`; `property`.
- `from_dict(cls, raw)`; `classmethod`.

- `run_matched_optical_sequence(experiment)`

## ncmemsim.multilevel_reporting

`ncmemsim/multilevel_reporting.py`

Explicit exports: `MultilevelReportCase`, `MultilevelReport`, `build_multilevel_report`, `write_multilevel_report`, `load_multilevel_report_bundle`

### MultilevelReportCase

Bases: `_Archive`.

Decorators: `_dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `kind: str`; required declaration.
- Field `source_json: str`; required declaration.
- Field `evidence: _Evidence`; required declaration.
- `from_result(cls, name, result, evidence)`; `classmethod`.
- `source(self)`; `property`.
- `source_hash(self)`; `property`.
- `to_dict(self)`.
- `from_dict(cls, raw)`; `classmethod`.

### MultilevelReport

Bases: `_Archive`.

Decorators: `_dataclass(frozen=True)`.

- Field `title: str`; required declaration.
- Field `cases: tuple[MultilevelReportCase, ...]`; required declaration.
- Field `evidence: _Evidence`; required declaration.
- `summary(self)`; `property`.
- `to_dict(self)`.
- `from_dict(cls, raw)`; `classmethod`.

- `build_multilevel_report(title, cases, evidence)`
- `write_multilevel_report(report, destination)`
- `load_multilevel_report_bundle(destination)`

## ncmemsim.multilevel_retention

`ncmemsim/multilevel_retention.py`

Explicit exports: `MultilevelRetentionPlan`, `MultilevelRetentionResult`, `run_multilevel_retention`, `analyze_multilevel_retention`

### MultilevelRetentionPlan

Bases: `_Archive`.

Decorators: `_dataclass(frozen=True)`.

- Field `prepared: _Prepared`; required declaration.
- Field `delays_s: tuple[float, ...]`; required declaration.
- Field `retention_voltage_V: float`; required declaration.
- Field `internal_dt_s: float`; required declaration.
- Field `evidence: _Evidence`; required declaration.
- Field `reference: _Reference | None`; default expression `None`.
- `to_dict(self)`.
- `from_dict(cls, raw)`; `classmethod`.

### MultilevelRetentionResult

Bases: `_Archive`.

Decorators: `_dataclass(frozen=True)`.

- Field `record_json: str`; required declaration.
- `to_dict(self)`.
- `summary(self)`; `property`.
- `from_dict(cls, raw)`; `classmethod`.

- `analyze_multilevel_retention(plan, probes)`
- `run_multilevel_retention(plan)`

## ncmemsim.multilevel_updates

`ncmemsim/multilevel_updates.py`

Explicit exports: `GradualUpdateAnalysis`, `PairedUpdateAnalysis`, `analyze_gradual_updates`, `analyze_paired_updates`

### GradualUpdateAnalysis

Bases: `_Archive`.

Decorators: `_dataclass(frozen=True)`.

- Field `record_json: str`; required declaration.
- `to_dict(self)`.
- `summary(self)`; `property`.
- `from_dict(cls, raw)`; `classmethod`.

- `analyze_gradual_updates(result, reference, *, expected_direction, minimum_excursion_V)`
### PairedUpdateAnalysis

Bases: `_Archive`.

Decorators: `_dataclass(frozen=True)`.

- Field `record_json: str`; required declaration.
- `to_dict(self)`.
- `summary(self)`; `property`.
- `from_dict(cls, raw)`; `classmethod`.

- `analyze_paired_updates(first, second)`

## ncmemsim.om2_numerics

`ncmemsim/om2_numerics.py`

Explicit exports: `OM2NumericalStudy`

- `specification()`
- `summarize(results, spec)`
- `restore_study(raw)`
### OM2NumericalStudy

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `record_json: str`; required declaration.
- `to_dict(self)`.
- `summary(self)`; `property`.
- `from_dict(cls, raw)`; `classmethod`.


## ncmemsim.om2_reporting

`ncmemsim/om2_reporting.py`

Explicit exports: `OM2NumericalReport`, `build_om2_numerical_report`, `write_om2_numerical_report`, `load_om2_numerical_report_bundle`

### OM2NumericalReport

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `title: str`; required declaration.
- Field `study: OM2NumericalStudy`; required declaration.
- `to_dict(self)`.
- `from_dict(cls, raw)`; `classmethod`.

- `build_om2_numerical_report(title, study)`
- `write_om2_numerical_report(report, destination)`
- `load_om2_numerical_report_bundle(destination)`

## ncmemsim.om2_sweep

`ncmemsim/om2_sweep.py`

Explicit exports: `OM2SweepProtocol`, `OM2SweepExperiment`, `OM2SweepPrediction`, `run_om2_sweep`

### OM2SweepProtocol

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `lower_voltage_V: float`; required declaration.
- Field `upper_voltage_V: float`; required declaration.
- Field `writing_time_s: float`; required declaration.
- Field `ascending_voltages_V: tuple[float, ...]`; required declaration.
- Field `descending_voltages_V: tuple[float, ...]`; required declaration.
- Field `point_dwell_s: float`; required declaration.
- Field `internal_dt_s: float`; required declaration.
- Field `reference_capacitance_F_m2: float`; required declaration.
- Field `sequence_evidence: str`; required declaration.
- `to_dict(self)`.
- `from_dict(cls, raw)`; `classmethod`.

### OM2SweepExperiment

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `device_photo: DevicePhotoExperiment`; required declaration.
- Field `protocol: OM2SweepProtocol`; required declaration.
- `to_dict(self)`.
- `from_dict(cls, raw)`; `classmethod`.

### OM2SweepPrediction

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `record_json: str`; required declaration.
- `to_dict(self)`.
- `summary(self)`; `property`.
- `from_dict(cls, raw)`; `classmethod`.

- `run_om2_sweep(experiment: OM2SweepExperiment)`

## ncmemsim.optics

`ncmemsim/optics.py`

No explicit export list; documented entry points need individual approval.

### LightSource

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `source_type: str`; required declaration.
- Field `power_density_W_m2: float`; required declaration.
- Field `enabled: bool`; default expression `True`.
- Field `spectrum_mode: str`; default expression `'compact'`.
- Field `temperature_K: float | None`; default expression `None`.
- Field `wavelength_nm: float | None`; default expression `None`.
- Field `wavelength_min_nm: float | None`; default expression `None`.
- Field `wavelength_max_nm: float | None`; default expression `None`.
- Field `metadata: dict[str, Any]`; default expression `field(default_factory=dict)`.
- `is_monochromatic(self) -> bool`; `property`.
- `photon_energy_J(self) -> float`; `property`.
- `photon_energy_eV(self) -> float`; `property`.
- `photon_flux_m2_s(self) -> float`; `property`.
- `incandescent(cls, power_density_W_m2: float, temperature_K: float=2800.0, wavelength_min_nm: float=350.0, wavelength_max_nm: float=2500.0, name: str='Incandescent lamp', spectrum_mode: str='compact') -> LightSource`; `classmethod`.
- `led(cls, wavelength_nm: float, power_density_W_m2: float, name: str | None=None) -> LightSource`; `classmethod`.
- `laser(cls, wavelength_nm: float, power_density_W_m2: float, name: str | None=None) -> LightSource`; `classmethod`.
- `to_dict(self) -> dict[str, Any]`.

### AbsorbedPhotonFlux

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `incident_flux_m2_s: float`; required declaration.
- Field `absorbed_flux_m2_s: float`; required declaration.
- Field `transmitted_flux_m2_s: float`; required declaration.
- Field `absorption_fraction: float`; required declaration.
- Field `transmission_fraction: float`; required declaration.
- Field `absorption_coefficient_m_inv: float`; required declaration.
- Field `thickness_m: float`; required declaration.
- `average_generation_rate_m3_s(self) -> float`; `property`.

- `beer_lambert_absorption_fraction(absorption_coefficient_m_inv: float, thickness_m: float) -> float`
- `absorbed_photon_flux(incident_flux_m2_s: float, absorption_coefficient_m_inv: float, thickness_m: float) -> AbsorbedPhotonFlux`
- `effective_nc_absorption_coefficient(nc_absorption_coefficient_m_inv: float, nc_volume_fraction: float) -> float`
- `floating_gate_absorbed_photon_flux(incident_flux_m2_s: float, nc_absorption_coefficient_m_inv: float, layer) -> AbsorbedPhotonFlux`
### FloatingGateOpticalResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `source_name: str`; required declaration.
- Field `wavelength_nm: float`; required declaration.
- Field `photon_energy_eV: float`; required declaration.
- Field `incident_power_density_W_m2: float`; required declaration.
- Field `incident_photon_flux_m2_s: float`; required declaration.
- Field `average_generation_rate_m3_s: float`; required declaration.
- Field `nc_absorption_coefficient_m_inv: float`; required declaration.
- Field `effective_absorption_coefficient_m_inv: float`; required declaration.
- Field `absorption_fraction: float`; required declaration.
- Field `absorbed_photon_flux_m2_s: float`; required declaration.
- Field `transmitted_photon_flux_m2_s: float`; required declaration.
- Field `alpha_direct_m_inv: float | None`; default expression `None`.
- Field `alpha_indirect_m_inv: float | None`; default expression `None`.
- Field `alpha_urbach_m_inv: float | None`; default expression `None`.
- Field `direct_gap_eV: float | None`; default expression `None`.
- Field `indirect_gap_eV: float | None`; default expression `None`.
- Field `provenance: Any`; default expression `None`.

- `evaluate_floating_gate_optical_absorption(source: LightSource, layer, optical_model: CompositeGeSnAbsorptionModel | None=None) -> FloatingGateOpticalResult`

## ncmemsim.paired_pulse_protocol

`ncmemsim/paired_pulse_protocol.py`

Explicit exports: `PairedPulseMemoryProtocol`, `PairedPulseMemoryResult`, `PulseBranchResult`, `run_paired_pulse_memory_protocol`

### PairedPulseMemoryProtocol

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `program_voltage_V: float`; required declaration.
- Field `program_time_s: float`; required declaration.
- Field `erase_voltage_V: float`; required declaration.
- Field `erase_time_s: float`; required declaration.
- Field `read_voltage_V: float`; default expression `0.0`.
- Field `pulse_internal_dt_s: float | None`; default expression `None`.
- `to_dict(self) -> dict[str, Any]`.
- `protocol_hash(self) -> str`.

### PulseBranchResult

Bases: none.

Decorators: `dataclass`.

- Field `role: PulseRole`; required declaration.
- Field `pulse_voltage_V: float`; required declaration.
- Field `pulse_time_s: float`; required declaration.
- Field `initial_state: DeviceState`; required declaration.
- Field `pulsed_state: DeviceState`; required declaration.
- Field `read_state: DeviceState`; required declaration.
- Field `delta_vfb_V: float`; required declaration.
- Field `delta_vfb_by_fg_V: np.ndarray`; required declaration.
- Field `qfg_C_m2: float`; required declaration.
- Field `qfg_by_fg_C_m2: np.ndarray`; required declaration.
- Field `mean_occupation: float`; required declaration.
- Field `mean_occupation_by_fg: np.ndarray`; required declaration.
- `to_dict(self) -> dict[str, Any]`.

### PairedPulseMemoryResult

Bases: none.

Decorators: `dataclass`.

- Field `protocol: PairedPulseMemoryProtocol`; required declaration.
- Field `reference_state: DeviceState`; required declaration.
- Field `program: PulseBranchResult`; required declaration.
- Field `erase: PulseBranchResult`; required declaration.
- `memory_window_V(self) -> float`; `property`.
- `memory_window_magnitude_V(self) -> float`; `property`.
- `to_dict(self) -> dict[str, Any]`.

- `run_paired_pulse_memory_protocol(simulator: Simulator, protocol: PairedPulseMemoryProtocol, *, reference_state: DeviceState | None=None) -> PairedPulseMemoryResult`

## ncmemsim.performance_contracts

`ncmemsim/performance_contracts.py`

Explicit exports: `PerformanceWorkload`, `MeasurementProtocol`, `PerformanceEnvironment`, `PerformanceTrial`, `EquivalenceRule`, `EquivalenceContract`, `compare_scientific_results`

### PerformanceWorkload

Bases: `_Owned`.

Constructor: `__init__(self, workload_id, workflow_kind, scientific_inputs, scope, dependency_kind, logical_item_count, notes)`.

- `scientific_inputs(self)`; `property`.
- `scientific_input_hash(self)`; `property`.
- `from_dict(cls, raw)`; `classmethod`.

### MeasurementProtocol

Bases: `_Owned`.

Constructor: `__init__(self, warmup_count=1, measured_count=5, instrumentation='none', isolation='fresh_state', max_trial_seconds=60.0, max_total_seconds=600.0)`.

- `from_dict(cls, raw)`; `classmethod`.

### PerformanceEnvironment

Bases: `_Owned`.

Constructor: `__init__(self, source_commit, source_dirty, source_package_version, distribution_version, imported_package_path, python_version, numpy_version, platform, cpu, logical_cpu_count, thread_settings, backend_id)`.

- `from_dict(cls, raw)`; `classmethod`.

### PerformanceTrial

Bases: `_Owned`.

Constructor: `__init__(self, workload, protocol, environment, phase, index, status, elapsed_seconds, result_hash=None, failure=None, memory_kind='not_measured', memory_bytes=None, memory_method=None)`.

- `from_dict(cls, raw)`; `classmethod`.

### EquivalenceRule

Bases: `_Owned`.

Constructor: `__init__(self, path, quantity, unit, atol, rtol)`.

- `from_dict(cls, raw)`; `classmethod`.

### EquivalenceContract

Bases: `_Owned`.

Constructor: `__init__(self, workload_hash, rules, exact_paths, reference_evidence)`.

- `from_dict(cls, raw)`; `classmethod`.

- `compare_scientific_results(contract, workload, reference, candidate)`

## ncmemsim.performance_execution

`ncmemsim/performance_execution.py`

Explicit exports: `capture_performance_environment`, `run_serial_campaign`

- `capture_performance_environment(source_commit, source_dirty)`
- `run_serial_campaign(workload, protocol, *, source_commit, source_dirty, reference=None, equivalence=None)`

## ncmemsim.performance_reporting

`ncmemsim/performance_reporting.py`

Explicit exports: `PerformanceCampaignArchive`, `PerformanceInteroperabilityReport`, `write_performance_interoperability_report`, `load_performance_interoperability_bundle`

### PerformanceCampaignArchive

Bases: `_Owned`.

Constructor: `__init__(self, campaign, evidence_kind, notes)`.

- `from_dict(cls, raw)`; `classmethod`.

### PerformanceInteroperabilityReport

Bases: `_Owned`.

Constructor: `__init__(self, title, campaigns, comparisons)`.

- `from_dict(cls, raw)`; `classmethod`.

- `write_performance_interoperability_report(report, destination)`
- `load_performance_interoperability_bundle(destination)`

## ncmemsim.performance_workloads

`ncmemsim/performance_workloads.py`

Explicit exports: `execute_performance_workload`

- `execute_performance_workload(workload, storage)`

## ncmemsim.photo

`ncmemsim/photo.py`

No explicit export list; documented entry points need individual approval.

- `nanocrystal_volume_m3(nc_diameter_nm: float) -> float`
- `nanocrystal_number_density_m3(nc_diameter_nm: float, nc_volume_fraction: float) -> float`
- `absorbed_photon_rate_per_nc_s(average_generation_rate_m3_s: float, nc_diameter_nm: float, nc_volume_fraction: float) -> float`
### PhotoTransitionConfig

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `photo_capture_efficiency: float`; default expression `0.001`.

- `photo_transition_rate_s(absorbed_photon_rate_per_nc_s: float, config: PhotoTransitionConfig | None=None) -> float`
### PhotoTransitionWeights

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `r01: float`; default expression `1.0`.
- Field `r12: float`; default expression `1.0`.
- Field `r10: float`; default expression `0.0`.
- Field `r21: float`; default expression `0.0`.

### PhotoTransitionRates

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `r01: np.ndarray`; required declaration.
- Field `r12: np.ndarray`; required declaration.
- Field `r21: np.ndarray`; required declaration.
- Field `r10: np.ndarray`; required declaration.

### PhotoTransitionEvaluation

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `rates: PhotoTransitionRates`; required declaration.
- Field `absorbed_photon_rate_per_nc_s: float`; required declaration.
- Field `base_photo_transition_rate_s: float`; required declaration.
- Field `photo_capture_efficiency: float`; required declaration.

- `evaluate_photo_transition_rates(optical_result, layer, config: PhotoTransitionConfig | None=None, weights: PhotoTransitionWeights | None=None) -> PhotoTransitionEvaluation`
- `photo_transition_rate_arrays(base_photo_rate_s: float, grid_size: int, weights: PhotoTransitionWeights | None=None) -> PhotoTransitionRates`
- `photo_transition_rates_from_optical_result(optical_result, layer, config: PhotoTransitionConfig | None=None, weights: PhotoTransitionWeights | None=None) -> PhotoTransitionRates`

## ncmemsim.photo_calibration

`ncmemsim/photo_calibration.py`

Explicit exports: `CalibratedPhotoCaptureEfficiency`, `DevicePhotoCalibrationResult`, `qualify_photo_capture_efficiency_fit`

### CalibratedPhotoCaptureEfficiency

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `parameter_name: str`; required declaration.
- Field `value: float`; required declaration.
- Field `source: str`; required declaration.
- Field `training_dataset_collection_hash: str`; required declaration.
- Field `validation_dataset_hash: str`; required declaration.
- Field `validation_protocol_hash: str`; required declaration.
- Field `qualification_hash: str`; required declaration.
- Field `status: str`; default expression `'CALIBRATED'`.
- `target(self) -> DeviceFitTarget`; `property`.
- `to_dict(self) -> dict[str, Any]`.

### DevicePhotoCalibrationResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `training_dataset_ids: tuple[str, ...]`; required declaration.
- Field `training_dataset_hashes: tuple[str, ...]`; required declaration.
- Field `training_dataset_collection_hash: str`; required declaration.
- Field `validation_dataset_id: str`; required declaration.
- Field `validation_dataset_hash: str`; required declaration.
- Field `validation_protocol: ElectroOpticalProgramTimeFitProtocol`; required declaration.
- Field `qualification: CalibrationQualification`; required declaration.
- Field `prediction: ElectroOpticalProgramTimePrediction`; required declaration.
- Field `calibrated_parameter: CalibratedPhotoCaptureEfficiency | None`; default expression `None`.
- Field `calibrated_photo_config: PhotoTransitionConfig | None`; default expression `None`.
- `calibrated(self) -> bool`; `property`.
- `scientific_status(self) -> str`; `property`.
- `failed_criteria(self) -> tuple[str, ...]`; `property`.
- `to_dict(self) -> dict[str, Any]`.

- `qualify_photo_capture_efficiency_fit(fit_result: DevicePhotoMultiConditionFitResult, validation_dataset: DeviceObservableDataset, validation_protocol: ElectroOpticalProgramTimeFitProtocol, *, criteria: CalibrationCriteria) -> DevicePhotoCalibrationResult`

## ncmemsim.photo_program_fit

`ncmemsim/photo_program_fit.py`

Explicit exports: `DevicePhotoMultiConditionFitResult`, `DevicePhotoProgramTimeFitResult`, `ElectroOpticalProgramTimeFitProtocol`, `ElectroOpticalProgramTimePrediction`, `fit_single_parameter_photo_capture_efficiency_multi_condition`, `fit_single_parameter_photo_capture_efficiency_vs_programming_time`, `predict_electro_optical_delta_vfb_vs_programming_time`

### ElectroOpticalProgramTimeFitProtocol

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `program_voltage_V: float`; required declaration.
- Field `light_source: LightSource`; required declaration.
- Field `photo_weights: PhotoTransitionWeights`; required declaration.
- Field `read_voltage_V: float`; default expression `0.0`.
- Field `program_internal_dt_s: float | None`; default expression `None`.
- Field `occupancy_integrator: str`; default expression `'explicit_euler'`.
- `pulse_protocol(self, programming_time_s: float) -> ElectroOpticalProgramPulseReadProtocol`.
- `to_dict(self) -> dict[str, Any]`.
- `protocol_hash(self) -> str`.

### ElectroOpticalProgramTimePrediction

Bases: none.

Decorators: `dataclass`.

- Field `programming_times_s: np.ndarray`; required declaration.
- Field `predicted_delta_vfb_V: np.ndarray`; required declaration.
- Field `pulse_results: tuple[ElectroOpticalProgramPulseReadResult, ...]`; required declaration.

- `predict_electro_optical_delta_vfb_vs_programming_time(simulator: Simulator, programming_times_s: Sequence[float] | np.ndarray, protocol: ElectroOpticalProgramTimeFitProtocol, *, photo_config: PhotoTransitionConfig, initial_state: DeviceState | None=None) -> ElectroOpticalProgramTimePrediction`
### DevicePhotoProgramTimeFitResult

Bases: none.

Decorators: `dataclass`.

- Field `dataset_id: str`; required declaration.
- Field `dataset_hash: str`; required declaration.
- Field `calibration_specification_hash: str`; required declaration.
- Field `protocol: ElectroOpticalProgramTimeFitProtocol`; required declaration.
- Field `numerical_result: DeterministicFitResult`; required declaration.
- Field `objective: ObjectiveEvaluation`; required declaration.
- Field `fitted_context: DeviceCalibrationContext`; required declaration.
- Field `prediction: ElectroOpticalProgramTimePrediction`; required declaration.
- `fitted_parameter_values(self) -> dict[str, float]`; `property`.
- `scientific_status(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.

- `fit_single_parameter_photo_capture_efficiency_vs_programming_time(dataset: DeviceObservableDataset, *, base_device: Device, base_physics: PhysicsModel, base_simulation_config: SimulationConfig, base_photo_config: PhotoTransitionConfig, calibration_spec: DeviceCalibrationSpec, protocol: ElectroOpticalProgramTimeFitProtocol, least_squares_config: LeastSquaresConfig | None=None) -> DevicePhotoProgramTimeFitResult`
### DevicePhotoMultiConditionFitResult

Bases: none.

Decorators: `dataclass`.

- Field `dataset_ids: tuple[str, ...]`; required declaration.
- Field `dataset_hashes: tuple[str, ...]`; required declaration.
- Field `protocols: tuple[ElectroOpticalProgramTimeFitProtocol, ...]`; required declaration.
- Field `calibration_specification_hash: str`; required declaration.
- Field `numerical_result: DeterministicFitResult`; required declaration.
- Field `uncertainty_diagnostics: FitUncertaintyDiagnostics`; required declaration.
- Field `objectives: tuple[ObjectiveEvaluation, ...]`; required declaration.
- Field `fitted_context: DeviceCalibrationContext`; required declaration.
- Field `predictions: tuple[ElectroOpticalProgramTimePrediction, ...]`; required declaration.
- `fitted_parameter_values(self) -> dict[str, float]`; `property`.
- `scientific_status(self) -> str`; `property`.
- `locally_identifiable(self) -> bool`; `property`.
- `parameter_standard_errors(self) -> dict[str, float] | None`; `property`.
- `condition_scaled_jacobian_l2_norms(self) -> tuple[float, ...]`; `property`.
- `n_conditions(self) -> int`; `property`.
- `n_observations(self) -> int`; `property`.
- `weighted(self) -> bool`; `property`.
- `joint_objective_residuals(self) -> np.ndarray`; `property`.
- `joint_raw_residuals_V(self) -> np.ndarray`; `property`.
- `joint_objective_sum_squares(self) -> float`; `property`.
- `joint_root_mean_square_error_V(self) -> float`; `property`.
- `to_dict(self) -> dict[str, Any]`.

- `fit_single_parameter_photo_capture_efficiency_multi_condition(datasets: Sequence[DeviceObservableDataset], protocols: Sequence[ElectroOpticalProgramTimeFitProtocol], *, base_device: Device, base_physics: PhysicsModel, base_simulation_config: SimulationConfig, base_photo_config: PhotoTransitionConfig, calibration_spec: DeviceCalibrationSpec, least_squares_config: LeastSquaresConfig | None=None) -> DevicePhotoMultiConditionFitResult`

## ncmemsim.physics

`ncmemsim/physics.py`

No explicit export list; documented entry points need individual approval.

### PhysicsModel

Bases: none.

Decorators: `dataclass`.

- Field `electrostatics: ElectrostaticsEngine`; required declaration.
- Field `tunneling: TunnelingEngine`; required declaration.
- Field `occupancy: OccupancyEngine`; required declaration.
- Field `transport: TransportEngine`; required declaration.
- `default(cls)`; `classmethod`.


## ncmemsim.plotting

`ncmemsim/plotting.py`

No explicit export list; documented entry points need individual approval.


## ncmemsim.program_fit

`ncmemsim/program_fit.py`

Explicit exports: `DeviceProgramTimeFitResult`, `ProgramTimeFitProtocol`, `ProgramTimePrediction`, `fit_single_parameter_delta_vfb_vs_programming_time`, `predict_delta_vfb_vs_programming_time`

### ProgramTimeFitProtocol

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `program_voltage_V: float`; required declaration.
- Field `read_voltage_V: float`; default expression `0.0`.
- Field `program_internal_dt_s: float | None`; default expression `None`.
- `pulse_protocol(self, programming_time_s: float) -> ProgramPulseReadProtocol`.
- `to_dict(self) -> dict[str, Any]`.
- `protocol_hash(self) -> str`.

### ProgramTimePrediction

Bases: none.

Decorators: `dataclass`.

- Field `programming_times_s: np.ndarray`; required declaration.
- Field `predicted_delta_vfb_V: np.ndarray`; required declaration.
- Field `pulse_results: tuple[ProgramPulseReadResult, ...]`; required declaration.

### DeviceProgramTimeFitResult

Bases: none.

Decorators: `dataclass`.

- Field `dataset_id: str`; required declaration.
- Field `dataset_hash: str`; required declaration.
- Field `calibration_specification_hash: str`; required declaration.
- Field `protocol: ProgramTimeFitProtocol`; required declaration.
- Field `numerical_result: DeterministicFitResult`; required declaration.
- Field `objective: ObjectiveEvaluation`; required declaration.
- Field `fitted_context: DeviceCalibrationContext`; required declaration.
- Field `prediction: ProgramTimePrediction`; required declaration.
- `fitted_parameter_values(self) -> dict[str, float]`; `property`.
- `scientific_status(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.

- `predict_delta_vfb_vs_programming_time(simulator: Simulator, programming_times_s: Sequence[float] | np.ndarray, protocol: ProgramTimeFitProtocol, *, initial_state: DeviceState | None=None) -> ProgramTimePrediction`
- `fit_single_parameter_delta_vfb_vs_programming_time(dataset: DeviceObservableDataset, *, base_device: Device, base_physics: PhysicsModel, base_simulation_config: SimulationConfig, calibration_spec: DeviceCalibrationSpec, protocol: ProgramTimeFitProtocol, least_squares_config: LeastSquaresConfig | None=None) -> DeviceProgramTimeFitResult`

## ncmemsim.program_protocol

`ncmemsim/program_protocol.py`

Explicit exports: `ProgramPulseReadProtocol`, `ProgramPulseReadResult`, `run_program_pulse_read`

### ProgramPulseReadProtocol

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `program_voltage_V: float`; required declaration.
- Field `programming_time_s: float`; required declaration.
- Field `read_voltage_V: float`; default expression `0.0`.
- Field `program_internal_dt_s: float | None`; default expression `None`.
- `to_dict(self) -> dict[str, Any]`.
- `protocol_hash(self) -> str`.

### ProgramPulseReadResult

Bases: none.

Decorators: `dataclass`.

- Field `protocol: ProgramPulseReadProtocol`; required declaration.
- Field `initial_state: DeviceState`; required declaration.
- Field `programmed_state: DeviceState`; required declaration.
- Field `read_state: DeviceState`; required declaration.
- Field `delta_vfb_V: float`; required declaration.
- Field `delta_vfb_by_fg_V: np.ndarray`; required declaration.
- Field `qfg_C_m2: float`; required declaration.
- Field `qfg_by_fg_C_m2: np.ndarray`; required declaration.
- Field `mean_occupation: float`; required declaration.
- Field `mean_occupation_by_fg: np.ndarray`; required declaration.
- `to_dict(self) -> dict[str, Any]`.

- `run_program_pulse_read(simulator: Simulator, protocol: ProgramPulseReadProtocol, *, initial_state: DeviceState | None=None) -> ProgramPulseReadResult`

## ncmemsim.pulse_memory_fit

`ncmemsim/pulse_memory_fit.py`

Explicit exports: `DevicePulseMemoryTimeFitResult`, `PULSE_BRANCH_SEMANTICS`, `PULSE_MEMORY_WINDOW_DEFINITION`, `PULSE_READ_SEMANTICS`, `PulseMemoryTimeFitProtocol`, `PulseMemoryTimePrediction`, `fit_single_parameter_pulse_memory_window_vs_programming_time`, `predict_pulse_memory_window_vs_programming_time`

### PulseMemoryTimeFitProtocol

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `program_voltage_V: float`; required declaration.
- Field `erase_voltage_V: float`; required declaration.
- Field `erase_time_s: float`; required declaration.
- Field `read_voltage_V: float`; default expression `0.0`.
- Field `pulse_internal_dt_s: float | None`; default expression `None`.
- `paired_protocol(self, programming_time_s: float) -> PairedPulseMemoryProtocol`.
- `to_dict(self) -> dict[str, Any]`.
- `protocol_hash(self) -> str`.

### PulseMemoryTimePrediction

Bases: none.

Decorators: `dataclass`.

- Field `programming_times_s: np.ndarray`; required declaration.
- Field `predicted_memory_window_V: np.ndarray`; required declaration.
- Field `pulse_results: tuple[PairedPulseMemoryResult, ...]`; required declaration.
- Field `reference_state_manifest: dict[str, Any]`; required declaration.
- `reference_state_hash(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.

### DevicePulseMemoryTimeFitResult

Bases: none.

Decorators: `dataclass`.

- Field `dataset_id: str`; required declaration.
- Field `dataset_hash: str`; required declaration.
- Field `calibration_specification_hash: str`; required declaration.
- Field `protocol: PulseMemoryTimeFitProtocol`; required declaration.
- Field `numerical_result: DeterministicFitResult`; required declaration.
- Field `objective: ObjectiveEvaluation`; required declaration.
- Field `fitted_context: DeviceCalibrationContext`; required declaration.
- Field `prediction: PulseMemoryTimePrediction`; required declaration.
- `fitted_parameter_values(self) -> dict[str, float]`; `property`.
- `scientific_status(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.

- `predict_pulse_memory_window_vs_programming_time(simulator: Simulator, programming_times_s: Sequence[float] | np.ndarray, protocol: PulseMemoryTimeFitProtocol, *, reference_state: DeviceState | None=None) -> PulseMemoryTimePrediction`
- `fit_single_parameter_pulse_memory_window_vs_programming_time(dataset: DeviceObservableDataset, *, base_device: Device, base_physics: PhysicsModel, base_simulation_config: SimulationConfig, calibration_spec: DeviceCalibrationSpec, protocol: PulseMemoryTimeFitProtocol, reference_state: DeviceState | None=None, least_squares_config: LeastSquaresConfig | None=None) -> DevicePulseMemoryTimeFitResult`

## ncmemsim.reference

`ncmemsim/reference.py`

No explicit export list; documented entry points need individual approval.

- `make_v53_reference_device(grid_points=31, nc_diameter_nm=3.0, active_fraction=0.22)`

## ncmemsim.reproducibility

`ncmemsim/reproducibility.py`

Explicit exports: `build_reproducibility_manifest`, `canonical_hash`, `git_commit`, `software_version`

- `software_version() -> str`
- `git_commit(cwd: str | Path | None=None) -> str | None`
- `build_reproducibility_manifest(device: Device, *, physics_model: str='PhaseD6', simulation_config: dict[str, Any] | None=None, random_seed: int | None=None, extra: dict[str, Any] | None=None) -> dict[str, Any]`

## ncmemsim.retention

`ncmemsim/retention.py`

No explicit export list; documented entry points need individual approval.

### RetentionConfig

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `gate_voltage_V: float`; default expression `0.0`.
- Field `total_time_s: float`; default expression `10000.0`.
- Field `initial_dt_s: float`; default expression `1e-09`.
- Field `maximum_dt_s: float`; default expression `1000.0`.
- Field `growth_factor: float`; default expression `2.0`.
- Field `output_points: int`; default expression `121`.
- Field `quasi_equilibrium_tolerance_C_m2_s: float`; default expression `1e-18`.
- Field `quasi_equilibrium_steps: int`; default expression `4`.
- Field `stop_at_quasi_equilibrium: bool`; default expression `False`.
- Field `occupancy_integrator: str`; default expression `'backward_euler'`.
- `validate(self) -> None`.

### RetentionResult

Bases: none.

Decorators: `dataclass`.

- Field `time_s: np.ndarray`; required declaration.
- Field `qfg_C_m2: np.ndarray`; required declaration.
- Field `qfg_by_fg_C_m2: np.ndarray`; required declaration.
- Field `mean_occupation_by_fg: np.ndarray`; required declaration.
- Field `delta_vfb_V: np.ndarray`; required declaration.
- Field `delta_vfb_by_fg_V: np.ndarray`; required declaration.
- Field `local_field_by_fg_V_m: np.ndarray`; required declaration.
- Field `local_potential_by_fg_V: np.ndarray`; required declaration.
- Field `inter_fg_flux_by_link_m2_s: np.ndarray`; required declaration.
- Field `transport_transmission_by_link: np.ndarray`; required declaration.
- Field `transport_link_ids: tuple[str, ...]`; required declaration.
- Field `charge_rate_C_m2_s: np.ndarray`; required declaration.
- Field `final_state: DeviceState`; required declaration.
- Field `quasi_equilibrium_reached: bool`; required declaration.
- Field `quasi_equilibrium_time_s: float | None`; required declaration.
- `total_charge_retention_fraction(self) -> np.ndarray`; `property`.
- `charge_loss_fraction(self) -> np.ndarray`; `property`.

### RetentionSolver

Bases: none.

Constructor: `__init__(self, simulator: 'Simulator', config: RetentionConfig | None=None)`.

- `run(self, initial_state: DeviceState | None=None) -> RetentionResult`.


## ncmemsim.retention_fit

`ncmemsim/retention_fit.py`

Explicit exports: `DeviceRetentionFractionFitResult`, `RETENTION_FRACTION_OBSERVABLE`, `RETENTION_INITIAL_STATE_SEMANTICS`, `RETENTION_INTERPOLATION_SEMANTICS`, `RETENTION_TRAJECTORY_SEMANTICS`, `RetentionFitProtocol`, `RetentionFractionPrediction`, `fit_single_parameter_retention_fraction`, `predict_retention_fraction`

### RetentionFitProtocol

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `retention_config: RetentionConfig`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `protocol_hash(self) -> str`.

### RetentionFractionPrediction

Bases: none.

Decorators: `dataclass`.

- Field `time_s: np.ndarray`; required declaration.
- Field `predicted_retention_fraction: np.ndarray`; required declaration.
- Field `retention_result: RetentionResult`; required declaration.
- Field `initial_state_manifest: dict[str, Any]`; required declaration.
- `initial_state_hash(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.

### DeviceRetentionFractionFitResult

Bases: none.

Decorators: `dataclass`.

- Field `dataset_id: str`; required declaration.
- Field `dataset_hash: str`; required declaration.
- Field `calibration_specification_hash: str`; required declaration.
- Field `protocol: RetentionFitProtocol`; required declaration.
- Field `numerical_result: DeterministicFitResult`; required declaration.
- Field `device_objective: DeviceObjectiveEvaluation`; required declaration.
- Field `fitted_context: DeviceCalibrationContext`; required declaration.
- Field `prediction: RetentionFractionPrediction`; required declaration.
- `objective(self) -> ObjectiveEvaluation`; `property`.
- `fitted_parameter_values(self) -> dict[str, float]`; `property`.
- `scientific_status(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.

- `predict_retention_fraction(simulator: Simulator, protocol: RetentionFitProtocol, *, initial_state: DeviceState) -> RetentionFractionPrediction`
- `fit_single_parameter_retention_fraction(dataset: DeviceObservableDataset, *, base_device: Device, base_physics: PhysicsModel, base_simulation_config: SimulationConfig, calibration_spec: DeviceCalibrationSpec, protocol: RetentionFitProtocol, initial_state: DeviceState, least_squares_config: LeastSquaresConfig | None=None) -> DeviceRetentionFractionFitResult`

## ncmemsim.simulator

`ncmemsim/simulator.py`

No explicit export list; documented entry points need individual approval.

### SimulationConfig

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `dwell_time_s: float`; default expression `0.005`.
- Field `internal_dt_s: float`; default expression `1e-05`.
- Field `qfix_C_m2: float`; default expression `0.0`.
- Field `qit_C_m2: float`; default expression `0.0`.

### SweepResult

Bases: none.

Decorators: `dataclass`.

- Field `voltages_V: np.ndarray`; required declaration.
- Field `capacitance_F_m2: np.ndarray`; required declaration.
- Field `qfg_C_m2: np.ndarray`; required declaration.
- Field `vfb_V: np.ndarray`; required declaration.
- Field `veff_V: np.ndarray`; required declaration.
- Field `mean_occupation: np.ndarray`; required declaration.
- Field `field_mean_V_m: np.ndarray`; required declaration.
- Field `tprog_mean: np.ndarray`; required declaration.
- Field `terase_mean: np.ndarray`; required declaration.
- Field `final_state: DeviceState`; required declaration.
- Field `qfg_by_fg_C_m2: np.ndarray | None`; default expression `None`.
- Field `mean_occupation_by_fg: np.ndarray | None`; default expression `None`.
- Field `field_mean_by_fg_V_m: np.ndarray | None`; default expression `None`.
- Field `tprog_mean_by_fg: np.ndarray | None`; default expression `None`.
- Field `terase_mean_by_fg: np.ndarray | None`; default expression `None`.
- Field `delta_vfb_V: np.ndarray | None`; default expression `None`.
- Field `delta_vfb_by_fg_V: np.ndarray | None`; default expression `None`.
- Field `coupling_sensitivity_factors: np.ndarray | None`; default expression `None`.
- Field `coupling_coefficients_m2_F: np.ndarray | None`; default expression `None`.
- Field `electrostatic_local_field_by_fg_V_m: np.ndarray | None`; default expression `None`.
- Field `electrostatic_local_potential_by_fg_V: np.ndarray | None`; default expression `None`.
- Field `field_profiles: list | None`; default expression `None`.
- Field `inter_fg_flux_by_link_m2_s: np.ndarray | None`; default expression `None`.
- Field `transport_transmission_by_link: np.ndarray | None`; default expression `None`.
- Field `transport_link_ids: tuple[str, ...] | None`; default expression `None`.
- Field `optical_absorption_fraction: np.ndarray | None`; default expression `None`.
- Field `absorbed_photon_flux_m2_s: np.ndarray | None`; default expression `None`.
- Field `photo_transition_rate_s: np.ndarray | None`; default expression `None`.
- Field `optical_absorption_fraction_by_fg: np.ndarray | None`; default expression `None`.
- Field `absorbed_photon_flux_by_fg_m2_s: np.ndarray | None`; default expression `None`.
- Field `absorbed_photon_rate_per_nc_by_fg_s: np.ndarray | None`; default expression `None`.
- Field `photo_transition_rate_by_fg_s: np.ndarray | None`; default expression `None`.
- Field `optical_alpha_nc_by_fg_m_inv: np.ndarray | None`; default expression `None`.
- Field `optical_alpha_eff_by_fg_m_inv: np.ndarray | None`; default expression `None`.

### CVResult

Bases: none.

Decorators: `dataclass`.

- Field `forward: SweepResult`; required declaration.
- Field `backward: SweepResult`; required declaration.
- Field `memory_window_V: float`; required declaration.
- Field `vmid_forward_V: float`; required declaration.
- Field `vmid_backward_V: float`; required declaration.

### Simulator

Bases: none.

Constructor: `__init__(self, device, physics: PhysicsModel | None=None, config: SimulationConfig | None=None)`.

- `relax_voltage(self, state: DeviceState, gate_voltage_V: float, dwell_time_s: float | None=None, internal_dt_s: float | None=None, light_source: LightSource | None=None, photo_config: PhotoTransitionConfig | None=None, photo_weights: PhotoTransitionWeights | None=None, occupancy_integrator: str='explicit_euler')`.
- `run_sweep(self, voltages_V, state: DeviceState | None=None, light_source: LightSource | None=None, photo_config: PhotoTransitionConfig | None=None, photo_weights: PhotoTransitionWeights | None=None)`.
- `simulate_retention(self, state: DeviceState | None=None, config=None)`.
- `voltage_at_capacitance(voltage, capacitance, reference)`; `staticmethod`.
- `simulate_cv(self, vmin_V=-3.0, vmax_V=3.0, points=241, light_source: LightSource | None=None, photo_config: PhotoTransitionConfig | None=None, photo_weights: PhotoTransitionWeights | None=None)`.


## ncmemsim.spectral_absorption

`ncmemsim/spectral_absorption.py`

Explicit exports: `SpectralAbsorptionProfile`, `SpectralAbsorptionResult`, `evaluate_spectral_absorption`, `evaluate_floating_gate_spectrum`

### SpectralAbsorptionProfile

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `layer_name: str`; required declaration.
- Field `wavelength_nm: tuple[float, ...]`; required declaration.
- Field `effective_alpha_m_inv: tuple[float, ...]`; required declaration.
- Field `thickness_m: float`; required declaration.
- Field `wavelength_min_nm: float`; required declaration.
- Field `wavelength_max_nm: float`; required declaration.
- Field `evidence: SpectralEvidence`; required declaration.
- Field `node_details_json: tuple[str, ...]`; default expression `()`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

### SpectralAbsorptionResult

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `source: TabulatedSpectrum | DiscreteLineSpectrum`; required declaration.
- Field `profile: SpectralAbsorptionProfile`; required declaration.
- `summary(self)`; `property`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

- `evaluate_spectral_absorption(source, profile)`
- `evaluate_floating_gate_spectrum(source, layer, *, optical_model, model_identity: str, wavelength_min_nm: float, wavelength_max_nm: float, evidence: SpectralEvidence)`

## ncmemsim.spectral_context

`ncmemsim/spectral_context.py`

Explicit exports: `SpectralSimulationContext`, `SpectralSimulator`, `SpectralPulseProtocol`, `build_spectral_simulation_context`, `run_spectral_program_pulse_read`

### SpectralSimulationContext

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `resolution: ResolvedThermalContext`; required declaration.
- Field `optical_result: SpectralStackResult`; required declaration.
- `create_simulator(self)`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

### SpectralSimulator

Bases: `ThermalSimulator`.

Constructor: `__init__(self, context: SpectralSimulationContext)`.

- `relax_voltage(self, state, gate_voltage_V, dwell_time_s=None, internal_dt_s=None, light_source=None, photo_config=None, photo_weights=None, occupancy_integrator='explicit_euler')`.

- `build_spectral_simulation_context(resolution, source, *, direction: str, passive_layers: tuple, wavelength_min_nm: float, wavelength_max_nm: float, evidence)`
### SpectralPulseProtocol

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `electrical_protocol: ProgramPulseReadProtocol`; required declaration.
- Field `photo_weights: PhotoTransitionWeights`; required declaration.
- Field `occupancy_integrator: str`; default expression `'backward_euler'`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

- `run_spectral_program_pulse_read(context: SpectralSimulationContext, protocol: SpectralPulseProtocol, *, photo_config: PhotoTransitionConfig, initial_state: DeviceState | None=None)`

## ncmemsim.spectral_reporting

`ncmemsim/spectral_reporting.py`

Explicit exports: `SpectralRunEvidence`, `build_spectral_run_evidence`, `SpectralReportStudy`, `SpectralReport`, `build_spectral_report`, `write_spectral_report`, `load_spectral_report_bundle`

### SpectralRunEvidence

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `record_json: str`; required declaration.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

- `build_spectral_run_evidence(run: dict, *, runtime: dict | None=None)`
### SpectralReportStudy

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `kind: str`; required declaration.
- Field `source_json: str`; required declaration.
- `summary(self)`; `property`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

### SpectralReport

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `studies: tuple[SpectralReportStudy, ...]`; required declaration.
- Field `limitations: tuple[str, ...]`; required declaration.
- Field `evidence_json: str`; default expression `'{}'`.
- `summary(self)`; `property`.
- `to_dict(self)`.
- `report_hash(self)`; `property`.
- `from_dict(cls, data)`; `classmethod`.

- `build_spectral_report(name, studies, *, limitations, evidence=None)`
- `write_spectral_report(report, destination)`
- `load_spectral_report_bundle(destination)`

## ncmemsim.spectral_sources

`ncmemsim/spectral_sources.py`

Explicit exports: `SpectralEvidence`, `TabulatedSpectrum`, `DiscreteLineSpectrum`

### SpectralEvidence

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `source: str`; required declaration.
- Field `locator: str`; required declaration.
- Field `status: str`; required declaration.
- Field `original_units: str`; required declaration.
- Field `transformations: tuple[str, ...]`; required declaration.
- Field `resolution: str`; required declaration.
- Field `uncertainty: str`; required declaration.
- Field `notes: str`; required declaration.
- Field `source_sha256: str | None`; default expression `None`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

### TabulatedSpectrum

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `wavelength_nm: tuple[float, ...]`; required declaration.
- Field `values: tuple[float, ...]`; required declaration.
- Field `evidence: SpectralEvidence`; required declaration.
- Field `input_kind: str`; default expression `'absolute_irradiance'`.
- Field `target_irradiance_W_m2: float | None`; default expression `None`.
- Field `enabled: bool`; default expression `True`.
- `shape_integral(self)`; `property`.
- `normalization_factor(self)`; `property`.
- `irradiance_density_W_m2_nm(self)`; `property`.
- `in_band_irradiance_W_m2(self)`; `property`.
- `photon_flux_m2_s(self)`; `property`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

### DiscreteLineSpectrum

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `wavelength_nm: tuple[float, ...]`; required declaration.
- Field `line_irradiance_W_m2: tuple[float, ...]`; required declaration.
- Field `evidence: SpectralEvidence`; required declaration.
- Field `enabled: bool`; default expression `True`.
- `in_band_irradiance_W_m2(self)`; `property`.
- `photon_flux_m2_s(self)`; `property`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.


## ncmemsim.spectral_stack

`ncmemsim/spectral_stack.py`

Explicit exports: `SpectralStackLayer`, `SpectralStackPath`, `SpectralStackResult`, `bind_spectral_stack_path`, `evaluate_spectral_stack`

### SpectralStackLayer

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `profile: SpectralAbsorptionProfile`; required declaration.
- Field `role: str`; required declaration.
- Field `treatment: str`; default expression `'absorbing'`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

### SpectralStackPath

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `layers: tuple[SpectralStackLayer, ...]`; required declaration.
- Field `direction: str`; required declaration.
- Field `evidence: SpectralEvidence`; required declaration.
- Field `device_snapshot_json: str | None`; default expression `None`.
- `traversal(self)`; `property`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

- `bind_spectral_stack_path(device, layers, *, direction: str, evidence: SpectralEvidence)`
### SpectralStackResult

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `source: TabulatedSpectrum | DiscreteLineSpectrum`; required declaration.
- Field `path: SpectralStackPath`; required declaration.
- `projection(self)`; `property`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

- `evaluate_spectral_stack(source, path)`

## ncmemsim.state

`ncmemsim/state.py`

No explicit export list; documented entry points need individual approval.

### FloatingGateState

Bases: none.

Decorators: `dataclass`.

- Field `P0: np.ndarray`; required declaration.
- Field `P1: np.ndarray`; required declaration.
- Field `P2: np.ndarray`; required declaration.
- Field `fg_id: int | None`; default expression `None`.
- Field `layer_name: str | None`; default expression `None`.
- Field `z_center_nm: float | None`; default expression `None`.
- Field `local_field_V_m: float | None`; default expression `None`.
- Field `local_potential_V: float | None`; default expression `None`.
- Field `metadata: dict[str, Any]`; default expression `field(default_factory=dict)`.
- `empty(cls, grid_points: int, *, fg_id: int | None=None, layer_name: str | None=None, z_center_nm: float | None=None) -> 'FloatingGateState'`; `classmethod`.
- `copy(self) -> 'FloatingGateState'`.
- `validate(self, atol: float=1e-12) -> None`.
- `occupation(self) -> np.ndarray`; `property`.
- `mean_normalized_occupation(self) -> float`; `property`.

### DeviceState

Bases: none.

Decorators: `dataclass`.

- Field `floating_gates: list[FloatingGateState]`; required declaration.
- Field `time_s: float`; default expression `0.0`.
- Field `metadata: dict[str, Any]`; default expression `field(default_factory=dict)`.
- `empty_for_device(cls, device) -> 'DeviceState'`; `classmethod`.
- `copy(self) -> 'DeviceState'`.
- `validate(self, device=None) -> None`.
- `for_layer(self, layer_name: str) -> FloatingGateState`.
- `mean_normalized_occupations(self) -> np.ndarray`; `property`.


## ncmemsim.structural_optical_context

`ncmemsim/structural_optical_context.py`

Explicit exports: `StructuralOpticalBinding`, `StructuralOpticalContext`, `StructuralSpectralContext`, `StructuralSpectralSimulator`, `build_structural_spectral_context`, `run_structural_spectral_program_pulse_read`

### StructuralOpticalBinding

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `layer_name: str`; required declaration.
- Field `strain_profiles: tuple[HydrostaticStrainGapShiftProfile, ...]`; required declaration.
- Field `confinement_profiles: tuple[SphericalConfinementProfile, ...]`; required declaration.
- Field `trace_strain: float`; required declaration.
- Field `enabled: bool`; default expression `True`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

### StructuralOpticalContext

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `thermal_resolution: ResolvedThermalContext`; required declaration.
- Field `bindings: tuple[StructuralOpticalBinding, ...]`; required declaration.
- `projection(self)`; `property`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.
- `optical_model(self, layer_name)`.

### StructuralSpectralContext

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `structural_context: StructuralOpticalContext`; required declaration.
- Field `spectral_context: SpectralSimulationContext`; required declaration.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.
- `create_simulator(self)`.

### StructuralSpectralSimulator

Bases: `SpectralSimulator`.

Constructor: `__init__(self, context: StructuralSpectralContext)`.

- `relax_voltage(self, state, gate_voltage_V, dwell_time_s=None, internal_dt_s=None, light_source=None, photo_config=None, photo_weights=None, occupancy_integrator='explicit_euler')`.

- `build_structural_spectral_context(context, source, *, direction: str, passive_layers: tuple, wavelength_min_nm: float, wavelength_max_nm: float, evidence)`
- `run_structural_spectral_program_pulse_read(context: StructuralSpectralContext, protocol, *, photo_config, initial_state=None)`

## ncmemsim.structural_reporting

`ncmemsim/structural_reporting.py`

Explicit exports: `StructuralRunEvidence`, `build_structural_run_evidence`, `StructuralReportStudy`, `StructuralReport`, `build_structural_report`, `write_structural_report`, `load_structural_report_bundle`

### StructuralRunEvidence

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `record_json: str`; required declaration.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

- `build_structural_run_evidence(run: dict, *, runtime: dict | None=None)`
### StructuralReportStudy

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `kind: str`; required declaration.
- Field `source_json: str`; required declaration.
- `summary(self)`; `property`.
- `to_dict(self)`.
- `from_dict(cls, data)`; `classmethod`.

### StructuralReport

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `studies: tuple[StructuralReportStudy, ...]`; required declaration.
- Field `limitations: tuple[str, ...]`; required declaration.
- Field `evidence_json: str`; default expression `'{}'`.
- `summary(self)`; `property`.
- `to_dict(self)`.
- `report_hash(self)`; `property`.
- `from_dict(cls, data)`; `classmethod`.

- `build_structural_report(name, studies, *, limitations, evidence=None)`
- `write_structural_report(report, destination)`
- `load_structural_report_bundle(destination)`

## ncmemsim.temperature_context

`ncmemsim/temperature_context.py`

Explicit exports: `SemiconductorThermalMode`, `OpticalThermalMode`, `OpticalThermalBinding`, `ThermalContext`, `ResolvedThermalContext`, `ThermalSimulator`

### SemiconductorThermalMode

Bases: `str`, `Enum`.

- Assignment `LEGACY = 'legacy'`.
- Assignment `GAP_ONLY = 'gap_only'`.
- Assignment `DENSITY_ONLY = 'density_only'`.
- Assignment `COUPLED = 'coupled'`.

### OpticalThermalMode

Bases: `str`, `Enum`.

- Assignment `LEGACY = 'legacy'`.
- Assignment `GAPS_ONLY = 'gaps_only'`.
- Assignment `PHONONS_ONLY = 'phonons_only'`.
- Assignment `COUPLED = 'coupled'`.

### OpticalThermalBinding

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `layer_name: str`; required declaration.
- Field `mode: OpticalThermalMode`; required declaration.
- Field `gamma_profile: AnchoredVarshniProfile | None`; default expression `None`.
- Field `l_profile: AnchoredVarshniProfile | None`; default expression `None`.
- Field `optical_parameters: GeSnOpticalParameterSet`; default expression `field(default_factory=GeSnOpticalParameterSet)`.
- Field `absorption_parameters: GeSnAbsorptionParameterSet`; default expression `field(default_factory=GeSnAbsorptionParameterSet)`.
- `to_dict(self) -> dict`.
- `from_dict(cls, data: dict) -> OpticalThermalBinding`; `classmethod`.

### ThermalContext

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `nominal_device_json: str`; required declaration.
- Field `nominal_physics_json: str`; required declaration.
- Field `simulation_config_json: str`; required declaration.
- Field `enabled: bool`; default expression `False`.
- Field `semiconductor_mode: SemiconductorThermalMode`; default expression `SemiconductorThermalMode.LEGACY`.
- Field `substrate_gap: AnchoredVarshniProfile | None`; default expression `None`.
- Field `intrinsic_density: IntrinsicDensityProfile | None`; default expression `None`.
- Field `optical_bindings: tuple[OpticalThermalBinding, ...]`; default expression `()`.
- `from_nominal(cls, device: Device, physics: PhysicsModel | None=None, config: SimulationConfig | None=None, *, enabled: bool=False, semiconductor_mode: SemiconductorThermalMode=SemiconductorThermalMode.LEGACY, substrate_gap: AnchoredVarshniProfile | None=None, intrinsic_density: IntrinsicDensityProfile | None=None, optical_bindings: tuple[OpticalThermalBinding, ...]=()) -> ThermalContext`; `classmethod`.
- `nominal_hash(self) -> str`; `property`.
- `resolve(self, *, temperature_K: float | None=None) -> ResolvedThermalContext`.
- `to_dict(self) -> dict`.
- `from_dict(cls, data: dict) -> ThermalContext`; `classmethod`.

### ResolvedThermalContext

Bases: `_Archive`.

Decorators: `dataclass(frozen=True)`.

- Field `context: ThermalContext`; required declaration.
- Field `temperature_K: float`; required declaration.
- `device(self) -> Device`; `property`.
- `physics(self) -> PhysicsModel`; `property`.
- `simulation_config(self) -> SimulationConfig`; `property`.
- `create_simulator(self) -> ThermalSimulator`.
- `optical_model(self, layer_name: str)`.
- `to_dict(self) -> dict`.
- `from_dict(cls, data: dict) -> ResolvedThermalContext`; `classmethod`.

### ThermalSimulator

Bases: `Simulator`.

Constructor: `__init__(self, resolution: ResolvedThermalContext)`.

- `relax_voltage(self, state, gate_voltage_V, dwell_time_s=None, internal_dt_s=None, light_source=None, photo_config=None, photo_weights=None, occupancy_integrator='explicit_euler')`.


## ncmemsim.thermal_dtco

`ncmemsim/thermal_dtco.py`

Explicit exports: `ThermalCandidateError`, `ThermalDomainError`, `ThermalCandidateResolution`, `ThermalModelSimulator`, `resolve_thermal_candidate`

### ThermalCandidateError

Bases: `ValueError`.


### ThermalDomainError

Bases: `ThermalCandidateError`.


### ThermalCandidateResolution

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `thermal: ResolvedThermalContext`; required declaration.
- Field `model_context: TransportModelContext | None`; default expression `None`.
- `candidate_hash(self) -> str`; `property`.
- `to_dict(self) -> dict`.
- `to_json(self) -> str`.
- `from_dict(cls, data: dict) -> ThermalCandidateResolution`; `classmethod`.
- `from_json(cls, text: str) -> ThermalCandidateResolution`; `classmethod`.
- `create_simulator(self) -> ThermalSimulator`.

### ThermalModelSimulator

Bases: `ThermalSimulator`.

Constructor: `__init__(self, candidate: ThermalCandidateResolution)`.


- `resolve_thermal_candidate(template: ThermalContext, device: Device, *, model_context: TransportModelContext | None=None) -> ThermalCandidateResolution`

## ncmemsim.thermal_reporting

`ncmemsim/thermal_reporting.py`

Explicit exports: `ThermalRunEvidence`, `build_thermal_run_evidence`, `ThermalReportStudy`, `ThermalReport`, `build_thermal_report`, `write_thermal_report`, `load_thermal_report_bundle`

### ThermalRunEvidence

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `record_json: str`; required declaration.
- `to_dict(self) -> dict`.
- `source_hash(self) -> str`; `property`.
- `to_json(self) -> str`.
- `from_dict(cls, raw: dict) -> ThermalRunEvidence`; `classmethod`.
- `from_json(cls, text: str) -> ThermalRunEvidence`; `classmethod`.

- `build_thermal_run_evidence(template: ThermalContext, device: Device, *, workflow: dict, observations: dict | None=None, failure: dict | None=None, model_context: TransportModelContext | None=None, initial_state: DeviceState | None=None, runtime: dict | None=None) -> ThermalRunEvidence`
### ThermalReportStudy

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `kind: str`; required declaration.
- Field `source_json: str`; required declaration.
- `to_dict(self) -> dict`.
- `from_dict(cls, raw: dict) -> ThermalReportStudy`; `classmethod`.

### ThermalReport

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `studies: tuple[ThermalReportStudy, ...]`; required declaration.
- Field `limitations: tuple[str, ...]`; required declaration.
- Field `evidence_json: str`; default expression `'{}'`.
- `to_dict(self) -> dict`.
- `report_hash(self) -> str`; `property`.
- `to_json(self) -> str`.
- `from_dict(cls, raw: dict) -> ThermalReport`; `classmethod`.
- `from_json(cls, text: str) -> ThermalReport`; `classmethod`.

- `build_thermal_report(name: str, studies, *, limitations, evidence=None) -> ThermalReport`
- `write_thermal_report(report: ThermalReport, destination: str | Path) -> Path`
- `load_thermal_report_bundle(destination: str | Path) -> ThermalReport`

## ncmemsim.transport

`ncmemsim/transport/__init__.py`

Explicit exports: `base`, `NodeKind`, `TransportNode`, `link`, `TunnelLink`, `network`, `TunnelNetwork`, `rates`, `LinkTransportResult`, `TransportStepResult`, `engine`, `TransportConfig`, `TransportEngine`, `TrapAssistedModel`, `TrapAssistedTransportSpec`, `TrapCarrier`, `TrapEnergyReference`, `TrapParameterStatus`, `TrapSpecies`, `TATBarrierProfile`, `TATRateBatch`, `TATRateComponent`, `TATRateEvaluation`, `TATRateStatus`, `build_tat_barrier_profile`, `evaluate_tat_species`, `evaluate_trap_assisted_transport`, `evaluate_trap_assisted_transport_array`, `linear_wkb_transmission`, `BarrierCorrectionStatus`, `BarrierHeightCorrection`, `CorrectedTATBarrierProfile`, `CorrectedTATRateComponent`, `CorrectedTATRateEvaluation`, `ImageForceBarrierSpec`, `apply_image_force_barrier_correction`, `build_corrected_tat_barrier_profile`, `evaluate_tat_species_with_barrier_correction`, `evaluate_trap_assisted_transport_with_barrier_correction`, `image_force_barrier_lowering_J`, `AdvancedTransportEngine`, `AdvancedTransportSpec`, `IntegratedLinkTransportResult`, `IntegratedTransportStepResult`, `MechanismContribution`, `MechanismEvaluationStatus`, `MechanismFailure`, `TATLinkAttachment`, `TransportMechanism`, `TransportIdentifiabilityStatus`, `TransportSensitivityEntry`, `TransportSensitivityParameter`, `TransportSensitivityResult`, `analyze_tat_local_sensitivity`, `AdvancedTransportReport`, `build_advanced_transport_report`, `write_advanced_transport_report`


## ncmemsim.transport.barrier_corrections

`ncmemsim/transport/barrier_corrections.py`

Explicit exports: `BarrierCorrectionStatus`, `ImageForceBarrierSpec`, `BarrierHeightCorrection`, `CorrectedTATBarrierProfile`, `CorrectedTATRateComponent`, `CorrectedTATRateEvaluation`, `image_force_barrier_lowering_J`, `apply_image_force_barrier_correction`, `build_corrected_tat_barrier_profile`, `evaluate_tat_species_with_barrier_correction`, `evaluate_trap_assisted_transport_with_barrier_correction`

### BarrierCorrectionStatus

Bases: `str`, `Enum`.

- Assignment `DISABLED = 'disabled'`.
- Assignment `ZERO_FIELD = 'zero_field'`.
- Assignment `APPLIED = 'applied'`.
- Assignment `BARRIER_SUPPRESSED = 'barrier_suppressed'`.

### ImageForceBarrierSpec

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `enabled: bool`; default expression `False`.
- Field `relative_permittivity: float`; default expression `1.0`.
- Field `parameter_status: TrapParameterStatus`; default expression `TrapParameterStatus.ASSUMED`.
- Field `source: str`; default expression `''`.
- Field `applicability: str`; default expression `''`.
- `to_dict(self) -> dict[str, Any]`.
- `configuration_hash(self) -> str`; `property`.

### BarrierHeightCorrection

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `unmodified_barrier_J: float`; required declaration.
- Field `lowering_J: float`; required declaration.
- Field `corrected_barrier_J: float`; required declaration.
- Field `status: BarrierCorrectionStatus`; required declaration.
- `to_dict(self) -> dict[str, Any]`.

### CorrectedTATBarrierProfile

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `unmodified_profile: TATBarrierProfile`; required declaration.
- Field `correction_configuration_hash: str`; required declaration.
- Field `source_interface: BarrierHeightCorrection`; required declaration.
- Field `destination_interface: BarrierHeightCorrection`; required declaration.
- `corrected_profile(self) -> TATBarrierProfile`; `property`.
- `to_dict(self) -> dict[str, Any]`.

### CorrectedTATRateComponent

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `species_name: str`; required declaration.
- Field `species_hash: str`; required declaration.
- Field `barrier_diagnostics: CorrectedTATBarrierProfile`; required declaration.
- Field `entry_wkb_exponent: float`; required declaration.
- Field `exit_wkb_exponent: float`; required declaration.
- Field `entry_transmission: float`; required declaration.
- Field `exit_transmission: float`; required declaration.
- Field `entry_rate_Hz: float`; required declaration.
- Field `exit_rate_Hz: float`; required declaration.
- Field `active_probability: float`; required declaration.
- Field `rate_Hz: float`; required declaration.
- Field `status: TATRateStatus`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `result_hash(self) -> str`; `property`.

### CorrectedTATRateEvaluation

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `enabled: bool`; required declaration.
- Field `tat_configuration_hash: str`; required declaration.
- Field `correction_configuration_hash: str`; required declaration.
- Field `components: tuple[CorrectedTATRateComponent, ...]`; required declaration.
- Field `total_rate_Hz: float`; required declaration.
- Field `status: TATRateStatus`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `result_hash(self) -> str`; `property`.

- `image_force_barrier_lowering_J(electric_field_V_m: float, relative_permittivity: float) -> float`
- `apply_image_force_barrier_correction(unmodified_barrier_J: float, *, electric_field_V_m: float, specification: ImageForceBarrierSpec) -> BarrierHeightCorrection`
- `build_corrected_tat_barrier_profile(species: TrapSpecies, correction: ImageForceBarrierSpec, *, link_length_m: float, electric_field_V_m: float, effective_mass_m0: float) -> CorrectedTATBarrierProfile`
- `evaluate_tat_species_with_barrier_correction(species: TrapSpecies, correction: ImageForceBarrierSpec, *, link_length_m: float, electric_field_V_m: float, effective_mass_m0: float) -> CorrectedTATRateComponent`
- `evaluate_trap_assisted_transport_with_barrier_correction(specification: TrapAssistedTransportSpec, correction: ImageForceBarrierSpec, *, link_length_m: float, electric_field_V_m: float, effective_mass_m0: float) -> CorrectedTATRateEvaluation`

## ncmemsim.transport.base

`ncmemsim/transport/base.py`

No explicit export list; documented entry points need individual approval.

### NodeKind

Bases: `str`, `Enum`.

- Assignment `SUBSTRATE = 'substrate'`.
- Assignment `FLOATING_GATE = 'floating_gate'`.
- Assignment `GATE = 'gate'`.

### TransportNode

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `node_id: str`; required declaration.
- Field `kind: NodeKind`; required declaration.
- Field `z_nm: float`; required declaration.
- Field `fg_index: int | None`; default expression `None`.


## ncmemsim.transport.engine

`ncmemsim/transport/engine.py`

No explicit export list; documented entry points need individual approval.

### TransportConfig

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `enabled: bool`; default expression `True`.
- Field `attempt_frequency_Hz: float`; default expression `1000000000.0`.
- Field `default_barrier_eV: float`; default expression `1.78`.
- Field `effective_mass_m0: float`; default expression `0.15`.
- Field `direction_beta_V_inv: float`; default expression `8.0`.
- Field `max_transfer_fraction_per_step: float`; default expression `0.1`.
- Field `include_substrate_diagnostics: bool`; default expression `True`.

### TransportEngine

Bases: none.

Constructor: `__init__(self, tunneling_engine, config: TransportConfig | None=None)`.

- `build_network(self, device) -> TunnelNetwork`.
- `evaluate(self, device, state, field_profile, occupancy_engine) -> TransportStepResult`.
- `step(self, device, state, field_profile, occupancy_engine, dt_s: float)`.


## ncmemsim.transport.integration

`ncmemsim/transport/integration.py`

Explicit exports: `TransportMechanism`, `MechanismEvaluationStatus`, `MechanismFailure`, `TATLinkAttachment`, `AdvancedTransportSpec`, `MechanismContribution`, `IntegratedLinkTransportResult`, `IntegratedTransportStepResult`, `AdvancedTransportEngine`

### TransportMechanism

Bases: `str`, `Enum`.

- Assignment `DIRECT_TUNNELLING = 'direct_tunnelling'`.
- Assignment `TRAP_ASSISTED = 'trap_assisted'`.

### MechanismEvaluationStatus

Bases: `str`, `Enum`.

- Assignment `EVALUATED = 'evaluated'`.
- Assignment `NOT_ATTACHED = 'not_attached'`.
- Assignment `DISABLED = 'disabled'`.
- Assignment `DIAGNOSTIC_ONLY = 'diagnostic_only'`.
- Assignment `FAILED = 'failed'`.

### MechanismFailure

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `exception_type: str`; required declaration.
- Field `message: str`; required declaration.
- `to_dict(self) -> dict[str, str]`.

### TATLinkAttachment

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `link_id: str`; required declaration.
- Field `specification: TrapAssistedTransportSpec`; required declaration.
- Field `barrier_correction: ImageForceBarrierSpec`; default expression `ImageForceBarrierSpec()`.
- `to_dict(self) -> dict[str, Any]`.

### AdvancedTransportSpec

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `attachments: tuple[TATLinkAttachment, ...]`; default expression `()`.
- `to_dict(self) -> dict[str, Any]`.
- `configuration_hash(self) -> str`; `property`.

### MechanismContribution

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `mechanism: TransportMechanism`; required declaration.
- Field `status: MechanismEvaluationStatus`; required declaration.
- Field `forward_rate_Hz: float`; required declaration.
- Field `backward_rate_Hz: float`; required declaration.
- Field `net_electron_flux_m2_s: float`; required declaration.
- Field `evaluation: CorrectedTATRateEvaluation | None`; default expression `None`.
- Field `failure: MechanismFailure | None`; default expression `None`.
- `to_dict(self) -> dict[str, Any]`.

### IntegratedLinkTransportResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `baseline: LinkTransportResult`; required declaration.
- Field `contributions: tuple[MechanismContribution, ...]`; required declaration.
- Field `total_forward_rate_Hz: float`; required declaration.
- Field `total_backward_rate_Hz: float`; required declaration.
- Field `total_net_electron_flux_m2_s: float`; required declaration.
- `link_id(self) -> str`; `property`.
- `kind(self) -> str`; `property`.
- `field_V_m(self) -> float`; `property`.
- `potential_difference_V(self) -> float`; `property`.
- `transmission(self) -> float`; `property`.
- `forward_rate_Hz(self) -> float`; `property`.
- `backward_rate_Hz(self) -> float`; `property`.
- `net_electron_flux_m2_s(self) -> float`; `property`.
- `left_fg_index(self) -> int | None`; `property`.
- `right_fg_index(self) -> int | None`; `property`.
- `contribution(self, mechanism: TransportMechanism) -> MechanismContribution`.

### IntegratedTransportStepResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `baseline: TransportStepResult`; required declaration.
- Field `links: tuple[IntegratedLinkTransportResult, ...]`; required declaration.
- Field `net_electron_flux_by_fg_m2_s: np.ndarray`; required declaration.
- `inter_fg_fluxes_m2_s(self) -> np.ndarray`; `property`.

### AdvancedTransportEngine

Bases: none.

Constructor: `__init__(self, baseline: TransportEngine, specification: AdvancedTransportSpec | None=None)`.

- `tunneling(self)`; `property`.
- `config(self)`; `property`.
- `build_network(self, device)`.
- `evaluate(self, device, state, field_profile, occupancy_engine) -> IntegratedTransportStepResult`.
- `step(self, device, state, field_profile, occupancy_engine, dt_s: float)`.


## ncmemsim.transport.link

`ncmemsim/transport/link.py`

No explicit export list; documented entry points need individual approval.

### TunnelLink

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `link_id: str`; required declaration.
- Field `left_node_id: str`; required declaration.
- Field `right_node_id: str`; required declaration.
- Field `length_m: float`; required declaration.
- Field `barrier_eV: float`; required declaration.
- Field `effective_mass_m0: float`; required declaration.
- Field `dielectric_layers: tuple[str, ...]`; required declaration.
- Field `kind: str`; required declaration.
- Field `left_fg_index: int | None`; default expression `None`.
- Field `right_fg_index: int | None`; default expression `None`.
- `validate(self) -> None`.


## ncmemsim.transport.network

`ncmemsim/transport/network.py`

No explicit export list; documented entry points need individual approval.

### TunnelNetwork

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `nodes: tuple[TransportNode, ...]`; required declaration.
- Field `links: tuple[TunnelLink, ...]`; required declaration.
- `validate(self) -> None`.
- `from_device(cls, device, *, barrier_eV: float=1.78, effective_mass_m0: float=0.15, include_substrate_link: bool=True) -> 'TunnelNetwork'`; `classmethod`.


## ncmemsim.transport.rates

`ncmemsim/transport/rates.py`

No explicit export list; documented entry points need individual approval.

### LinkTransportResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `link_id: str`; required declaration.
- Field `kind: str`; required declaration.
- Field `field_V_m: float`; required declaration.
- Field `potential_difference_V: float`; required declaration.
- Field `transmission: float`; required declaration.
- Field `forward_rate_Hz: float`; required declaration.
- Field `backward_rate_Hz: float`; required declaration.
- Field `net_electron_flux_m2_s: float`; required declaration.
- Field `left_fg_index: int | None`; required declaration.
- Field `right_fg_index: int | None`; required declaration.

### TransportStepResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `links: tuple[LinkTransportResult, ...]`; required declaration.
- Field `net_electron_flux_by_fg_m2_s: np.ndarray`; required declaration.
- `inter_fg_fluxes_m2_s(self) -> np.ndarray`; `property`.


## ncmemsim.transport.reporting

`ncmemsim/transport/reporting.py`

Explicit exports: `AdvancedTransportReport`, `build_advanced_transport_report`, `write_advanced_transport_report`

### AdvancedTransportReport

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `payload_json: str`; required declaration.
- `report_hash(self) -> str`; `property`.
- `to_dict(self) -> dict[str, Any]`.
- `to_json(self) -> str`.
- `from_json(cls, value: str) -> 'AdvancedTransportReport'`; `classmethod`.
- `mechanisms_csv(self) -> str`.
- `provenance_csv(self) -> str`.
- `to_markdown(self) -> str`.

- `build_advanced_transport_report(result: IntegratedTransportStepResult, specification: AdvancedTransportSpec, *, name: str='Advanced transport report', metadata: dict[str, Any] | None=None) -> AdvancedTransportReport`
- `write_advanced_transport_report(report: AdvancedTransportReport, output_dir: str | Path) -> tuple[Path, ...]`

## ncmemsim.transport.tat

`ncmemsim/transport/tat.py`

Explicit exports: `TATRateStatus`, `TATBarrierProfile`, `TATRateComponent`, `TATRateEvaluation`, `TATRateBatch`, `linear_wkb_transmission`, `build_tat_barrier_profile`, `evaluate_tat_species`, `evaluate_trap_assisted_transport`, `evaluate_trap_assisted_transport_array`

### TATRateStatus

Bases: `str`, `Enum`.

- Assignment `DISABLED = 'disabled'`.
- Assignment `ZERO_DENSITY = 'zero_density'`.
- Assignment `EVALUATED = 'evaluated'`.
- Assignment `TRANSMISSION_UNDERFLOW = 'transmission_underflow'`.

- `linear_wkb_transmission(length_m: float, start_barrier_J: float, end_barrier_J: float, effective_mass_m0: float) -> tuple[float, float]`
### TATBarrierProfile

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `link_length_m: float`; required declaration.
- Field `trap_position_m: float`; required declaration.
- Field `electric_field_V_m: float`; required declaration.
- Field `effective_mass_m0: float`; required declaration.
- Field `entry_start_barrier_J: float`; required declaration.
- Field `trap_barrier_J: float`; required declaration.
- Field `exit_end_barrier_J: float`; required declaration.
- `to_dict(self) -> dict[str, Any]`.

### TATRateComponent

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `species_name: str`; required declaration.
- Field `species_hash: str`; required declaration.
- Field `barrier_profile: TATBarrierProfile`; required declaration.
- Field `entry_wkb_exponent: float`; required declaration.
- Field `exit_wkb_exponent: float`; required declaration.
- Field `entry_transmission: float`; required declaration.
- Field `exit_transmission: float`; required declaration.
- Field `entry_rate_Hz: float`; required declaration.
- Field `exit_rate_Hz: float`; required declaration.
- Field `active_probability: float`; required declaration.
- Field `rate_Hz: float`; required declaration.
- Field `status: TATRateStatus`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `result_hash(self) -> str`; `property`.

### TATRateEvaluation

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `enabled: bool`; required declaration.
- Field `configuration_hash: str`; required declaration.
- Field `components: tuple[TATRateComponent, ...]`; required declaration.
- Field `total_rate_Hz: float`; required declaration.
- Field `status: TATRateStatus`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `result_hash(self) -> str`; `property`.

### TATRateBatch

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `shape: tuple[int, ...]`; required declaration.
- Field `evaluations: tuple[TATRateEvaluation, ...]`; required declaration.
- `total_rates_Hz(self) -> np.ndarray`; `property`.

- `build_tat_barrier_profile(species: TrapSpecies, *, link_length_m: float, electric_field_V_m: float, effective_mass_m0: float) -> TATBarrierProfile`
- `evaluate_tat_species(species: TrapSpecies, *, link_length_m: float, electric_field_V_m: float, effective_mass_m0: float) -> TATRateComponent`
- `evaluate_trap_assisted_transport(specification: TrapAssistedTransportSpec, *, link_length_m: float, electric_field_V_m: float, effective_mass_m0: float) -> TATRateEvaluation`
- `evaluate_trap_assisted_transport_array(specification: TrapAssistedTransportSpec, *, link_length_m, electric_field_V_m, effective_mass_m0) -> TATRateBatch`

## ncmemsim.transport.traps

`ncmemsim/transport/traps.py`

Explicit exports: `TrapCarrier`, `TrapEnergyReference`, `TrapParameterStatus`, `TrapAssistedModel`, `TrapSpecies`, `TrapAssistedTransportSpec`

### TrapCarrier

Bases: `str`, `Enum`.

- Assignment `ELECTRON = 'electron'`.

### TrapEnergyReference

Bases: `str`, `Enum`.

- Assignment `CONDUCTION_BAND_DEPTH = 'conduction_band_depth'`.

### TrapParameterStatus

Bases: `str`, `Enum`.

- Assignment `ASSUMED = 'assumed'`.
- Assignment `LITERATURE = 'literature'`.
- Assignment `FITTED = 'fitted'`.
- Assignment `CALIBRATED = 'calibrated'`.

### TrapAssistedModel

Bases: `str`, `Enum`.

- Assignment `SEQUENTIAL_TWO_STEP_WKB = 'sequential_two_step_wkb'`.

### TrapSpecies

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `name: str`; required declaration.
- Field `energy_depth_J: float`; required declaration.
- Field `position_fraction: float`; required declaration.
- Field `density_m3: float`; required declaration.
- Field `capture_cross_section_m2: float`; required declaration.
- Field `attempt_frequency_Hz: float`; required declaration.
- Field `parameter_status: TrapParameterStatus`; required declaration.
- Field `source: str`; required declaration.
- Field `applicability: str`; required declaration.
- Field `carrier: TrapCarrier`; default expression `TrapCarrier.ELECTRON`.
- Field `energy_reference: TrapEnergyReference`; default expression `TrapEnergyReference.CONDUCTION_BAND_DEPTH`.
- `to_dict(self) -> dict[str, Any]`.
- `from_dict(cls, value: dict[str, Any]) -> 'TrapSpecies'`; `classmethod`.
- `species_hash(self) -> str`; `property`.

### TrapAssistedTransportSpec

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `enabled: bool`; default expression `False`.
- Field `species: tuple[TrapSpecies, ...]`; default expression `()`.
- Field `model: TrapAssistedModel`; default expression `TrapAssistedModel.SEQUENTIAL_TWO_STEP_WKB`.
- `to_dict(self) -> dict[str, Any]`.
- `from_dict(cls, value: dict[str, Any]) -> 'TrapAssistedTransportSpec'`; `classmethod`.
- `configuration_hash(self) -> str`; `property`.
- `to_json(self) -> str`.
- `from_json(cls, value: str) -> 'TrapAssistedTransportSpec'`; `classmethod`.


## ncmemsim.transport.validation

`ncmemsim/transport/validation.py`

Explicit exports: `TransportSensitivityParameter`, `TransportIdentifiabilityStatus`, `TransportSensitivityEntry`, `TransportSensitivityResult`, `analyze_tat_local_sensitivity`

### TransportSensitivityParameter

Bases: `str`, `Enum`.

- Assignment `ENERGY_DEPTH_J = 'energy_depth_J'`.
- Assignment `DENSITY_M3 = 'density_m3'`.
- Assignment `CAPTURE_CROSS_SECTION_M2 = 'capture_cross_section_m2'`.
- Assignment `ATTEMPT_FREQUENCY_HZ = 'attempt_frequency_Hz'`.
- Assignment `IMAGE_FORCE_RELATIVE_PERMITTIVITY = 'image_force_relative_permittivity'`.

### TransportIdentifiabilityStatus

Bases: `str`, `Enum`.

- Assignment `LOCALLY_INFORMATIVE = 'locally_informative'`.
- Assignment `STRUCTURALLY_CONFOUNDED = 'structurally_confounded'`.
- Assignment `NONPOSITIVE_RESPONSE = 'nonpositive_response'`.

### TransportSensitivityEntry

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `parameter: TransportSensitivityParameter`; required declaration.
- Field `unit: str`; required declaration.
- Field `lower_value: float`; required declaration.
- Field `nominal_value: float`; required declaration.
- Field `upper_value: float`; required declaration.
- Field `lower_rate_Hz: float`; required declaration.
- Field `nominal_rate_Hz: float`; required declaration.
- Field `upper_rate_Hz: float`; required declaration.
- Field `normalized_log_secant: float | None`; required declaration.
- Field `identifiability_status: TransportIdentifiabilityStatus`; required declaration.
- Field `confounded_group: str | None`; default expression `None`.
- `to_dict(self) -> dict[str, Any]`.

### TransportSensitivityResult

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `tat_configuration_hash: str`; required declaration.
- Field `correction_configuration_hash: str`; required declaration.
- Field `link_length_m: float`; required declaration.
- Field `electric_field_V_m: float`; required declaration.
- Field `effective_mass_m0: float`; required declaration.
- Field `relative_step: float`; required declaration.
- Field `entries: tuple[TransportSensitivityEntry, ...]`; required declaration.
- Field `limitations: tuple[str, ...]`; required declaration.
- `to_dict(self) -> dict[str, Any]`.
- `result_hash(self) -> str`; `property`.

- `analyze_tat_local_sensitivity(specification: TrapAssistedTransportSpec, correction: ImageForceBarrierSpec, *, link_length_m: float, electric_field_V_m: float, effective_mass_m0: float, relative_step: float=0.1) -> TransportSensitivityResult`

## ncmemsim.tunneling

`ncmemsim/tunneling.py`

No explicit export list; documented entry points need individual approval.

### TunnelingConfig

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `injection_energy_eV: float`; default expression `0.1`.
- Field `oxide_effective_mass_m0: float`; default expression `0.15`.
- Field `integration_points: int`; default expression `160`.
- Field `field_coupling_factor: float`; default expression `0.8`.
- Field `activation_beta_V_inv: float`; default expression `0.8`.

### TunnelingEngine

Bases: none.

Constructor: `__init__(self, config: TunnelingConfig | None=None)`.

- `field_from_effective_voltage(self, veff_V: float, path_length_m: float) -> float`.
- `trapezoidal_wkb(self, length_m: float, field_V_m: float, barrier_eV: float, injection_energy_eV: float | None=None, effective_mass_m0: float | None=None) -> float`.
- `positive_activation(self, veff_V: float) -> float`.
- `negative_activation(self, veff_V: float) -> float`.


## ncmemsim.validation

`ncmemsim/validation.py`

No explicit export list; documented entry points need individual approval.

### ValidationIssue

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `code: str`; required declaration.
- Field `message: str`; required declaration.
- Field `severity: str`; default expression `'error'`.

### ValidationReport

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `issues: tuple[ValidationIssue, ...]`; required declaration.
- `passed(self) -> bool`; `property`.
- `raise_for_errors(self) -> None`.

- `validate_probabilities(state: DeviceState, atol: float=1e-10) -> list[ValidationIssue]`
- `validate_device_physics(device: Device) -> list[ValidationIssue]`
- `validate_field_profile(profile, applied_voltage_V: float, atol_V: float=1e-09) -> list[ValidationIssue]`
- `validate_internal_charge_conservation(before_C_m2: Iterable[float], after_C_m2: Iterable[float], atol: float=1e-15) -> list[ValidationIssue]`
- `validate_simulation(device: Device, state: DeviceState, output: dict | None=None) -> ValidationReport`

## ncmemsim.workflows

`ncmemsim/workflows/__init__.py`

Explicit exports: `DataOrigin`, `DatasetEvidence`, `WorkflowEvidence`, `capture_dataset_evidence`, `build_workflow_evidence`, `AppliedWorkflowEvidence`, `WorkflowEvaluator`, `apply_workflow_parameters`, `WorkflowReport`, `build_workflow_report`, `write_workflow_report`


## ncmemsim.workflows.application

`ncmemsim/workflows/application.py`

No explicit export list; documented entry points need individual approval.

### AppliedWorkflowEvidence

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `payload_json: str`; required declaration.
- `evidence_hash(self)`; `property`.
- `context_hash(self)`; `property`.
- `scientific_status(self)`; `property`.
- `to_dict(self)`.
- `to_json(self)`.
- `from_json(cls, value)`; `classmethod`.

### WorkflowEvaluator

Bases: none.

Constructor: `__init__(self, evidence, device, protocol)`.

- `evidence(self)`; `property`.
- `base_device(self)`; `property`.
- `base_protocol(self)`; `property`.
- `evaluation_id(self)`; `property`.
- `evaluation_parameters(self)`; `property`.
- `fresh_simulator(self, device=None)`.
- `evaluate(self, device, protocol, point=None)`.

- `apply_workflow_parameters(workflow_evidence, *, calibration_spec, base_device, base_physics, base_simulation_config, base_protocol, evaluation_id, base_photo_config=None)`

## ncmemsim.workflows.evidence

`ncmemsim/workflows/evidence.py`

No explicit export list; documented entry points need individual approval.

### DataOrigin

Bases: `str`, `Enum`.

- Assignment `SYNTHETIC = 'synthetic'`.
- Assignment `MEASURED = 'measured'`.

### DatasetEvidence

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `payload_json: str`; required declaration.
- `dataset_hash(self)`; `property`.
- `evidence_hash(self)`; `property`.
- `origin(self)`; `property`.
- `to_dict(self)`.
- `to_json(self)`.
- `from_json(cls, value)`; `classmethod`.

- `capture_dataset_evidence(dataset, *, origin: DataOrigin, source: str, applicability: str) -> DatasetEvidence`
### WorkflowEvidence

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `payload_json: str`; required declaration.
- `evidence_hash(self)`; `property`.
- `scientific_status(self)`; `property`.
- `qualification_eligible(self)`; `property`.
- `to_dict(self)`.
- `to_json(self)`.
- `from_json(cls, value)`; `classmethod`.

- `build_workflow_evidence(*, name: str, fit_dataset: DatasetEvidence, fit_result, calibration_spec: DeviceCalibrationSpec, diagnostics: FitUncertaintyDiagnostics | None=None, validation_dataset: DatasetEvidence | None=None, qualification: CalibrationQualification | None=None, metadata: dict | None=None) -> WorkflowEvidence`

## ncmemsim.workflows.reporting

`ncmemsim/workflows/reporting.py`

Explicit exports: `WorkflowReport`, `build_workflow_report`, `write_workflow_report`

### WorkflowReport

Bases: none.

Decorators: `dataclass(frozen=True)`.

- Field `payload_json: str`; required declaration.
- `report_hash(self)`; `property`.
- `to_dict(self)`.
- `to_json(self)`.
- `from_json(cls, value)`; `classmethod`.
- `samples_csv(self)`.
- `statistics_csv(self)`.
- `nominal_csv(self)`.
- `robust_csv(self)`.
- `to_markdown(self)`.

- `build_workflow_report(workflow_evidence, applied_workflow_evidence, robust_report, *, name, device_variants, metadata=None)`
- `write_workflow_report(report, output_dir)`

## Simulator diagnostic dictionary keys

Reviewed shapes and units are in [result contracts](api_results.md).

- `state`
- `charge_convention`
- `rho_C_m3`
- `rho_by_fg_C_m3`
- `qfg_C_m2`
- `qfg_by_fg_C_m2`
- `vfb_V`
- `veff_V`
- `capacitance_F_m2`
- `mean_occupation`
- `mean_occupation_by_fg`
- `field_mean_V_m`
- `field_mean_by_fg_V_m`
- `tprog_mean`
- `tprog_mean_by_fg`
- `terase_mean`
- `terase_mean_by_fg`
- `delta_vfb_V`
- `delta_vfb_by_fg_V`
- `coupling_sensitivity_factors`
- `coupling_coefficients_m2_F`
- `coupling_matrix_m2_F`
- `electrostatic_local_field_by_fg_V_m`
- `electrostatic_local_potential_by_fg_V`
- `field_profile`
- `potential_profile`
- `transport_network`
- `transport_link_results`
- `transport_link_ids`
- `inter_fg_flux_by_link_m2_s`
- `transport_transmission_by_link`
- `transport_net_flux_by_fg_m2_s`
- `optical_absorption_fraction_by_fg`
- `absorbed_photon_flux_by_fg_m2_s`
- `absorbed_photon_rate_per_nc_by_fg_s`
- `photo_transition_rate_by_fg_s`
- `optical_alpha_nc_by_fg_m_inv`
- `optical_alpha_eff_by_fg_m_inv`
- `optical_absorption_fraction`
- `absorbed_photon_flux_m2_s`
- `photo_transition_rate_s`
