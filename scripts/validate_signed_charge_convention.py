# Copyright 2026 Ovidiu Cojocaru
# SPDX-License-Identifier: Apache-2.0
"""Require the reviewed physical correction and unchanged unreviewed sources."""
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
BASELINE_DIGEST = "6b2b71379321636689157b3dd9c0e18f22076999b3a97cd0d609539bc53680a1"


def validate(root=ROOT):
    root = Path(root)
    review = json.loads((root / 'docs/signed_charge_review.json').read_text(encoding='utf-8'))
    baseline = review['baseline_sources']
    digest = hashlib.sha256(json.dumps(baseline, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    if digest != BASELINE_DIGEST or review['baseline_commit'] != 'a4ed397842f19987cf37a3bbb1c29334e8d26025':
        raise ValueError('published source baseline drift')
    expected = dict(baseline, **review['approved_current_sources'])
    if set(expected) != set(baseline):
        raise ValueError('unreviewed module membership change')
    actual = {p.relative_to(root).as_posix() for p in (root / 'ncmemsim').rglob('*.py')}
    if actual != set(expected):
        raise ValueError('current module set drift')
    for path, digest in expected.items():
        source = (root / path).read_text(encoding='utf-8').encode()
        if hashlib.sha256(source).hexdigest() != digest:
            raise ValueError('unreviewed source change: ' + path)
    from ncmemsim import __version__
    from ncmemsim.constants import _CHARGE_CONVENTION_ID
    if __version__ != review['development_version'] or _CHARGE_CONVENTION_ID != review['convention']:
        raise ValueError('current convention/version mismatch')
    return {'convention': _CHARGE_CONVENTION_ID, 'reviewed_modules': len(review['approved_current_sources']),
            'unchanged_modules': len(baseline) - len(review['approved_current_sources'])}


if __name__ == '__main__':
    print('Signed physical charge review PASS:', validate())
