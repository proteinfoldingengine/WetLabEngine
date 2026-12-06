"""Replay the unchanged four-child lift, its independent checker, and closed parent paths."""
from collections import Counter, deque
from functools import lru_cache
import gzip
from hashlib import sha1
from itertools import permutations
import json
from math import factorial
from pathlib import Path
import sys
from unittest.mock import patch


source = Path(sys.argv[1]).resolve()
archive = "evidence/science/scientific/CERTIFICATE.json.gz"
pins = {
    "producer.py": "0501a1b32c0a660646ff95ecbb8a37a8f2e04b80",
    "verifier.py": "54e23706c170d0bb82c1b78161290145b6b99af7",
    "feasibility.py": "9e995e21c9a477034a2fd4be615e28a2551b0bf9",
    "cover.py": "7680cbacb22eac984f5377ad0b679e95b4632785",
    "coverage.py": "e90576a0285357f62ca2f9d9cac872b2a226e823",
    archive: "9dd2e4445bca36dfe59f10fc7b7debd1ee2bc81e",
}
for name, digest in pins.items():
    raw = (source / name).read_bytes()
    assert sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() == digest
sys.path.insert(0, str(source))
import producer
import verifier


def support(raw, vertex):
    return frozenset(j for j, mask in enumerate(raw) if mask & (1 << vertex))


def change(before, after):
    changes = [(v, j, bool(new & (1 << v))) for j, (old, new) in enumerate(zip(before, after))
               for v in range((old ^ new).bit_length()) if (old ^ new) & (1 << v)]
    edit, = changes
    return edit


@lru_cache(None)
def geometry(h, root_order):
    tree = tuple(tuple(() for _ in range(h)) if index == 0 else () for index in root_order)
    children, _, _ = verifier.topology(tree)
    focal = children[0][root_order.index(0)]
    return tree, children, focal


def trial(h, early_roles, query=None, root_order=(0, 1, 2, 3), leaf_order=None, palette=None,
          arrangement=None):
    leaf_order = tuple(range(h)) if leaf_order is None else leaf_order
    palette = tuple(range(h + 1)) if palette is None else palette
    arrangement = tuple(range(h + 1)) if arrangement is None else arrangement
    tree, nodes, focal = geometry(h, root_order)
    leaves = {logical: nodes[focal][pos] for pos, logical in enumerate(leaf_order)}
    reverse = {v: logical for logical, v in leaves.items()}
    full = frozenset(range(h + 1))
    rows = {vertex: full for vertex in nodes}
    for i, v in leaves.items():
        rows[v] = {arrangement[i]}
    start = [sum(1 << v for v, row in rows.items() if j in row) for j in range(h + 1)]
    parent = tuple(full for _ in root_order)
    index = root_order.index(0)

    def cut(x):
        return tuple(row - {x} if i == index else row for i, row in enumerate(parent))

    word = [parent]
    for x in early_roles:
        word.extend([cut(x), parent])
    if query is not None:
        word.append(cut(query))
    trace = []
    q = [1, h]
    path = producer.lift_root_path(start, tree, q, word, palette, trace)
    # Every intermediate frame has the prescribed rank on both levels, including nested edits.
    peak = verifier.path_check(tree, h + 1, q, path, start, path[-1])
    assert peak == 0
    edits = [change(before, after) for before, after in zip(path, path[1:])]
    parent_steps = [i + 1 for i, (v, _, _) in enumerate(edits) if v in nodes[0]]
    assert len(parent_steps) + 1 == len(word)
    assert [tuple(support(path[i], v) for v in nodes[0]) for i in [0] + parent_steps] == word
    boundary = parent_steps[2 * len(early_roles) - 1] if early_roles else 0
    common = path[boundary]
    carriers = tuple(next(iter(support(common, leaves[i]))) for i in range(h))
    assert len(set(carriers)) == h and all(len(support(common, v)) == 1 for v in leaves.values())
    spare, = full - set(carriers)
    after_query = []
    for site, label, added in edits[boundary:]:
        after_query.append(["parent" if site == focal else reverse[site], label, "+" if added else "-"])
    return carriers + (spare,), after_query, path, trace


def predicted(arrangement, x):
    roles = list(arrangement)
    slot = roles.index(x)
    roles[slot], roles[-1] = roles[-1], roles[slot]
    return tuple(roles)


def controls():
    h = 2
    count = Counter()
    reference = {}
    for roots in permutations(range(4)):
        for leaves in permutations(range(h)):
            for order in permutations(range(h + 1)):
                end_states = set()
                starts = set()
                for x in range(h + 1):
                    roles, response, path, trace = trial(h, [x], h, roots, leaves, order)
                    expected = [] if x == h else [[x, x, "+"], [x, h, "-"]]
                    assert roles == predicted(tuple(range(h + 1)), x)
                    assert response == expected + [["parent", h, "-"]]
                    assert len(trace) == (0 if x == h else 2)
                    count[str(x)] += 1
                    end_states.add(tuple(path[-1]))
                    starts.add(tuple(path[0]))
                    reference[str(x)] = dict(before_query=list(roles), response=response)
                assert len(end_states) == len(starts) == 1
    return dict(presentations=24 * 2 * 6, verified_paths=sum(count.values()), by_early_role=count,
                frames_equal_at_start_and_final=True, examples=reference)


def group_panel(h):
    identity = tuple(range(h + 1))
    paths = {identity: ()}
    queue = deque([identity])
    while queue:
        current = queue.popleft()
        for x in range(h + 1):
            target = predicted(current, x)
            if target not in paths:
                paths[target] = paths[current] + (x,)
                queue.append(target)
    assert len(paths) == factorial(h + 1)
    signatures = set()
    for state, word in paths.items():
        signature = []
        for x in range(h + 1):
            observed, response, _, _ = trial(h, word, x)
            slot = state.index(x)
            expected = [] if slot == h else [[slot, state[-1], "+"], [slot, x, "-"]]
            assert observed == state and response == expected + [["parent", x, "-"]]
            signature.append(slot)
        signatures.add(tuple(signature))
    assert len(signatures) == len(paths)
    swaps = 0
    for a in range(h):
        for b in range(a + 1, h):
            word = (a, b, h)
            swapped = tuple(b if j == a else a if j == b else j for j in identity)
            assert trial(h, word)[0] == swapped
            assert trial(h, word * 2)[0] == identity
            swaps += 1
    return dict(h=h, reachable_states=len(paths), distinct_response_maps=len(signatures),
                one_query_tests=len(paths) * (h + 1), fixed_spare_states=sum(s[-1] == h for s in paths),
                three_excursion_swaps=swaps, max_shortest_excursions=max(map(len, paths.values())))


def archive_panel():
    doc = json.loads(gzip.decompress((source / archive).read_bytes()))
    records = doc["records"]
    stats = Counter(dict(nested_normalizations=0, leaf_only_normalizations=0, mechanism_records=0,
                         nontrivial_lifts=0, lift_calls=0, closed_return_then_common_cut=0,
                         local_return_then_cut=0, repeated_parent_with_changed_descendants=0))
    original = producer.lift_root_path
    examples = {}
    case_id = None

    def observed(start, tree, q, parent_path, order, trace):
        path = original(start, tree, q, parent_path, order, trace)
        children = producer.layout(tree)[0]
        nodes = producer.layout(tree)
        if all(not nodes[c] for c in children):
            return path
        stats["lift_calls"] += 1
        if len(parent_path) > 1:
            stats["nontrivial_lifts"] += 1
        words = [tuple(frozenset(row) for row in frame) for frame in parent_path]
        boundaries = [0] + [n for n, (a, b) in enumerate(zip(path, path[1:]), 1)
                            if change(a, b)[0] in children]
        assert [tuple(support(path[n], c) for c in children) for n in boundaries] == words
        seen = {}
        for i, row in enumerate(words):
            physical = tuple(path[boundaries[i]])
            if row in seen and physical not in seen[row]:
                stats["repeated_parent_with_changed_descendants"] += 1
                examples.setdefault("changed_descendants", [case_id, i])
            seen.setdefault(row, set()).add(physical)
        for pos in range(len(words) - 3):
            a, b, c, d = words[pos:pos + 4]
            for slot, child in enumerate(children):
                if not nodes[child]:
                    continue
                if b[slot] < a[slot] and c[slot] == a[slot] and d[slot] < c[slot]:
                    stats["local_return_then_cut"] += 1
                    if a == c:
                        stats["closed_return_then_common_cut"] += 1
                        examples.setdefault("consecutive_cut_restore_cut", [case_id, pos, slot])
        return path

    with patch.object(producer, "lift_root_path", observed):
        for i, record in enumerate(records):
            case_id = i
            family = record["identity"][0]
            if family == "N" or family == "R":
                tree = verifier.frozen(record["tree"])
                path = producer.normalize(record["start"], tree, record["k"], record["q"])
                assert path == record["path"]
                stats["nested_normalizations" if family == "N" else "leaf_only_normalizations"] += 1
            elif family == "M":
                reproduced = producer.mechanism_record(record["identity"][1])
                assert json.loads(json.dumps(reproduced)) == {k: v for k, v in record.items()
                                                             if k not in ("identity", "status")}
                stats["mechanism_records"] += 1
    return dict(certificate_records=len(records), counts=dict(stats), examples=examples)


if __name__ == "__main__":
    print(json.dumps(dict(matched=controls(), groups=[group_panel(h) for h in (2, 3, 4)],
                          archive=archive_panel()), sort_keys=True, indent=2))
