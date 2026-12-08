"""Replay the two untouched archived executions. Run from any directory with Python 3."""
import hashlib
import json
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
root = next(p for p in here.parents if (p / "demos/v16.53-four-child-boundary").is_dir())
archive = root / "demos/v16.53-four-child-boundary"
blob_ids = {
    "producer.py": "0501a1b32c0a660646ff95ecbb8a37a8f2e04b80",
    "verifier.py": "54e23706c170d0bb82c1b78161290145b6b99af7",
    "cover.py": "7680cbacb22eac984f5377ad0b679e95b4632785",
    "coverage.py": "e90576a0285357f62ca2f9d9cac872b2a226e823",
    "feasibility.py": "9e995e21c9a477034a2fd4be615e28a2551b0bf9",
}
for filename, expected in blob_ids.items():
    raw = (archive / filename).read_bytes()
    assert hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() == expected
sys.path.insert(0, str(archive))
import producer
import verifier

leaf = ()
binary = (leaf, leaf)
tree = (binary, binary, leaf, leaf)
profile = [3, 2, 2]
receiver, left, right, peer, source = 1, 2, 3, 4, 7
base = [263, 129, 11, 51, 83]
perturbed = [263, 129, 27, 51, 83]


def edit_stream(path):
    edits = []
    for before, after in zip(path, path[1:]):
        role, = [j for j in range(len(before)) if before[j] != after[j]]
        bit = before[role] ^ after[role]
        assert bit.bit_count() == 1
        edits.append((bit.bit_length() - 1, role, bool(after[role] & bit)))
    return edits


def project(state):
    return [[j for j, mask in enumerate(state) if mask >> v & 1] for v in (receiver, left, right)]


def replay(initial):
    trace = []
    path = producer.normalize(initial, tree, len(initial), profile, trace=trace)
    assert path == producer.normalize(initial, tree, len(initial), profile)
    end = verifier.model(tree, profile, len(initial))[2]
    peak = verifier.path_check(tree, len(initial), profile, path, initial, end)
    assert peak == 1
    edits = edit_stream(path)
    first_write = next(i for i, e in enumerate(edits, 1) if e[0] in (left, right))
    vertex, replacement, add = edits[first_write - 1]
    assert (vertex, add) == (right, True)
    assert edits[first_write:first_write + 2] == [(right, 2, False), (receiver, 2, False)]
    clearance = next(t for t in trace if t['kind'] == 'fixed_root_clearance' and t['child'] == receiver)
    assert (clearance['x'], clearance['y']) == (2, replacement)
    cut, = [i for i, e in enumerate(edits, 1) if e == (source, 1, False)]
    assert edits[cut] == (receiver, 1, True)

    # Independently reconstruct every original's current owner after each primitive edit.
    nodes, parents, _ = verifier.topology(tree)
    custody = [{v: 1 << v for v in nodes if mask >> v & 1} for mask in initial]
    local_prior = None
    source_original = None
    for i, (v, j, gain) in enumerate(edits, 1):
        if i == first_write:
            local_prior = [[row.get(v, 0) for v in (receiver, left, right)] for row in custody]
        if i == cut:
            source_original = custody[j][v]
            assert source_original == 1 << source
        if gain:
            assert v not in custody[j]
            custody[j][v] = 0
        else:
            custody[j][parents[v]] |= custody[j].pop(v)
        if i == cut + 1:
            assert custody[1][receiver] == 0 and custody[1][0] & source_original
    assert custody[1][0] & source_original
    return dict(initial=initial, endpoint=end, path_length=len(edits), peak=peak,
                initial_receiver=project(initial), before_write=project(path[first_write - 1]),
                local_original_masks_before_write=local_prior, first_leaf_write=first_write,
                replacement=replacement, peer_loss=cut, receiver_gain=cut + 1,
                origin_mask_released=source_original, origin_mask_at_receiver_gain=0,
                edits=edits)


def main():
    a, b = map(replay, (base, perturbed))
    assert [x ^ y for x, y in zip(base, perturbed)] == [0, 0, 1 << peer, 0, 0]
    assert a['initial_receiver'] == b['initial_receiver'] == [[0, 2, 3, 4], [0], [2]]
    assert a['local_original_masks_before_write'] == b['local_original_masks_before_write']
    assert a['before_write'] == [[0, 1, 2, 3, 4], [0], [2]]
    assert b['before_write'] == b['initial_receiver']
    assert a['edits'][:a['first_leaf_write'] - 1][-2:] == [(source, 1, False), (receiver, 1, True)]
    assert [e for e in a['edits'][:a['first_leaf_write'] - 1] if e[0] in (receiver, left, right)] == [(receiver, 1, True)]
    assert all(e[0] not in (receiver, left, right) for e in b['edits'][:b['first_leaf_write'] - 1])
    assert (a['peer_loss'], a['receiver_gain'], a['first_leaf_write'], a['replacement']) == (10, 11, 12, 1)
    assert (b['peer_loss'], b['receiver_gain'], b['first_leaf_write'], b['replacement']) == (17, 18, 13, 3)
    assert b['edits'][18] == (right, 1, True)
    assert a['endpoint'] == b['endpoint'] and (a['path_length'], b['path_length']) == (32, 37)
    print(json.dumps(dict(early=a, late=b), indent=2))


if __name__ == '__main__':
    main()
