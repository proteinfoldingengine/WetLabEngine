"""Replay original atomic deletions and normalization on a common seven-node tree."""
import gzip
from hashlib import sha1
import json
from pathlib import Path
import sys

from rank_dispatch import load


TREE = ((), (), ((), ()), ())
PARENTS = [-1, 0, 0, 0, 3, 3, 0]
CHILDREN = (1, 2, 3, 6)
LEAF_BITS = (1 << 4) | (1 << 5)
PRIOR = [59, 7, 67, 67]


def holding(state, site):
    return [label for label, mask in enumerate(state) if mask & (1 << site)]


def outside(state):
    return [mask & ~LEAF_BITS for mask in state]


def roots(state):
    return [holding(state, node) for node in CHILDREN]


def rest_plan(path):
    steps = []
    for state in path:
        step = roots(state)
        if not steps or step != steps[-1]:
            steps.append(step)
    return steps


def main(demos):
    sys.path.insert(0, str(demos / "v16.53-four-child-boundary"))
    import producer as p
    import verifier as v
    atomic = demos / "v16.26-consistency-increment-law"
    atom = load("memory_atom", atomic / "engine.py")
    check = load("memory_verify", atomic / "verify.py")
    views = [[node for node in range(7) if mask & (1 << node)] for mask in PRIOR]
    events = {}
    paths = {}

    def run(state):
        q = v.profile_check(TREE, 4, state)
        assert q == [3, 1]
        path = p.normalize(state, TREE, 4, q)
        v.path_check(TREE, 4, q, path, state, v.model(TREE, q, 4)[2])
        return path

    def first_replacement(path):
        state = next(state for state in path if not state[0] & LEAF_BITS)
        left, right = (holding(state, node) for node in (4, 5))
        assert left == right and len(left) == 1
        return left[0]

    for label in range(4):
        for site in range(1, 7):
            try:
                receipt = atom.atomic(PARENTS, views, label, site)
            except ValueError:
                continue
            check.verify_atomic(receipt)
            start = [sum(1 << node for node in view) for view in receipt["after"]]
            path = run(start)
            assert all(holding(start, n) == [0] for n in (3, 4, 5))
            key = f"{site}/{label}"
            events[key] = dict(receipt=receipt, replacement=first_replacement(path))
            paths[key] = path
    assert len(events) == 6 and first_replacement(run(PRIOR)) == 2
    assert {key for key, row in events.items() if row["replacement"] == 1} == {"1/1"}
    assert {row["replacement"] for row in events.values()} == {1, 2}

    checkpoints = []
    for key in ("1/0", "1/1"):
        path = paths[key]
        frame = next(i for i, state in enumerate(path) if outside(state) == [71, 77, 75, 75])
        checkpoints.append((frame, path[frame:]))
    (fa, a), (fb, b) = checkpoints
    assert [fa, fb] == [13, 11] and rest_plan(a) == rest_plan(b)
    assert len(rest_plan(a)) == 13
    for arm in (a, b):
        trace = []
        replay = p.lift_root_path(arm[0], TREE, [3, 1], rest_plan(a), range(4), trace)
        assert replay == arm
    assert all(holding(a[0], node) == [2] and holding(b[0], node) == [1] for node in (4, 5))
    assert [outside(s) for s in a[:8]] == [outside(s) for s in b[:8]]
    assert all(holding(s, 4) == holding(s, 5) == [2] for s in a[:8])
    assert all(holding(s, 4) == holding(s, 5) == [1] for s in b[:8])
    # Same remaining instruction to withdraw 2 at the root of the receiver.
    assert [a[7]] + a[8:13] == p.lift_root_path(a[7], TREE, [3, 1], rest_plan(a)[7:9], range(4), [])
    assert b[7:9] == p.lift_root_path(b[7], TREE, [3, 1], rest_plan(b)[7:9], range(4), [])
    assert a[12:] == b[8:]
    doc = p.produce()
    data = gzip.compress((json.dumps(doc, sort_keys=True, separators=(",", ":")) + "\n").encode(), mtime=0)
    blob = sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    assert blob == "9dd2e4445bca36dfe59f10fc7b7debd1ee2bc81e"
    flat = [doc["records"][i] for i in (1515, 390)]
    assert flat[0]["path"][-1] == flat[1]["path"][-1] == flat[0]["end"] == flat[1]["end"]
    flat_traces = []
    nested_controls = []
    for row in flat:
        trace = []
        assert p.normalize(row["start"], p.Q, 3, [3], trace=trace) == row["path"]
        flat_traces.append(trace)
        # Replace flat branch 3 with a binary rank-one subtree initially holding label 0.
        start = [(z & 15) | ((z & 16) << 2) for z in row["start"]]
        start[0] |= LEAF_BITS
        q = [3, 1]
        tr = []
        nested = p.normalize(start, TREE, 3, q, trace=tr)
        v.path_check(TREE, 3, q, nested, start, v.model(TREE, q, 3)[2])
        nested_controls.append([r for r in tr if r["kind"] == "fixed_root_clearance"])
    assert flat_traces[0] == flat_traces[1] and nested_controls[0] == nested_controls[1]
    return dict(archive_blob=blob, original_flat_endpoint=flat[0]["end"],
                nested_control_clearances=nested_controls, prior=PRIOR,
                all_events=events, no_cut_replacement=2, focal_paths={key: paths[key] for key in ("1/0","1/1")},
                matched_frames=[fa, fb], common_remaining_root_steps=rest_plan(a))


if __name__ == "__main__":
    print(json.dumps(main(Path(sys.argv[1]).resolve()), indent=2, sort_keys=True))
