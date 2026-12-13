"""Reproduce the parent-removal trace with Python 3 and its standard library."""
import ast
import hashlib
import json
import sys
from itertools import combinations, permutations
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARCHIVE = HERE / "archive"
HASHES = {
    "compare.py": "d7f8736ef29acd45051964a1be06dcade2c0faff72255caed06e187263f707c9",
    "engine.py": "6502835186740c437b636cb08a63a446614b196df5dc1ca50a0c7ba07e4f6260",
    "mechanisms.py": "6a54d4fbb6d26b7f07e08e62e42afabaeb45b12995a5686ec25d13942f85dbdb",
    "model.py": "3c01f1f348d1d9bc4a4b4ad6b501d41db24b02e54cfe8cd394eeac80152bbee7",
    "verify.py": "8aa98fa05f473a10b81439e06aba4c20f5e97138262ae472dd191591d06fd670",
}
for filename, digest in HASHES.items():
    assert hashlib.sha256((ARCHIVE / filename).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(ARCHIVE))
import engine
import mechanisms
import model
import verify

# Load only these standalone definitions from the intact nine-site replay source.
# Its module-level imports would initialize a separate nine-site experiment.
source = ARCHIVE / "compare.py"
tree = ast.parse(source.read_text())
hull_module = ast.Module(body=[f for f in tree.body if isinstance(f, ast.FunctionDef)
                        and f.name in {"support_hull", "view_hull"}], type_ignores=[])
hulls = {}
exec(compile(hull_module, str(source), "exec"), hulls)

PARENTS = (-1, 0, 0, 1, 1, 2, 2, 2)
BASE = (15, 10, 7, 8, 10, 2, 1, 4)
BRANCH = (1, 3, 4)

def views(rows):
    return tuple(tuple(i for i, mask in enumerate(rows) if mask & (1 << role))
                 for role in range(4))

def valid(rows):
    return rows[0] == 15 and all(rows) and all(
        mask & ~rows[PARENTS[i]] == 0 for i, mask in enumerate(rows) if i)

def masks(palette_rows):
    return tuple(sum(1 << role for role in row) for row in palette_rows)

def packet(rows):
    palette_rows = [[k for k in range(4) if row & (1 << k)] for row in rows]
    case = {"identity": ["M1", {"kind": "packet", "q": None}, palette_rows, [0, 1]]}
    return [masks(state) for state in mechanisms.produce(case)["path"]]

def hull(rows, parents=PARENTS):
    children = [[i for i, parent in enumerate(parents) if parent == site]
                for site in range(len(parents))]
    columns = [sum(1 << i for i in col) for col in views(rows)]
    out = hulls["view_hull"](columns, children, parents)
    assert out == hulls["support_hull"](columns, children)
    return tuple(sum(1 << k for k, col in enumerate(out) if col & (1 << i))
                 for i in range(len(rows)))

def erase(rows, sites):
    return tuple(row & ~1 if i in sites else row for i, row in enumerate(rows))

def diff(before, after):
    return [[i, k, "add" if b & (1 << k) else "drop"]
            for i, (a, b) in enumerate(zip(before, after))
            for k in range(4) if (a ^ b) & (1 << k)]

def addressed(rows):
    try:
        receipt = engine.atomic(PARENTS, views(rows), 0, 1)
    except ValueError as exc:
        return {"decision": str(exc)}
    delta, trigger = verify.verify_atomic(receipt)
    assert tuple(map(tuple, receipt["after"])) == views(erase(rows, {1}))
    return {"decision": "accepted", "rank_change": delta, "trigger": trigger}

def measure(rows):
    def least_covers(selected):
        for size in range(5):
            covers = [c for c in combinations(range(4), size)
                      if all(any(mask & (1 << k) for k in c) for mask in selected)]
            if covers:
                return covers
        raise ValueError("no cover")
    return dict(covers=least_covers(rows),
                local=[len(least_covers([rows[j] for j, p in enumerate(PARENTS) if p == i])[0])
                       for i in range(len(rows))])

def watch(fn, *args):
    calls = []
    def observe(frame, event, arg):
        if event == "call" and frame.f_code is engine.atomic.__code__:
            calls.append((frame.f_locals["index"], frame.f_locals["leaf"]))
    previous = sys.getprofile()
    try:
        sys.setprofile(observe)
        result = fn(*args)
    finally:
        sys.setprofile(previous)
    assert result == fn(*args)
    return result, calls

def factor(start, target):
    result, calls = watch(engine.factor, PARENTS, views(start), views(target))
    verify.verify_factor(result)
    assert calls == [(r["index"], r["leaf"]) for r in result["steps"]]
    return calls

def remote_controls(start):
    trials = []
    reference = packet(start)[-1]
    for site in sorted(set(range(8)) - set(BRANCH)):
        for role in range(4):
            candidate = list(start)
            candidate[site] ^= 1 << role
            if not valid(candidate):
                continue
            final = packet(candidate)[-1]
            assert all(final[i] == reference[i] for i in BRANCH)
            assert addressed(final) == addressed(reference)
            trials.append([site, role])
    return {"valid_single_flips": trials, "receiver_or_decision_changes": 0}

def priority_check(start, child):
    counts = {}
    for suffix in permutations(range(1, 8)):
        order = (0,) + suffix
        pos = {site: i for i, site in enumerate(order)}
        if any(pos[PARENTS[site]] >= pos[site] for site in suffix):
            continue
        parents = tuple(-1 if site == 0 else pos[PARENTS[site]] for site in order)
        path = packet(tuple(start[site] for site in order))
        writes = tuple(order[diff(a, b)[0][0]] for a, b in zip(path, path[1:]))
        assert set(writes) == {1, child, 5} and writes.index(1) < writes.index(child)
        for t, rows in enumerate(path):
            expected = (writes.index(1) < t <= writes.index(child))
            edits = diff(rows, hull(rows, parents))
            assert edits == ([[pos[1], 0, "drop"]] if expected else [])
        counts[writes] = counts.get(writes, 0) + 1
    assert sum(counts.values()) == 420
    return [{"write_order": k, "count": v} for k, v in sorted(counts.items())]

def completed_packet_check():
    # Roles 2 and 3 guarantee global site coverage and do not enter the packet.
    legal_views = [mask for mask in range(1, 256, 2)
                   if all(not mask & (1 << site) or mask & (1 << PARENTS[site])
                          for site in range(1, 8))]
    fixed = 0
    for receiver in legal_views:
        for source in legal_views:
            start = tuple(12 + ((receiver >> i) & 1) + 2 * ((source >> i) & 1)
                          for i in range(8))
            final = packet(start)[-1]
            assert hull(final) == packet(hull(start))[-1]
            if hull(start) == start:
                fixed += 1
                assert hull(final) == final
    return {"legal_views": len(legal_views), "ordered_pairs": len(legal_views)**2,
            "fixed_inputs_with_fixed_output": fixed}

def replay(start, child):
    path, packet_calls = watch(packet, start)
    assert packet_calls == [] and all(valid(rows) for rows in path)
    full = path[-1]
    masked = erase(full, {child})
    offsite = erase(full, {5})
    arms = {"intact": full, "child_masked": masked, "offsite_masked": offsite}
    assert [diff(a, b) for a, b in zip(path, path[1:])] == [
        [[site, 0, "add"]] for site in (1, child, 5)]
    assert all(valid(rows) for rows in arms.values())
    measurements = {k: measure(v) for k, v in arms.items()}
    assert measurements["intact"] == measurements["child_masked"] == dict(
        covers=[(0, 2, 3)], local=[1, 1, 2, 0, 0, 0, 0, 0])
    addressed_results = {k: addressed(v) for k, v in arms.items()}
    assert [v["decision"] for v in addressed_results.values()] == [
        "non-leaf", "accepted", "non-leaf"]
    assert addressed_results["child_masked"] == dict(decision="accepted", rank_change=0, trigger=False)
    common = erase(full, {1, child})
    factor_calls = dict(intact_common=factor(full, common), masked_common=factor(masked, common),
                        unchanged=factor(full, full), offsite_only=factor(full, erase(full, {5})))
    assert list(factor_calls.values()) == [[(0, child), (0, 1)], [(0, 1)], [], [(0, 5)]]
    arm_edits = {k: diff(v, hull(v)) for k, v in arms.items()}
    assert list(arm_edits.values()) == [[], [[1, 0, "drop"]], []]
    frames = [{"rows": rows, "hull_edits": diff(rows, hull(rows)), "atomic": addressed(rows)}
              for rows in path]
    assert [f["hull_edits"] for f in frames] == [[], [[1, 0, "drop"]], [], []]
    assert [f["atomic"]["decision"] for f in frames] == ["leaf", "accepted", "non-leaf", "non-leaf"]
    return dict(start=start, marked_child=child, actual_packet_atomic_calls=packet_calls,
                controls=addressed_results, covers=measurements, factor_calls=factor_calls,
                hull_control_edits=arm_edits, stock_packet_frames=frames,
                source_controls=remote_controls(start), presentations=priority_check(start, child))

if __name__ == "__main__":
    swapped = list(BASE)
    swapped[3], swapped[4] = swapped[4], swapped[3]
    result = {"revision": "63bdb1e6c38b13385213e3003b1415374914afb4",
              "source_sha256": HASHES, "runs": [replay(BASE, 4), replay(tuple(swapped), 3)],
              "completed_packet_check": completed_packet_check()}
    print(json.dumps(result, sort_keys=True, indent=2))
