# Copyright 2026 Ovidiu Cojocaru
# SPDX-License-Identifier: Apache-2.0
"""Fresh physical-charge report; deliberately separate from published archives."""
import argparse
from pathlib import Path
import sys

if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from examples.phase_q2_electrical_sequence_reference import build_experiment
from ncmemsim.multilevel_contracts import PulseSequenceEvidence
from ncmemsim.multilevel_execution import run_electrical_sequence
from ncmemsim.multilevel_reporting import (
    MultilevelReportCase, build_multilevel_report, write_multilevel_report,
    load_multilevel_report_bundle,
)


def build_reference_report():
    evidence = PulseSequenceEvidence('Signed electron charge reference',
        'corrected compact model', 'synthetic',
        'Fresh signed-electrons-v1 result; not a rescaling of a historical trajectory.')
    result = run_electrical_sequence(build_experiment())
    case = MultilevelReportCase.from_result('Physical charge pulse sequence', result, evidence)
    return build_multilevel_report('Signed electron charge reference', (case,), evidence)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    report = build_reference_report()
    path = write_multilevel_report(report, args.output)
    restored = load_multilevel_report_bundle(path)
    assert restored.contract_hash == report.contract_hash
    print(restored.contract_hash)
