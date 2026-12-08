"""Replay the registered source-bit switch with two independently expressed menus."""
import json
from hashlib import sha256
from pathlib import Path
import sys

module = Path(sys.argv[1]) / "check.py"
assert sha256(module.read_bytes()).hexdigest() == "1f1f1dffe9cca942e258081dc093e0d2fc58525a9df9aa5b27cc11d3d0155ad8"
sys.path.insert(0, str(module.parent))
from check import guard, menu, update

A, X, B, Z, W = (1, 2, 4, 8, 16)
FULL = 31
source, receiver, protector, twin = 0, 1, 2, 11
initial = (11, 7, 3, 1, 1, 5, 5, 15, 15, 23, 23, 11)
control = (initial[0] ^ X, *initial[1:])


def checked_menu(rows):
    rooted = (*rows, FULL)
    obligations = [(i, j) for i, a in enumerate(rooted) for j, b in enumerate(rooted)
                   if i != j and a & b == a]
    allowed = set()
    for i, row in enumerate(rows):
        for bit in (A, X, B, Z, W):
            after = list(rooted)
            after[i] ^= bit
            if after[i] and all(after[l] & after[h] == after[l] for l, h in obligations):
                allowed.add((i, -bit if row & bit else bit))
    assert allowed == menu(rows, FULL)
    return sorted(allowed)


def replay(start, events, force):
    rows = start
    history = []
    for event in events:
        options = checked_menu(rows)
        assert event in options
        if force:
            assert options == [event]
        history.append({"rows": rows, "menu": options, "event": event})
        rows = update(rows, event)
        assert FULL not in rows
    history.append({"rows": rows, "menu": checked_menu(rows)})
    return history


assert guard(initial, receiver) == guard(control, receiver)
forced = replay(initial, [(protector, -X), (receiver, -X)], True)
avoiding = replay(control, [(twin, B), (protector, B)], False)
assert forced[-1]["menu"] == [] and forced[-1]["rows"][receiver] == A | B
locked = avoiding[-1]["rows"]
assert locked[protector] == locked[receiver] == A | X | B
assert all(i not in (protector, receiver) for i, _ in avoiding[-1]["menu"])
# Additional controls following the registered two-event comparison.
quiet_control = replay(locked, [(source, -Z)], False)
assert quiet_control[-1]["menu"] == [] and quiet_control[-1]["rows"][receiver] & X
restored = replay(control, [(source, X)], False)
assert restored[-1]["rows"] == initial
print(json.dumps({"forced": forced, "avoiding": avoiding, "quiet_control": quiet_control,
                  "restoration": restored}, indent=2))
