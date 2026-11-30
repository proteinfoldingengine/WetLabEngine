"""Check the proposed dispatch from actual returned states and arbitrary label names."""
from itertools import combinations, product
from math import comb
import json
import random

from advance import advance
from cover_read import pad_view
from reciprocal import flat_packet, lift_flat, unique_pair
from replay import mechanisms, universe, verifier


def equivariance(holdings, nodes, expected, seed):
    rng = random.Random(seed)
    ids = list(range(1,len(nodes)))
    rng.shuffle(ids)
    move = [0] + ids
    labels = list(holdings[0])
    # New opaque color tokens, independent of the original numeric order.
    tokens = ["c" + str(j) for j in range(len(labels))]
    rng.shuffle(tokens)
    rename = dict(zip(labels,tokens))
    new_nodes = [None] * len(nodes)
    new_rows = [None] * len(nodes)
    expected_rows = [None] * len(nodes)
    for v,children in enumerate(nodes):
        edges = [move[u] for u in children]
        rng.shuffle(edges)
        new_nodes[move[v]] = edges
        new_rows[move[v]] = {rename[x] for x in holdings[v]}
        expected_rows[move[v]] = {rename[x] for x in expected[v]}
    assert advance(new_rows,new_nodes) == tuple(map(frozenset,expected_rows))


def outer_panel():
    counts = {"tested_returns":0, "changed_returns":0, "cold_fixed":0,
              "equivariance_tests":0, "registered_changed":0}
    for h,q in product((2,3),(3,4)):
        r = 2*comb(h+q-2,h)
        for shift,reverse in product(range(r),(0,1)):
            record = mechanisms.produce(universe.guard_case(h,q,r,shift,reverse,"M9"))
            nodes = record["nodes"]
            cold, warm = record["nested_path"][0], record["nested_path"][-1]
            assert advance(cold,nodes) == tuple(map(frozenset,cold))
            after = advance(warm,nodes)
            assert advance(after,nodes) == after
            pads, words = pad_view(warm,nodes)
            pair = unique_pair(words)
            if pair:
                flat = flat_packet(words,pair,False,len(warm[0]))
                frames,_ = lift_flat(record,pads,flat,pair)
                assert after == tuple(map(frozenset,frames[-1])) != tuple(map(frozenset,warm))
                counts["changed_returns"] += 1
                counts["registered_changed"] += (shift,reverse) == (1,1)
            else:
                assert after == tuple(map(frozenset,warm))
            for seed in range(4):
                equivariance(warm,nodes,after,seed)
                counts["equivariance_tests"] += 1
            counts["cold_fixed"] += 1
            counts["tested_returns"] += 1
    return counts


def small_domain():
    # Two padded parents with two nonempty children each on three labels.
    # A unique minimum pair is possible (two disjoint singleton unions).
    # Also use three pads with one free two-leaf family and two singleton
    # constraints, ensuring a unique pair even in the presence of other labels.
    palette = frozenset(range(3))
    options = [frozenset(s) for k in (1,2,3) for s in combinations(palette,k)]
    counts = {"cases":0,"enabled":0,"distinct_subset_states_checked":0,
              "enabled_with_multiple_occurrences":0,"enabled_with_nonsingleton_child":0}
    for a,b,c,d in product(options,repeat=4):
        for fixed in (False,True):
            nodes = [[1,2],[3,4],[5,6],[],[],[],[]]
            start = [palette,palette,palette,a,b,c,d]
            if fixed:
                nodes[0] += [7,8]
                nodes += [[9],[10],[],[]]
                start += [palette,palette,{0},{1}]
            start = tuple(map(frozenset,start))
            pads,rows = pad_view(start,nodes)
            expected = list(start)
            pair = unique_pair(rows)
            edits = []
            multiple = False
            if pair:
                for node,row in zip(pads,rows):
                    if not set(pair) <= row:
                        new, = set(pair)-row
                        old, = row & set(pair)
                        holders = [v for v in nodes[node] if old in start[v]]
                        edits.extend((v,new) for v in holders)
                        multiple |= len(holders)>1
                for v,new in edits:
                    expected[v] = start[v] | {new}
                assert edits
                counts["enabled"] += 1
                counts["enabled_with_multiple_occurrences"] += multiple
                counts["enabled_with_nonsingleton_child"] += any(len(start[v])>1 for v,_ in edits)
            end = advance(start,nodes)
            assert end == tuple(expected) and advance(end,nodes) == end
            ranks = [verifier.covering_number([start[v] for v in nodes[p]]) for p in pads]
            for mask in range(1<<len(edits)):
                mid = list(start)
                for j,(v,new) in enumerate(edits):
                    if mask & (1<<j):
                        mid[v] = mid[v] | {new}
                assert ranks == [verifier.covering_number([mid[v] for v in nodes[p]]) for p in pads]
                counts["distinct_subset_states_checked"] += 1
            counts["cases"] += 1
    return counts


if __name__ == "__main__":
    print(json.dumps(dict(outer=outer_panel(), finite=small_domain()),indent=2,sort_keys=True))
