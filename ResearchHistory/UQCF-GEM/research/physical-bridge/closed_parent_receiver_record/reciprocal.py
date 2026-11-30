"""Check the stock reciprocal packet, all physical write orders, and the stop guard."""
from itertools import combinations, permutations
from math import comb, factorial
import json

from cover_read import covers, pad_view, read
from replay import mechanisms, universe, verifier
from model import Path


def unique_pair(rows):
    if not rows:
        return None
    minimal = covers(rows)
    return minimal[0] if len(minimal) == 1 and len(minimal[0]) == 2 else None


def flat_packet(rows, pair, flipped, k):
    x,y = pair
    directions = [[x,y], [y,x]]
    if flipped:
        directions.reverse()
    case = universe.case("M1", "double_packet", k, list(map(len,rows)), 2, rows, directions)
    result = mechanisms.produce(case)
    assert not verifier.verify_record(case, result)
    return result["path"]


def lift_flat(record, pads, flat, pair):
    nodes = record["nodes"]
    frames = [[r.copy() for r in record["nested_path"][-1]]]
    edits = []
    for before, after in zip(flat, flat[1:]):
        changes = [(i,z) for i,(u,v) in enumerate(zip(before,after)) for z in set(v)-set(u)]
        (i,new), = changes
        assert new in pair
        old, = set(pair)-{new}
        leaves = nodes[pads[i]]
        last = frames[-1]
        worker = Path([last[v] for v in leaves])
        worker.packet(new,old)
        assert len(worker.vertices) == 2
        (j,) = [j for j,(a,b) in enumerate(zip(*worker.vertices)) if a != b]
        edits.append((leaves[j],new))
        next_frame = last.copy()
        next_frame[leaves[j]] = sorted(worker.last[j])
        frames.append(next_frame)
        assert [sorted(row) for row in pad_view(next_frame,nodes)[1]] == after
    assert not verifier.verify_nested(frames,nodes,record["targets"],len(frames[0][0]))
    return frames, edits


def experiment(h):
    q = 4
    n = comb(h+q-2,h)
    case = universe.guard_case(h,q,2*n,0,0,"M9")
    record = mechanisms.produce(case)
    assert not verifier.verify_record(case,record)
    nodes, targets = record["nodes"], record["targets"]
    start, end = record["nested_path"][0], record["nested_path"][-1]
    k = len(end[0])
    pads, rows = pad_view(end,nodes)
    pair = unique_pair(rows)
    assert pair and unique_pair(pad_view(start,nodes)[1]) is None
    routes = [flat_packet(rows,pair,v,k) for v in (False,True)]
    assert routes[0][-1] == routes[1][-1]
    (one,writes),(two,others) = [lift_flat(record,pads,flat,pair) for flat in routes]
    assert one[-1] == two[-1] and writes != others and set(writes) == set(others)
    assert len(writes) == len({v for v,_ in writes}) == 2*h
    assert len({p for p in pads if set(nodes[p]) & {v for v,_ in writes}}) == 2*h
    assert all(one[-1][p] == start[p] for p in [0]+nodes[0])
    final = pad_view(one[-1],nodes)[1]
    assert set.intersection(*(set(row) for row in final)) == set(pair)
    assert unique_pair(final) is None and not read(final)["enabled"]

    # Check every possible intermediate state and every one-edit extension.
    states = {}
    for mask in range(1 << len(writes)):
        frame = [row.copy() for row in end]
        for j,(v,x) in enumerate(writes):
            if mask & (1<<j):
                frame[v] = sorted(frame[v]+[x])
        for name,rank in targets.items():
            assert verifier.covering_number([frame[v] for v in nodes[int(name)]]) == rank
        states[mask] = frame
    edges = set()
    for mask,frame in states.items():
        for j in range(len(writes)):
            target = mask | (1<<j)
            if mask != target:
                assert not verifier.verify_nested([frame,states[target]],nodes,targets,k)
                edges.add((mask,target))
    schedules = 0
    for order in permutations(range(len(writes))):
        mask = 0
        for j in order:
            target = mask | (1<<j)
            assert (mask,target) in edges
            mask = target
        assert states[mask] == one[-1]
        schedules += 1
    assert schedules == factorial(len(writes))

    # Direct stock no-index result under all relabelings of active labels and a common
    # reversed ordering of pad rows, preserving physical addresses when decoding.
    labels = sorted(set().union(*rows))
    for perm in permutations(labels):
        enc = dict(zip(labels,perm))
        dec = dict(zip(perm,labels))
        encoded = [set(enc[x] for x in row) for row in reversed(rows)]
        inferred = unique_pair(encoded)
        assert inferred is not None
        out = flat_packet(encoded,inferred,False,k)[-1]
        assert [sorted(dec[x] for x in row) for row in reversed(out)] == routes[0][-1]

    # Current-state predicate only. A changing number of full-palette parents is allowed.
    # Inspect this extended M9 trace at every primitive, including internal leaf additions.
    first = None
    first_final_pair = None
    for t,frame in enumerate(record["nested_path"]):
        ids, holdings = pad_view(frame,nodes)
        active = unique_pair(holdings)
        if active is not None:
            if first is None:
                first = dict(edit=t, pair=active, pads=ids)
            if active == pair and first_final_pair is None:
                first_final_pair = t
    return dict(h=h,case_parameters=[h,q,0,0],pair=pair,physical_leaf_additions=writes,
                reversed_pair_order_additions=others,eligible_initially=False,
                projected_final_rows=routes[0][-1],final_singleton_covers=covers(final),
                physical_orders=schedules,subset_states=len(states),verified_edges=len(edges),
                tested_active_label_orders=factorial(len(labels)),outer_return_edit=len(record["nested_path"])-1,
                first_eligible=first,first_final_pair=first_final_pair)


if __name__ == "__main__":
    print(json.dumps([experiment(2),experiment(3)], indent=2, sort_keys=True))
