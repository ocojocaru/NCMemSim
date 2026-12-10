# Copyright 2026 Ovidiu Cojocaru
# SPDX-License-Identifier: Apache-2.0

"""Published identity fixtures independent of current development version."""
from pathlib import Path
import shutil
import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def published_v1_3_copy(tmp_path, monkeypatch):
    for folder in ('docs', 'ncmemsim'):
        shutil.copytree(ROOT/folder, tmp_path/folder)
    for name in ('README.md', 'CHANGELOG.md', 'CITATION.cff'):
        shutil.copyfile(ROOT/name, tmp_path/name)
    snapshots = ROOT/'tests/fixtures/releases/v1_3_0'
    for source in snapshots.rglob('*'):
        if source.is_file():
            destination = tmp_path/source.relative_to(snapshots)
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, destination)
    from scripts import validate_v1_3_api_review as gate
    monkeypatch.setattr(gate, '__version__', '1.3.0')
    return tmp_path


@pytest.fixture
def published_v1_4_copy(tmp_path):
    destination=tmp_path/'published-v1_4'
    for folder in ('docs','ncmemsim','tests/fixtures','.github'):
        shutil.copytree(ROOT/folder,destination/folder)
    for name in ('README.md','CHANGELOG.md','CITATION.cff'):
        shutil.copyfile(ROOT/name,destination/name)
    snapshots=ROOT/'tests/fixtures/releases/v1_4_0'
    for source in snapshots.rglob('*'):
        if source.is_file():
            target=destination/source.relative_to(snapshots)
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(source,target)
    return destination


@pytest.fixture
def published_v1_5_copy(tmp_path):
    destination=tmp_path/'published-v1_5'
    for folder in ('docs','ncmemsim','tests/fixtures','.github'):
        shutil.copytree(ROOT/folder,destination/folder)
    for name in ('README.md','CHANGELOG.md','CITATION.cff'):
        shutil.copyfile(ROOT/name,destination/name)
    snapshots=ROOT/'tests/fixtures/releases/v1_5_0'
    for source in snapshots.rglob('*'):
        if source.is_file():
            target=destination/source.relative_to(snapshots)
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(source,target)
    return destination


@pytest.fixture
def published_v1_6_copy(tmp_path):
    destination=tmp_path/'published-v1_6'
    for folder in ('docs','ncmemsim','tests/fixtures','.github','data'):
        shutil.copytree(ROOT/folder,destination/folder)
    for name in ('README.md','CHANGELOG.md','CITATION.cff'):
        shutil.copyfile(ROOT/name,destination/name)
    snapshots=ROOT/'tests/fixtures/releases/v1_6_0'
    for source in snapshots.rglob('*'):
        if source.is_file():
            target=destination/source.relative_to(snapshots)
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(source,target)
    return destination


@pytest.fixture
def published_v1_7_copy(tmp_path):
    destination=tmp_path/'published-v1_7'
    for folder in ('docs','ncmemsim','tests/fixtures','.github','data'):
        shutil.copytree(ROOT/folder,destination/folder)
    snapshots=ROOT/'tests/fixtures/releases/v1_7_0'
    for source in snapshots.rglob('*'):
        if source.is_file():
            target=destination/source.relative_to(snapshots)
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(source,target)
    return destination


@pytest.fixture
def published_v1_8_copy(tmp_path):
    destination=tmp_path/'published-v1_8'
    for folder in ('docs','ncmemsim','tests/fixtures','data'):
        shutil.copytree(ROOT/folder,destination/folder)
    snapshots=ROOT/'tests/fixtures/releases/v1_8_0'
    for source in snapshots.rglob('*'):
        if source.is_file():
            target=destination/source.relative_to(snapshots)
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(source,target)
    return destination


@pytest.fixture
def published_v1_9_copy(tmp_path):
    destination=tmp_path/'published-v1_9'
    from scripts.validate_v1_9_api_review import _published_view
    with _published_view(ROOT) as source:
        shutil.copytree(source,destination)
    return destination


# These files assert published numerical/source identities, not the corrected
# physical model. CI runs the exact original tests in the pinned historical
# checkout via validate_historical_charge_baseline.py --tests. Their artifacts
# remain immutable; current physics is covered by the active regression suite.
collect_ignore = ['test_phase_g7_dtco_distribution.py', 'test_phase_h7_dtco_distribution.py', 'test_phase_j7_api_review.py', 'test_phase_j7_release_identity.py', 'test_phase_k7_api_review.py', 'test_phase_k7_release_identity.py', 'test_phase_l7_candidate_gates.py', 'test_phase_l7_final_identity.py', 'test_phase_m7_candidate_gates.py', 'test_phase_m7_final_identity.py', 'test_phase_n7_candidate_gates.py', 'test_phase_n7_final_identity.py', 'test_phase_o7_candidate_gates.py', 'test_phase_o7_final_identity.py', 'test_phase_p7_final_identity.py', 'test_phase_p7_preparation.py', 'test_phase_q7_final_identity.py', 'test_phase_q7_preparation.py', 'test_phase_r7_final_identity.py', 'test_phase_r7_preparation.py', 'test_phase_s7_final_identity.py', 'test_phase_s7_preparation.py', 'test_phase_t7_final_identity.py', 'test_phase_u7_final_identity.py', 'test_phase_u7_preparation.py']

collect_ignore += ['test_spectral_archive_roundoff.py']

collect_ignore += ['test_phase_b_regression.py']
