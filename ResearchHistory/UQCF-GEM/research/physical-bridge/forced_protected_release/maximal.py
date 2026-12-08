"""Check every one-step extension in the registered three-label spaces."""
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys

module = Path(sys.argv[1]) / "check.py"
assert sha256(module.read_bytes()).hexdigest() == "1f1f1dffe9cca942e258081dc093e0d2fc58525a9df9aa5b27cc11d3d0155ad8"
sys.path.insert(0, str(module.parent))
from check import bits, menu, update


def unique_maximal(rows, site):
    row = rows[site]
    return all(i == site or row & other != row for i, other in enumerate(rows))


def check_size(n):
    full = 7
    states = eligible = occurrences = exits = interior = 0
    for rows in product(range(1, full), repeat=n):
        states += 1
        sites = [i for i in range(n) if unique_maximal(rows, i)]
        eligible += bool(sites)
        occurrences += len(sites)
        for i in sites:
            for bit in bits(full ^ rows[i]):
                assert (i, bit) in menu(rows, full)
                after = update(rows, (i, bit))
                if after[i] == full:
                    exits += 1
                else:
                    assert unique_maximal(after, i)
                    interior += 1
    return dict(states=states, eligible_states=eligible, row_occurrences=occurrences,
                interior_gains=interior, boundary_gains=exits)


witness = (11, 7, 3, 1, 1, 5, 5, 15, 15, 23, 23, 11)
assert not any(unique_maximal(witness, i) for i in range(len(witness)))
print(json.dumps({str(n): check_size(n) for n in (3, 4)}, indent=2))
