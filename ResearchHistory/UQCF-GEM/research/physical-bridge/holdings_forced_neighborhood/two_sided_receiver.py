"""Test a two-sided receiver readout on the unchanged anchored withdrawal family."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
import json
import sys

from anchored_withdrawal import all_completions, anchored, stock_options
from replay import DEMOS, atom, atom_verifier

sys.path.insert(0, str(DEMOS / 'v16.54-parent-support-connectivity'))
from model import Path as ExchangePath


def branches_at(names, tree):
    edges = dict(tree)
    internals = set(edges.values())
    p1, = [s for s in internals if edges.get(s) == 'R']
    branches = sorted(s for s in internals if edges.get(s) == p1)
    assert len(branches) == 2
    return names.index(p1), tuple(names.index(s) for s in branches)


def distance(rows, branches):
    a, b = branches
    return len(rows[a] ^ rows[b])


def holdings(views, n):
    return tuple(frozenset(x for x, column in enumerate(views) if i in column)
                 for i in range(n))


def columns(rows):
    return tuple(tuple(i for i, row in enumerate(rows) if x in row) for x in sorted(rows[0]))


def layout(names, tree):
    parent = dict(tree)
    return tuple([-1] + [names.index(parent[s]) for s in names[1:]])


def admitted(rows, parents):
    return (all(rows) and rows[0] == frozenset.union(*rows)
            and all(rows[i] <= rows[parents[i]] for i in range(1, len(rows))))


def leaf_groups(parents):
    return [tuple(i for i, p in enumerate(parents) if p == v and i not in parents)
            for v in sorted(set(parents) - {-1})]


def check_swaps(rows, parents, branches):
    expected = {pair for group in leaf_groups(parents) for pair in combinations(group, 2)
                if rows[pair[0]] != rows[pair[1]]}
    allowed = set()
    internal_sites = set(parents) - {-1}
    for a, b in combinations(range(len(rows)), 2):
        if rows[a] == rows[b]:
            continue
        path = ExchangePath(rows)
        path.swap_roots(a, b)
        if all(admitted(frame, parents) for frame in path.vertices):
            assert all(frame[i] == rows[i] for frame in path.vertices for i in internal_sites)
            assert all(distance(frame, branches) == distance(rows, branches) for frame in path.vertices)
            allowed.add((a, b))
    assert allowed == expected
    return len(allowed)


def replay(depth, reverse=False):
    prior = anchored(depth)
    names = ['R'] + sorted(prior.keys() - {'R'}, reverse=reverse)
    k = len(prior['R'])
    def encode(x):
        return k - 1 - x if reverse else x

    start = tuple(frozenset(encode(x) for x in prior[s]) for s in names)

    @lru_cache(None)
    def inspect(rows):
        views = columns(rows)
        compatible = all_completions(dict(zip(names, rows)))
        options = []
        reads = []
        for tree in compatible:
            receiver, branches = branches_at(names, tree)
            assert names[receiver] == 'P1' and {names[i] for i in branches} == {'H', 'P2'}
            parents = layout(names, tree)
            swaps = check_swaps(rows, parents, branches)
            options.append(stock_options(names, views, tree))
            reads.append((len(rows[receiver]), distance(rows, branches), swaps))
        assert all(v == options[0] for v in options)
        assert all(v == reads[0] for v in reads)
        return options[0], reads[0]

    source_options, initial = inspect(start)
    assert set(source_options) == {('T', encode(0)), ('T', encode(1))}
    records = []
    stages = [start]
    for cut in (0, 1):
        event = ('T', encode(cut))
        options = source_options
        trace = []
        while options:
            s, x = event
            assert x == encode(cut)
            after, trigger = options[s, x]
            rows = holdings(after, len(names))
            stages.append(rows)
            options, read = inspect(rows)
            assert len(options) <= 1
            trace.append(dict(write=s, distance=read[1], own_count=read[0], trigger=trigger))
            if options:
                event, = options
        writes = [f'P{j}' for j in range(depth, 0 if cut else 1, -1)]
        assert [r['write'] for r in trace] == ['T'] + writes
        arrival = 1 + writes.index('P2')
        shift = 1 if cut == 0 else -1
        assert all(r['distance'] == initial[1] + (shift if i >= arrival else 0)
                   for i, r in enumerate(trace))
        assert trace[arrival]['own_count'] == initial[0]
        assert trace[arrival]['trigger'] == (cut == 0)
        assert initial[1] == 3 * depth + 1
        records.append(trace)
    result = dict(depth=depth, sites=len(names), initial_distance=initial[1],
                  initial_receiver_size=initial[0], swaps_per_state=initial[2],
                  cut_zero=records[0], cut_one=records[1])
    return names, stages, result


def exhaustive_depth_two(names, stages):
    """Independent bit-set admission, across every named state on the initial tree."""
    tree, = all_completions(dict(zip(names, stages[0])))
    parents = layout(names, tree)
    groups = leaf_groups(parents)
    siblings = {p for g in groups for p in combinations(g, 2)}
    order = set()
    for i in range(1, len(names)):
        v = parents[i]
        while v >= 0:
            order.add(tuple(sorted((i, v))))
            v = parents[v]
    pairs = [p for p in combinations(range(1, len(names)), 2) if p not in order]
    state_stage = {}
    for j, stage in enumerate(stages):
        base = [sum(1 << x for x in row) for row in stage]
        choices = [list(permutations(base[i] for i in g)) for g in groups]
        for presentation in product(*choices):
            r = base.copy()
            for group, values in zip(groups, presentation):
                for i, v in zip(group, values):
                    r[i] = v
            key = tuple(r)
            assert key not in state_stage
            state_stage[key] = j
    swaps = withdrawals = 0
    stage_edges = Counter()
    for state, j in state_stage.items():
        supported = [0] * len(names)
        for i in range(1, len(names)):
            supported[parents[i]] |= state[i]
        for a, b in pairs:
            accepted = (state[a] != state[b]
                        and not (state[a] & ~state[parents[b]] or state[b] & ~state[parents[a]]
                                 or supported[a] & ~state[b] or supported[b] & ~state[a]))
            assert accepted == ((a, b) in siblings)
            if accepted:
                nxt = list(state)
                nxt[a], nxt[b] = nxt[b], nxt[a]
                assert state_stage[tuple(nxt)] == j
                swaps += 1
        for i in range(1, len(names)):
            removable = state[i] & ~supported[i] if state[i].bit_count() > 1 else 0
            while removable:
                bit = removable & -removable
                nxt = list(state)
                nxt[i] ^= bit
                target = state_stage[tuple(nxt)]
                stage_edges[j, target] += 1
                withdrawals += 1
                removable ^= bit
    counts = Counter(state_stage.values())
    assert set(counts.values()) == {6912} and len(counts) == 6
    assert (swaps, withdrawals) == (663552, 34560)
    assert set(stage_edges) == {(0,1),(1,2),(0,3),(3,4),(4,5)}
    assert set(stage_edges.values()) == {6912}
    return dict(physical_states=len(state_stage), states_per_stage=dict(counts),
                directed_exchanges=swaps, directed_withdrawals=withdrawals,
                stage_edges=[list(pair) for pair in sorted(stage_edges)])


def interrupted_control(depth, erase_reference):
    prior = anchored(depth)
    if erase_reference:
        carrier, partner, propagation = 'W', 'Q5', ['H']
    else:
        carrier, partner = f'L{depth}_0', f'L{depth}_1'
        propagation = [f'P{i}' for i in range(depth, 0, -1)]
    # Fix a presentation in which the carrier acquires the first new entry.
    names = ['R', carrier] + sorted(prior.keys() - {'R', carrier})
    tree, = all_completions(prior)
    parents = layout(names, tree)
    _, branches = branches_at(names, tree)
    start = tuple(prior[s] for s in names)
    path = ExchangePath(start)
    path.swap_roots(names.index(carrier), names.index(partner))
    assert all(admitted(r, parents) for r in path.vertices)
    rows = path.vertices[1]
    assert rows[names.index(carrier)] == prior[carrier] | prior[partner]
    x, = prior[carrier]

    def withdraw(state, s, label, receipts):
        receipt = atom.atomic(parents, columns(state), label, names.index(s))
        atom_verifier.verify_atomic(receipt)
        assert receipt['h_before'] == receipt['h_after'] == 4
        if names[receipt['parent']] == 'P1':
            receipts.append((receipt['tau_before'], receipt['tau_after'], receipt['trigger']))
        return holdings(receipt['after'], len(names))

    assert all(atom.h(parents, columns(frame)) == 4 for frame in (start, rows))
    false_at_p1 = []
    false_path = [start, rows]
    for s in [carrier] + propagation:
        rows = withdraw(rows, s, x, false_at_p1)
        false_path.append(rows)
    true_at_p1 = []
    signal = 0 if erase_reference else 1
    final_level = 2 if erase_reference else 1
    true_sites = ['T'] + [f'P{i}' for i in range(depth, final_level - 1, -1)]
    true_path = [start]
    for s in true_sites:
        true_path.append(withdraw(true_path[-1], s, signal, true_at_p1))
    assert false_at_p1 == true_at_p1 == [(3, 4, True) if erase_reference else (3, 3, False)]
    star_check = None
    if not erase_reference:
        # Compare the entire receiver row and its four individual child rows.
        # Removing repeats retains exactly the local events a clock-free reader sees.
        receiver = names.index('P1')
        star = [receiver] + [i for i, p in enumerate(parents) if p == receiver]

        def local_history(frames, exchange_names):
            result = []
            for frame in frames:
                local = tuple(frame[i] for i in star)
                if exchange_names:
                    translate = {x: 1, 1: x}
                    local = tuple(frozenset(translate.get(v, v) for v in r) for r in local)
                if not result or local != result[-1]:
                    result.append(local)
            return result

        assert local_history(true_path, False) == local_history(false_path, True)
        assert len(local_history(true_path, False)) == 3
        assert all(frame[names.index('T')] == {0, 1} for frame in false_path)
        assert true_path[-1][names.index('T')] == {0}
        star_check = dict(fixed_label_transposition=[1, x], visible_distinct_frames=3,
                          genuine_terminal_tip=[0], control_tip=[0, 1])
    assert rows[names.index('T')] == {0, 1}
    assert distance(rows, branches) == distance(start, branches) + (1 if erase_reference else -1)
    return dict(abandoned_exchange=[carrier, partner], erased_label=x,
                withdrawals=[carrier] + propagation, tip=sorted(rows[names.index('T')]),
                baseline=distance(start, branches), final_distance=distance(rows, branches),
                anonymous_star_history=star_check,
                genuine_and_control_p1_cover_receipt=false_at_p1[0])


def main():
    panel = []
    for d in (2, 3, 4):
        names, stages, result = replay(d)
        panel.append(result)
        assert replay(d, reverse=True)[2] == result
        if d == 2:
            census = exhaustive_depth_two(names, stages)
    print(json.dumps(dict(panel=panel, full_depth_two=census,
                          interrupted_controls={d: [interrupted_control(d, b) for b in (False, True)]
                                                for d in (2, 3, 4)},
                          reversed_presentations_match=True), sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
