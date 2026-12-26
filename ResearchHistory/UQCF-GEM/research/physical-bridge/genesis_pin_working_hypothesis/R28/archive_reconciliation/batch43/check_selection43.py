"""Optional coordinator regression against the original v15.11 code. Requires NumPy.

Pass the local path to the exact module linked in README.md. Nothing is fetched.
This check is separate from the standard-library finite enumeration.
"""
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys

import numpy as np


def original(path):
    digest = 'b5a0ebf46a9b6e70d2fbb7e63ea7c609af61d5442216e498fa77df7a290eeabf'
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError('expected the frozen v15.11 original')
    spec = spec_from_file_location('ontology_continuity_audit', path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def distance(a, b):
    return np.abs(np.linalg.eigvalsh(a - b)).sum() / 2


def check_state(module, r, c):
    p, s = np.diag([1, 0]), np.diag([0, 1])
    rho = np.array([[1-r, c], [np.conj(c), r]])
    pinched = module.pinch(rho, [p, s])
    selected = module.select_record(rho, [p, s], 0)
    observed = [np.linalg.norm(selected-p), distance(pinched, selected),
                distance(rho, selected), np.trace(p @ (selected-rho)), np.trace(selected-rho)]
    expected = [0, r, np.sqrt(r*r + abs(c)**2), r, 0]
    np.testing.assert_allclose(observed, expected, atol=1e-12, rtol=0)


def main(path):
    module = original(path)
    check_state(module, 0, 0)
    count = 1
    for numerator in range(1, 16):
        r = numerator / 16
        check_state(module, r, 0)
        count += 1
        for level in range(1, 9):
            for phase in range(8):
                c = level / 8 * np.sqrt(r * (1-r)) * np.exp(1j * np.pi * phase / 4)
                check_state(module, r, c)
                count += 1
    p, s = np.diag([1, 0]), np.diag([0, 1])
    for rho, record, reason in [(p, None, 'supplied explicitly'), (s, 0, 'positive-weight')]:
        try:
            module.select_record(rho, [p, s], record)
        except ValueError as exc:
            if reason not in str(exc):
                raise
        else:
            raise ValueError('missing or impossible record accepted')
    print(f'{count} qubit states matched. Missing and zero-weight records rejected.')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('usage: python3 check_selection43.py /path/to/ontology_continuity_audit.py')
    main(Path(sys.argv[1]))
