"""A matched-cover control for the remote M1 readout on the original balanced tree."""
from functools import lru_cache
from itertools import combinations, permutations, product
import json

from first_operation_type import preparation
from fork_liveness import accepted_losses
from holdings_only_parent import children, targets, cover
from packet_branch_point import packet
from two_sided_receiver import holdings
from write import clone_verifier

START = preparation(4)
PARENT = (-1,) + tuple(p for g in range(4) for p in [0] + [1 + 5*g]*4)
NODES = children(PARENT)
FIXED = targets(START, NODES)
HEADS = NODES[0]


def serialize(rows):
    return [sorted(row) for row in rows]


@lru_cache(None)
def replacement(incoming, old):
    path = packet(START, incoming, old)
    assert not clone_verifier.verify_nested(path, NODES, FIXED, 8)
    rows = tuple(map(frozenset, path[-1]))
    head = HEADS[old//2]
    tips = [i for i in NODES[head] if old in START[i]]
    for site in tips + [head]:
        loss = accepted_losses(rows, PARENT)[site, old]
        end = holdings(loss['after'], len(rows))
        assert not clone_verifier.verify_nested([serialize(rows), serialize(end)], NODES, FIXED, 8)
        rows = end
    return rows


def matching_number(edges):
    if not edges:
        return 0
    edge = edges[0]
    return max(matching_number(edges[1:]),
               1 + matching_number([e for e in edges[1:] if e.isdisjoint(edge)]))


def check_cover_identity():
    supports = [frozenset(s) for n in (1, 2) for s in combinations(range(4), n)]
    tested = 0
    for mask in range(1 << len(supports)):
        selected = [s for i, s in enumerate(supports) if mask >> i & 1]
        family = tuple(frozenset(i for i, s in enumerate(selected) if v in s) for v in range(4))
        if all(family):
            assert cover(family) == 4 - matching_number([s for s in selected if len(s) == 2])
            tested += 1
    # A single label on three children invalidates the pair-matching reduction.
    triple = (frozenset({0}),)*3 + (frozenset({1}),)
    assert cover(triple) == 2
    projected = [frozenset(edge) for edge in combinations(range(3), 2)]
    assert 4 - matching_number(projected) == 3
    return tested


def footprint(rows, label):
    return tuple(i for i, r in enumerate(rows) if label in r)


def check_trial(groups, bits):
    d = groups[-1]
    incoming, old_b, old_c, donor = [2*g + bit for g, bit in zip(groups, bits)]
    target = old_b ^ 1
    overlap, disjoint = replacement(incoming, old_b), replacement(incoming, old_c)
    assert targets(overlap, NODES) == targets(disjoint, NODES) == {**FIXED, 0: 3}
    for label in (donor, target):
        assert footprint(overlap, label) == footprint(disjoint, label)
    head = HEADS[d]
    local = [head, *NODES[head]]
    assert all(overlap[i] == disjoint[i] for i in [0, *local])
    paths = [packet(rows, target, donor) for rows in (overlap, disjoint)]
    local_paths = [[[tuple(frame[i]) for i in local] for frame in path] for path in paths]
    assert local_paths[0] == local_paths[1] and all(len(p) == 4 for p in paths)
    for path, allowed, root_cover in zip(paths, (True, False), (3, 2)):
        assert all(cover(tuple(frozenset(frame[h]) for h in HEADS)) == root_cover
                   for frame in path[1:])
        for stop in range(2, 5):
            errors = set(clone_verifier.verify_nested(path[:stop], NODES, FIXED, 8))
            assert errors == (set() if allowed else {'global native deviation exceeds one'})
        current = {**FIXED, 0: 3}
        assert not clone_verifier.verify_nested(path, NODES, current, 8)
        for frame in path:
            ranks = targets(tuple(map(frozenset, frame)), NODES)
            assert all(ranks[h] == FIXED[h] for h in HEADS)
        before, proposed = path[0], path[-1]
        assert {i for i in range(21) if before[i] != proposed[i]} == set(footprint(START, donor)) - {0}
        for i in NODES[head]:
            if START[i] == {donor}:
                assert target not in before[i] and target in proposed[i]
    return 1


if __name__ == '__main__':
    count = sum(check_trial(groups, bits) for groups in permutations(range(4))
                for bits in product(range(2), repeat=4))
    print(json.dumps(dict(matched_history_pairs=count, flat_nonempty_paths=2*count,
                          nested_accepted=count, nested_refused_at_first_edit=count,
                          exhaustive_four_child_support_families=check_cover_identity()),
                     indent=2, sort_keys=True))
