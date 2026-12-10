# Copyright 2026 Ovidiu Cojocaru
# SPDX-License-Identifier: Apache-2.0
"""Run published contracts in their original, isolated software checkout.

No legacy charge engine is imported into the current process or selectable by
the current simulator. Existing artifacts are checked byte-for-byte before use.
"""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
BASELINE = "a4ed397842f19987cf37a3bbb1c29334e8d26025"
HISTORICAL_TESTS = ['tests/test_phase_b_regression.py', 'tests/test_phase_d6_validation.py', 'tests/test_spectral_archive_roundoff.py', 'tests/test_phase_g7_dtco_distribution.py', 'tests/test_phase_h7_dtco_distribution.py', 'tests/test_phase_j7_api_review.py', 'tests/test_phase_j7_release_identity.py', 'tests/test_phase_k7_api_review.py', 'tests/test_phase_k7_release_identity.py', 'tests/test_phase_l7_candidate_gates.py', 'tests/test_phase_l7_final_identity.py', 'tests/test_phase_m7_candidate_gates.py', 'tests/test_phase_m7_final_identity.py', 'tests/test_phase_n7_candidate_gates.py', 'tests/test_phase_n7_final_identity.py', 'tests/test_phase_o7_candidate_gates.py', 'tests/test_phase_o7_final_identity.py', 'tests/test_phase_p7_final_identity.py', 'tests/test_phase_p7_preparation.py', 'tests/test_phase_q7_final_identity.py', 'tests/test_phase_q7_preparation.py', 'tests/test_phase_r7_final_identity.py', 'tests/test_phase_r7_preparation.py', 'tests/test_phase_s7_final_identity.py', 'tests/test_phase_s7_preparation.py', 'tests/test_phase_t7_final_identity.py', 'tests/test_phase_u7_final_identity.py', 'tests/test_phase_u7_preparation.py']


HISTORICAL_TESTS += ['tests/test_phase_r3_report_validation_cache.py', 'tests/test_stability_archive_contracts.py', 'tests/test_stability_distribution_contracts.py']


def verify_artifacts(root=ROOT):
    root = Path(root)
    paths = subprocess.check_output(['git', 'ls-tree', '-r', '--name-only', BASELINE,
        '--', 'tests/fixtures', 'validation/golden_reference'], cwd=root, text=True).splitlines()
    for name in paths:
        original = subprocess.check_output(['git', 'show', BASELINE + ':' + name], cwd=root)
        current = (root / name).read_bytes()
        if Path(name).suffix in {'.json', '.py', '.md', '.cff', '.yml', '.csv', '.txt'}:
            original = original.replace(b'\r\n', b'\n')
            current = current.replace(b'\r\n', b'\n')
        if original != current:
            raise ValueError('published artifact changed: ' + name)
    return len(paths)


def run(root=ROOT, tests=False):
    root = Path(root).resolve()
    count = verify_artifacts(root)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    with tempfile.TemporaryDirectory(prefix='ncmemsim-published-charge-') as tmp:
        checkout = Path(tmp) / 'published'
        subprocess.run(['git', 'clone', '--quiet', '--shared', '--no-checkout', str(root), str(checkout)], check=True)
        subprocess.run(['git', 'checkout', '--quiet', '--detach', BASELINE], cwd=checkout, check=True)
        # Explicit sys.path ensures that an editable current package cannot be
        # imported while checking a historical archive in this child process.
        commands = []
        for line in (checkout / '.github/workflows/ci.yml').read_text(encoding='utf-8').splitlines():
            if line.startswith('          python scripts/validate_'):
                commands.append(line.strip().split()[1:])
        launcher = ('import runpy,sys; root=sys.argv.pop(1); '
                    'sys.path.insert(0,root); path=sys.argv[1]; '
                    'sys.argv=sys.argv[1:]; runpy.run_path(path,run_name="__main__")')
        for command in commands:
            subprocess.run([sys.executable, '-I', '-c', launcher, str(checkout), *command],
                           cwd=checkout, env=env, check=True)
        if tests:
            launcher = 'import sys; sys.path.insert(0,sys.argv.pop(1)); import pytest; raise SystemExit(pytest.main(sys.argv[1:]))'
            subprocess.run([sys.executable, '-I', '-c', launcher, str(checkout), '-q',
                            '-p', 'no:cacheprovider', *HISTORICAL_TESTS], cwd=checkout, env=env, check=True)
    print(f'Historical baseline PASS: {count} original artifacts unchanged; published source {BASELINE}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tests', action='store_true')
    args = parser.parse_args()
    run(tests=args.tests)
