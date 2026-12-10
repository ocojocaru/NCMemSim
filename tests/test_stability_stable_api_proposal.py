# Copyright 2026 Ovidiu Cojocaru
# SPDX-License-Identifier: Apache-2.0

"""Exact approved candidate imports/constructors remain explicit."""
from pathlib import Path
import json,subprocess,sys
import pytest
from scripts.validate_stable_api_proposal import build_proposal,render,signed_charge_expected
from scripts.validate_release_readiness import validate
ROOT=Path(__file__).resolve().parents[1]

@pytest.fixture(scope='module')
def proposal():return build_proposal(ROOT)

def test_selected_surface_and_class_constructor_coverage(proposal):
 assert len(proposal['entries'])==204
 assert proposal==signed_charge_expected(json.loads((ROOT/'docs/stable_api_proposal.json').read_text(encoding='utf-8')))
 paths={e['import_path'] for e in proposal['entries']}
 inventory=json.loads((ROOT/'docs/api_inventory.json').read_text(encoding='utf-8'))
 # The v1.0 baseline is intentionally closed; compatible minor releases may
 # document additive APIs without retroactively extending that baseline.
 assert 'ncmemsim.transport.TrapSpecies' in inventory['documented_imports']
 assert 'ncmemsim.transport.TrapSpecies' not in paths
 assert 'ncmemsim.transport.evaluate_trap_assisted_transport' in inventory['documented_imports']
 assert 'ncmemsim.transport.evaluate_trap_assisted_transport' not in paths
 assert 'ncmemsim.transport.ImageForceBarrierSpec' in inventory['documented_imports']
 assert 'ncmemsim.transport.ImageForceBarrierSpec' not in paths
 assert 'ncmemsim.transport.AdvancedTransportEngine' in inventory['documented_imports']
 assert 'ncmemsim.transport.AdvancedTransportEngine' not in paths
 assert 'ncmemsim.transport.TransportSensitivityResult' in inventory['documented_imports']
 assert 'ncmemsim.transport.TransportSensitivityResult' not in paths
 assert 'ncmemsim.transport.analyze_tat_local_sensitivity' in inventory['documented_imports']
 assert 'ncmemsim.transport.analyze_tat_local_sensitivity' not in paths
 assert {'ncmemsim.transport.base','ncmemsim.transport.engine','ncmemsim.__version__'}<=paths
 classes=[e for e in proposal['entries'] if e['kind']=='class']
 assert classes and all(e['runtime_call_signature'] is not None for e in classes)
 fit=next(e for e in proposal['entries'] if e['import_path']=='ncmemsim.fitting.FitParameter')
 assert fit['source_contract']['constructor'] is None
 assert 'initial_value' in fit['runtime_call_signature'] and 'lower_bound' in fit['runtime_call_signature']
 runner=next(e for e in proposal['entries'] if e['import_path']=='ncmemsim.fitting.run_least_squares_fit')
 assert runner['runtime_call_signature']=="(parameter_set: 'FitParameterSet', residual_function: 'ResidualFunction', *, config: 'LeastSquaresConfig | None' = None) -> 'DeterministicFitResult'"
 assert (ROOT/'docs/stable_api_proposal.md').read_text(encoding='utf-8')==render(proposal)

def test_enum_signatures_are_version_stable(proposal):
 enum_paths = [e for e in proposal['entries'] if e['runtime_call_signature'] == '(*values)']
 assert enum_paths
 assert {e['import_path'] for e in enum_paths} >= {'ncmemsim.transport.NodeKind', 'ncmemsim.dtco.ObjectiveDirection'}

def test_root_alias_target_and_result_identity_are_distinct(proposal):
 root=next(e for e in proposal['entries'] if e['import_path']=='ncmemsim.SweepResult')
 assert root['definition_path']=='ncmemsim.simulator.SweepResult'
 assert 'voltages_V' in root['runtime_call_signature']
 module=next(e for e in proposal['entries'] if e['import_path']=='ncmemsim.transport.base')
 assert module['kind']=='module' and module['runtime_call_signature'] is None

def test_proposal_marks_contract_approval_but_not_final_checks(proposal):
 assert proposal['status']=='approved_for_v1_release'
 data=validate(ROOT)
 assert data['ready_for_candidate'] is True
 gate_states={g['id']:g['state'] for g in data['gates']}
 assert all(state=='approved' for state in gate_states.values())
 states={c['id']:c['state'] for c in data['final_candidate_checks']}
 assert states['full_local_regression'] in {'not_run','passed'}
 assert states['strict_documentation_audit'] in {'not_run','passed'}
 assert states['clean_installed_distributions']=='passed'
 assert states['supported_runtime_ci'] in {'not_run','passed'}
 assert states['remote_documentation'] in {'not_run','passed'}

def test_runtime_signature_drift_is_observed(proposal,monkeypatch):
 import ncmemsim.fitting as fitting
 def changed(parameter_set,callback,*,new_default=True):pass
 monkeypatch.setattr(fitting,'FitParameter',changed)
 assert build_proposal(ROOT)!=proposal

def test_direct_read_only_script_matches_without_optional_scipy():
 subprocess.run([sys.executable,str(ROOT/'scripts/validate_stable_api_proposal.py')],cwd=ROOT.parent,check=True)
 code='import sys; from pathlib import Path; from scripts.validate_stable_api_proposal import build_proposal; build_proposal(Path.cwd()); assert "scipy" not in sys.modules'
 subprocess.run([sys.executable,'-c',code],cwd=ROOT,check=True)
