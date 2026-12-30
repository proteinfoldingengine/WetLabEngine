"""Report full JSON discrepancies against hash-verified coordinator replays.

Usage: python compare.py 103 /path/to/fresh.stdout  (or 112)
The numerical comparison is descriptive. No threshold confers verification.
"""
import hashlib
import json
import math
from pathlib import Path
import sys

PINS = {
    '103': '71f1ba947c72cbb87c968745a6b2a1508514496fd9a927ca61fcc339f8cdc761',
    '112': '99eae8352f8a7e66a917828c280e8802caa47d981fb07aed77a220cbcdba62ef',
}
def git_blob(b):
    return hashlib.sha1(f'blob {len(b)}\0'.encode() + b).hexdigest()

def unique(items):
    obj = dict(items)
    if len(obj) != len(items):
        raise ValueError('Duplicate key')
    return obj

def compare(a, b, path=''):
    if type(a) is not type(b):
        raise ValueError(f'{path} type mismatch')
    if isinstance(a, dict):
        if a.keys() != b.keys():
            raise ValueError(f'{path} key mismatch')
        for k in a:
            yield from compare(a[k], b[k], path + '/' + k)
    elif isinstance(a, list):
        if len(a) != len(b):
            raise ValueError(f'{path} length mismatch')
        for k, (x, y) in enumerate(zip(a, b)):
            yield from compare(x, y, path + '/' + str(k))
    elif isinstance(a, float):
        if not math.isfinite(a) or not math.isfinite(b):
            raise ValueError(f'{path} nonfinite float')
        if a.hex() != b.hex():
            yield [path, a, b, abs(a - b)]
    elif a != b:
        raise ValueError(f'{path} exact value mismatch')

def report(item, file):
    raw = Path(__file__).with_name(item + '.stdout.json').read_bytes()
    if hashlib.sha256(raw).hexdigest() != PINS[item]:
        raise ValueError('Unexpected reference hash')
    if item == '112' and git_blob(raw) != '2e000188a0f0938bdf918c0446c258e1630f4d59':
        raise ValueError('Unexpected original 112 blob')
    candidate = Path(file).read_bytes()
    diff = list(compare(*(json.loads(s, object_pairs_hook=unique) for s in (raw, candidate))))
    print(json.dumps(dict(item=item, byte_identical=raw == candidate,
          candidate_sha256=hashlib.sha256(candidate).hexdigest(),
          candidate_git_blob=git_blob(candidate), exact_fields_equal=True,
          float_differences=diff, max_absolute_difference=max((d[3] for d in diff),default=0)),
          indent=2, allow_nan=False))
    return 0 if raw == candidate else 1

if __name__ == '__main__':
    if len(sys.argv) != 3 or sys.argv[1] not in PINS:
        sys.exit('Usage: python compare.py {103|112} new.stdout')
    try:
        sys.exit(report(*sys.argv[1:]))
    except (ValueError, OSError) as e:
        print(e, file=sys.stderr)
        sys.exit(2)
