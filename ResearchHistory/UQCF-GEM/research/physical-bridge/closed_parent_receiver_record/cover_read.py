"""Read cover eligibility from returned holdings and test two physical packet directions."""
from collections import Counter
from itertools import combinations, permutations
from math import comb
import json

from replay import mechanisms, universe, verifier
from model import Path, shadow, state


def pad_view(frame, nodes):
    """Select only by current membership. Node numbers identify sites during replay."""
    pads = [node for node in nodes[0] if frame[node] == frame[0]]
    return pads, [frozenset(x for leaf in nodes[node] for x in frame[leaf]) for node in pads]


def covers(rows):
    labels = sorted(set().union(*rows))
    for k in range(len(labels) + 1):
        hits = [s for s in combinations(labels, k) if all(set(s) & row for row in rows)]
        if hits:
            return hits
    raise ValueError("no finite cover")


def read(rows):
    """Exercise the actual no-pair entry point, including genuine refusals."""
    try:
        output = shadow(rows)
    except ValueError as exc:
        assert str(exc) == "minimum cover must contain two labels"
        return dict(enabled=False, min_covers=covers(rows))
    return dict(enabled=True, min_covers=covers(rows),
                changes=sum(a != b for a, b in zip(rows, output)),
                intersection=sorted(set.intersection(*(set(row) for row in output))))


def tree_signature(frame, nodes, transform):
    """Canonical unordered colored rooted tree, to check a full-state label symmetry."""
    def visit(v):
        holdings = tuple(sorted(transform(x) for x in frame[v]))
        return holdings, tuple(sorted(visit(c) for c in nodes[v]))
    return visit(0)


def realize(record, pair, alternate=False):
    """Apply stock leaf packets on changed pads; import no target child indices."""
    frames, nodes = record["nested_path"], record["nodes"]
    start = frames[-1]
    pads, before = pad_view(start, nodes)
    target = shadow(before, pair)
    left, right = pair
    live = [row.copy() for row in start]
    route = [[row.copy() for row in live]]
    writes = []
    used_alternate = False
    for node, old, new in zip(pads, before, target):
        if old == new:
            continue
        leaves = nodes[node]
        active = Path([live[v] for v in leaves])
        active.packet(left, right)
        assert len(active.vertices) == 2
        (place,) = [j for j,(u,v) in enumerate(zip(*active.vertices)) if u != v]
        leaf = leaves[place]
        if alternate and not used_alternate:
            leaf = next(v for v in leaves if v != leaf)
            used_alternate = True
        else:
            assert live[leaf] == [right] and active.last[place] == {left, right}
        live[leaf] = sorted(live[leaf] + [left])
        route.append([row.copy() for row in live])
        writes.append([node, leaf])
    assert used_alternate == alternate
    assert pad_view(live, nodes)[1] == list(target)
    assert all(live[v] == start[v] for v in [0] + nodes[0])
    assert not verifier.verify_nested(route, nodes, record["targets"], len(start[0]))
    assert all(verifier.covering_number([f[v] for v in nodes[n]]) == rank
               for f in route for key, rank in record["targets"].items() for n in [int(key)])
    return writes


def family(h, q):
    n = comb(h + q - 2, h)
    case = universe.guard_case(h, q, 2*n, 0, 0, "M9")
    record = mechanisms.produce(case)
    assert not verifier.verify_record(case, record)
    assert not record["facts"]["parent_record"]["facts"]["layers"]
    nodes, start, end = record["nodes"], record["nested_path"][0], record["nested_path"][-1]
    assert all(start[i] == end[i] for i in [0] + nodes[0])
    pads, cold = pad_view(start, nodes)
    ids, warm = pad_view(end, nodes)
    assert pads == ids and len(pads) == n-1 and len(set(cold)) == 1
    labels = sorted(set().union(*warm))
    missing, = set(map(frozenset, combinations(labels,h))) - set(warm)
    assert len(set(warm)) == n-1 and missing == cold[0]
    outside = tuple(sorted(set(labels) - missing))
    assert covers(warm) == [outside] and not read(cold)["enabled"]
    assert not read([frozenset(end[p]) for p in pads])["enabled"]
    assert read(warm)["enabled"] == (q == 4)
    # Incidence with unaltered rigid parent rows, computed from the two states.
    def owner_targets(words):
        return [[n for n in nodes[0] if frozenset(end[n]) == row] for row in words]
    cold_targets, warm_targets = owner_targets(cold), owner_targets(warm)
    assert all(len(a) == 1 for a in cold_targets + warm_targets)
    assert len(set(t[0] for t in cold_targets)) == 1
    assert len(set(t[0] for t in warm_targets)) == n-1
    base = dict(h=h, q=q, pads=pads, child_unions=[sorted(row) for row in warm],
                missing=sorted(missing), cold=read(cold), returned=read(warm),
                distinct_initial_matches=1, distinct_returned_matches=n-1)
    if q != 4:
        return base
    x,y = outside
    swap = lambda z: y if z == x else x if z == y else z
    assert tree_signature(end, nodes, swap) == tree_signature(end, nodes, lambda z:z)
    default = shadow(warm)
    assert default == shadow(warm, (x,y))
    directions = []
    for pair in [(x,y),(y,x)]:
        writes = realize(record, pair)
        alternative = realize(record, pair, alternate=True)
        assert len(writes) == comb(len(labels)-2,h-1) == h
        assert writes[0][1] != alternative[0][1]
        directions.append(dict(pair=pair, writes=writes, alternate_first=alternative[0]))
    orientations = Counter()
    for perm in permutations(labels):
        mapping = dict(zip(labels,perm))
        encoded = [frozenset(mapping[a] for a in row) for row in warm]
        output = shadow(encoded)
        reduction = {new:old for old,new in mapping.items()}
        decoded = tuple(frozenset(reduction[a] for a in row) for row in output)
        choices = [pair for pair in [(x,y),(y,x)] if decoded == shadow(warm, pair)]
        assert len(choices) == 1
        orientations[str(choices[0])] += 1
    return dict(**base, all_label_orders=dict(orientations), full_state_swap_symmetry=True,
                directions=directions)


def registered():
    rows = []
    for case in universe.m9({}):
        record = mechanisms.produce(case)
        assert not verifier.verify_record(case, record)
        p = case["identity"][1]
        f,g = record["nested_path"][0], record["nested_path"][-1]
        first, cold = pad_view(f, record["nodes"])
        last, warm = pad_view(g, record["nodes"])
        rows.append(dict(h=p["h"],q=p["q"],initial_pads=first,returned_pads=last,
                         initial=read(cold),returned=read(warm)))
    return rows


if __name__ == "__main__":
    print(json.dumps(dict(closed=[family(h,q) for h in (2,3) for q in (3,4)],
                          registered=registered()), indent=2, sort_keys=True))
