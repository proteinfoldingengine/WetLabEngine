"""Check the archive's live caller and all minimum-cover packet choices from two starts."""
from collections import Counter, deque
from itertools import permutations
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import packet_test as prior

WATCH = (prior.PAYLOAD, prior.MARKER)

def support(rows, label):
    return tuple(i for i, row in enumerate(rows) if label in row)

def stock_call(start, goal):
    peak = prior.checker.covering_number(start)
    case = prior.checker.item("M1", "layers", prior.K, [1] * len(start), goal, start, {"peak": peak})
    record = prior.mechanisms.produce(case)
    errors = prior.checker.verify_record(case, record)
    assert record["status"] == "PASS" and not errors, errors
    original = list(map(prior.model.state, record["facts"]["original_path"]))
    assert original.count(start) == 1
    cut = original.index(start)
    legs = [list(reversed(original[:cut + 1])), original[cut:]]
    traces = [prior.writes(leg) for leg in legs]
    for leg in legs:
        for vertex in leg:
            prior.profile(vertex)
            assert all(support(vertex, x) == support(start, x) for x in WATCH)
        assert prior.checker.covering_number(leg[-1]) == goal
    return dict(target=goal, writes_on_each_internal_leg=traces,
                returned_path_vertices=len(record["path"]), independent_certificate_errors=errors)

def closure(start):
    pending = deque([start])
    seen = {start}
    layer_counts = Counter()
    choices = 0
    vertices_checked = 0
    for x in WATCH:
        assert support(start, x) == (0, 2)
    while pending:
        rows = pending.popleft()
        prior.profile(rows)
        covers = prior.all_minimum_covers(rows)
        size = len(covers[0])
        assert size == prior.checker.covering_number(rows)
        assert all(set(WATCH).isdisjoint(cover) for cover in covers)
        layer_counts[size] += 1
        roles = {pair for cover in covers for pair in permutations(cover, 2)}
        for x, y in sorted(roles):
            choices += 1
            path = prior.model.Path(rows)
            path.packet(x, y)
            after = path.last
            assert after == tuple(row | {x} if y in row else row for row in rows)
            assert prior.checker.covering_number(after) == size - 1
            for vertex in path.vertices[1:]:
                prior.profile(vertex)
                assert all(support(vertex, label) == (0, 2) for label in WATCH)
                vertices_checked += 1
            if after not in seen:
                seen.add(after)
                pending.append(after)
    assert set(layer_counts) == set(range(1, 6))
    return dict(distinct_states=len(seen), distinct_states_by_minimum_cover=dict(sorted(layer_counts.items())),
                state_and_ordered_pair_choices=choices, primitive_writes_checked=vertices_checked,
                watched_label_leaf_gains=0)

def run():
    neutral = prior.mirror.preparations()[0]
    mirror = prior.mirror.old.prior.remap_sites(neutral, prior.mirror.TRAVERSALS[1])
    result = {}
    for name, frame in (("left", neutral), ("right", mirror)):
        start = prior.rows_from_frame(frame)
        result[name] = dict(frame=frame, stock_calls=[stock_call(start, q) for q in (5, 3)],
                            all_cover_choices=closure(start))
    assert result["left"]["all_cover_choices"] == result["right"]["all_cover_choices"]
    return result

if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
