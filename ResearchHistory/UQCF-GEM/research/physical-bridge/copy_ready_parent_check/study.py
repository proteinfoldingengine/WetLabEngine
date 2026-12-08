"""Test the first two writes of the unchanged v16.53 normalizer."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys

entry = Path(sys.argv.pop(1))
assert sha256((entry / "test_entry.py").read_bytes()).hexdigest() == "e20073467e7d6ecfdc535dd1c6b2ff52a870509ca66eb5230f49342c33d48c67"
sys.path.insert(0, str(entry))
from test_entry import encode, left, native, packed, producer

tree = dict(enumerate([6, 8, 8, 11, 6, 8, 7, 11, 11, 11, 7]))
baseline_q = encode(left, tree, False)[3]
targets = {(6, 1, True), (10, 4, True)}


def compare(mask, live):
    state = left[:9] + (mask,) + left[10:]
    rows = packed(state)
    assert all(rows[c] <= rows[p] for c,p in tree.items())
    counts = Counter(state)
    maxima = {m for m in counts if not any(m != n and m & n == m for n in counts)}
    singleton_maxima = [i for i,m in enumerate(state) if m in maxima and counts[m] == 1]
    order, shape, columns, measured_q = encode(state, tree, False)
    q = measured_q if live else baseline_q
    legal = set(native["menus"](rows)[1])
    assert targets <= legal
    checks = []

    def observe(frame, event, arg):
        if frame.f_code is producer.require_exact_parent.__code__ and event == "call" and not checks:
            args = frame.f_locals
            checks.append(dict(observed=producer.coordinate(args["state"],args["nodes"][0]), target=args["q"]))
            def follow(f, e, value):
                if e == "exception":
                    checks[0]["exception"] = str(value[1])
                return follow
            return follow
        return None

    status = "completed"
    sys.settrace(observe)
    try:
        path = producer.normalize(columns, shape, 5, q)
    except producer.ConstructionFailure as exc:
        status = str(exc.original)
        path = exc.path
    finally:
        sys.settrace(None)
    writes = []
    for previous, current in zip(path, path[1:]):
        changes = [(order[j], 1 << k, bool(b & (1 << j)))
                   for k, (a,b) in enumerate(zip(previous,current))
                   for j in range(len(order)) if (a ^ b) & (1 << j)]
        if not changes:
            continue
        edit, = changes
        assert edit in native["menus"](rows)[1]
        rows = native["advance"](rows, edit)
        writes.append(edit)
        if len(writes) == 2:
            break
    return dict(mask=mask, coordinate_input="live" if live else "frozen",
                singleton_maxima=singleton_maxima, targets_initially_legal=sorted(targets & legal),
                observed_coordinates=measured_q, supplied_coordinates=q, first_parent_check=checks,
                writes=writes, full_run_status=status)


if __name__ == "__main__":
    runs = [compare(mask, live) for mask in (23,21,22) for live in (False,True)]
    print(json.dumps(runs,indent=2,sort_keys=True))
