"""Audit the old stock witness at its full-sender boundary and lift all nine eviction alternatives."""
from collections import Counter
from itertools import permutations
import json
from unittest.mock import patch
from v1653_stock_arrival_pair import base, perturbed, tree, profile, producer, verifier, edit_stream
import cover

stock_plan = cover.reconfigure


def changed_plan(start, target, caps, order, evict, destination):
    original = stock_plan(start, target, caps, order)
    boundary = [{1}, set(), {0, 2, 3, 4}, set()]
    at, = [i for i, row in enumerate(original) if row == boundary]
    path = original[:at + 1]
    bins = [s.copy() for s in boundary]
    goals = {x: next(i for i, s in enumerate(target) if x in s) for x in order}
    assert {x for x in bins[2] if goals[x] != 2} == {2, 3, 4}
    assert {i for i, s in enumerate(bins) if len(s) < caps[i]} == {0, 1, 3}

    def edit(i, x, add):
        if add:
            assert x not in bins[i] and len(bins[i]) < caps[i]
            bins[i].add(x)
        else:
            assert sum(x in s for s in bins) >= 2
            bins[i].remove(x)
        path.append([s.copy() for s in bins])

    def move(x, i):
        old, = [j for j, s in enumerate(bins) if x in s]
        edit(i, x, True)
        edit(old, x, False)

    move(evict, destination)
    move(1, 2)
    # Every remaining misplaced role now fits directly into its goal.
    for x in order:
        if x not in bins[goals[x]]:
            move(x, goals[x])
    for i, goal in enumerate(target):
        for x in order:
            if x in goal and x not in bins[i]:
                edit(i, x, True)
    assert bins == target
    return path


def check_full_path(initial, path):
    final = verifier.model(tree, profile, len(initial))[2]
    peak = verifier.path_check(tree, len(initial), profile, path, initial, final)
    assert peak == 1
    edits = edit_stream(path)
    first = next(i for i, (v,j,a) in enumerate(edits) if v in (2,3))
    write = edits[first]
    assert write[0] == 3 and write[2] and edits[first+1:first+3] == [(3,2,False),(1,2,False)]
    cut = edits.index((7,1,False))
    assert edits[cut+1] == (1,1,True)
    return {'replacement':write[1], 'first_leaf_write':first+1, 'sender_loss':cut+1,
            'receiver_gain':cut+2, 'length':len(edits), 'peak':peak}


def local_scan_control(stock_runs):
    boundaries = []
    for trajectory in stock_runs:
        edits = edit_stream(trajectory)
        index = next(i for i, (v,j,a) in enumerate(edits) if v in (2,3))
        state = trajectory[index]
        roots = [{j for j,m in enumerate(state) if m >> c & 1} for c in producer.layout(tree)[0]]
        after = [s.copy() for s in roots]
        after[0].remove(2)
        boundaries.append((state, [roots,after]))
    counts = Counter()
    for order in permutations(range(5)):
        choices = []
        for state, targets in boundaries:
            piece = producer.lift_root_path(state, tree, profile, targets, order, [])
            write, leaf_loss, r_loss = edit_stream(piece)
            assert write[0]==3 and write[2] and (leaf_loss,r_loss)==((3,2,False),(1,2,False))
            choices.append(write[1])
        counts[tuple(choices)] += 1
    assert counts == {(1,3):20, (1,4):20, (3,3):40, (4,4):40}
    return {str(pair):n for pair,n in sorted(counts.items())}


def main():
    stock_runs = [producer.normalize(h, tree, 5, profile) for h in (base, perturbed)]
    # Freeze the primitive state immediately after B gained 0 in both genuine trajectories.
    boundary = []
    for path in stock_runs:
        pos = edit_stream(path).index((4,0,True)) + 1
        state = path[pos]
        boundary.append([j for j, m in enumerate(state) if m >> 7 & 1])
    assert boundary == [[1, 2], [1]]
    controls = []
    for evict in (2,3,4):
        for destination in (0,1,3):
            def plan(start, target, caps, order):
                return changed_plan(start, target, caps, order, evict, destination)
            with patch.object(cover, 'reconfigure', plan):
                path = producer.normalize(perturbed, tree, 5, profile)
            row = check_full_path(perturbed, path)
            matches_stock = (path == stock_runs[1])
            assert matches_stock == ((evict,destination) == (2,0))
            assert row['replacement'] == (3 if matches_stock else 1)
            assert (row['first_leaf_write'] < row['receiver_gain']) == matches_stock
            cut_prefix = edit_stream(path)[:row['sender_loss']-1]
            after_zero = cut_prefix.index((4,0,True))+1
            assert [e for e in cut_prefix[after_zero:] if e[0]==7] == [(7,evict,True)]
            controls.append(dict(displaced=evict, destination_slot=destination, stock=matches_stock, **row))
    print(json.dumps(dict(sender_after_role_zero=boundary, stock=[check_full_path(h,p) for h,p in zip((base,perturbed),stock_runs)],
                          late_controls=controls, shared_local_scan=local_scan_control(stock_runs)),indent=2))


if __name__ == '__main__':
    main()
