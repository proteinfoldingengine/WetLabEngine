"""Check a receiver's label-count readout across every compatible tree and withdrawal."""
from functools import lru_cache
from itertools import combinations
import json

from forced_withdrawal_chain import fixture
from replay import atom, atom_verifier


def anchored(depth):
    rows = fixture(depth)
    extra = len(rows['R'])
    # Replace one private singleton attached to P1 by a four-leaf reference.
    # Only this reference shares signal label 0 with the propagation branch.
    rows['H'] = rows.pop('L1_0') | {0, extra, extra + 1}
    rows['W'] = frozenset({0})
    for x in (5, extra, extra + 1):
        rows[f'Q{x}'] = frozenset({x})
    for s in ('R', 'P1'):
        rows[s] |= {extra, extra + 1}
    return rows


def all_completions(rows):
    # Equal singleton rows can occur. Neither can be a parent, since each
    # has at most one possible child and inherited arity excludes unary sites.
    names = sorted(rows)
    root, = [s for s in names if rows[s] == frozenset.union(*rows.values())]
    candidates = [p for p in names if sum(
        s != p and rows[s] <= rows[p] for s in names) >= 2]
    choices = {s: [p for p in candidates if s != p and rows[s] <= rows[p]]
               for s in names if s != root}
    assert all(rows[s] < rows[p] for s, ps in choices.items() for p in ps)
    sites = sorted(choices, key=lambda s: (len(choices[s]), -len(rows[s]), s))
    counts = dict.fromkeys(candidates, 0)
    links = {}
    result = []

    def visit(index):
        if index == len(sites):
            if 1 not in counts.values():
                result.append(tuple(sorted(links.items())))
            return
        s = sites[index]
        for p in choices[s]:
            if counts[p] == 4:
                continue
            counts[p] += 1
            links[s] = p
            visit(index + 1)
            counts[p] -= 1
            del links[s]

    visit(0)
    assert result
    return sorted(result)


def child_block_trees(rows):
    """Independent exact cover, including equal rows; assign child blocks per parent."""
    root, = [p for p in rows if all(r <= rows[p] for r in rows.values())]
    nonroot = set(rows) - {root}
    pools = {p: {s for s in nonroot if s != p and rows[s] <= rows[p]} for p in rows}
    # A potential cycle would require equal holdings. Here every row in a
    # repeated group could have at most one child and thus cannot be internal.
    assert all(len(pools[p]) <= 1 for p in rows for s in pools[p] if rows[p] == rows[s])
    internals = sorted((p for p in nonroot if len(pools[p]) >= 2),
                       key=lambda p: (len(pools[p]), p))
    trees = set()

    def assign(index, free, edges):
        if index == len(internals):
            if 2 <= len(free) <= 4 and free <= pools[root]:
                trees.add(tuple(sorted(edges + [(s, root) for s in free])))
            return
        parent = internals[index]
        assign(index + 1, free, edges)
        possible = sorted(free & pools[parent])
        for arity in range(2, min(4, len(possible)) + 1):
            for block in combinations(possible, arity):
                assign(index + 1, free.difference(block), edges + [(s, parent) for s in block])

    assign(0, nonroot, [])
    return trees


def stock_options(names, h, tree):
    parent = dict(tree)
    parents = [-1] + [names.index(parent[s]) for s in names[1:]]
    allowed = {}
    for i, s in enumerate(names):
        for x in range(len(h)):
            try:
                receipt = atom.atomic(parents, h, x, i)
            except ValueError as exc:
                assert str(exc) in ('leaf', 'non-leaf', 'same union')
                continue
            delta, trigger = atom_verifier.verify_atomic(receipt)
            assert delta == 0 and receipt['h_after'] == receipt['h_before'] == 4
            allowed[s, x] = (tuple(map(tuple, receipt['after'])), trigger)
    return allowed


def depth_one_control():
    rows = anchored(1)
    rows['T'] -= {1}
    names = ['R'] + sorted(rows.keys() - {'R'})
    h = tuple(tuple(i for i, s in enumerate(names) if x in rows[s]) for x in sorted(rows['R']))
    trees = all_completions(rows)
    options = [set(stock_options(names, h, tree)) for tree in trees]
    common = set.intersection(*options)
    union = set.union(*options)
    assert len(trees) == 5
    assert common == {('P1', 1)} and union == common | {('H', j) for j in (5, 8, 9)}
    return dict(after_loss_of_one_compatible_trees=len(trees), common_moves=sorted(common),
                all_moves_across_trees=sorted(union))


def audit(depth):
    prior = anchored(depth)
    names = ['R'] + sorted(prior.keys() - {'R'})
    labels = sorted(prior['R'])
    start = tuple(tuple(i for i, s in enumerate(names) if x in prior[s]) for x in labels)

    def decode(h):
        return {s: frozenset(x for x in labels if i in h[x]) for i, s in enumerate(names)}

    @lru_cache(None)
    def graph(h):
        rows = decode(h)
        trees = all_completions(rows)
        if depth == 2:
            assert set(trees) == child_block_trees(rows)
        expected_trees = 2 if rows['T'] == rows['W'] else 1
        assert len(trees) == expected_trees
        if len(trees) == 2:
            a, b = map(dict, trees)
            assert {s for s in a if a[s] != b[s]} == {'T', 'W'}
            assert a['T'] == b['W'] and a['W'] == b['T']
        checks = []
        for tree in trees:
            checks.append(stock_options(names, h, tree))
        assert all(check == checks[0] for check in checks)
        return checks[0], len(trees)

    initial, count = graph(start)
    assert count == 1 and set(initial) == {('T', 0), ('T', 1)}
    results = []
    for loss in (0, 1):
        h, tr = initial['T', loss]
        flagged = ['T'] if tr else []
        path = []
        tree_counts = []
        receiver_sizes = []
        while True:
            allowed, count = graph(h)
            tree_counts.append(count)
            receiver_sizes.append(len(decode(h)['P1']))
            if not allowed:
                break
            ((s, label), (h, tr)), = allowed.items()
            assert label == loss
            path.append(s)
            if tr:
                flagged.append(s)
        expected = [f'P{i}' for i in range(depth, 0 if loss else 1, -1)]
        assert path == expected
        assert flagged == ([] if loss else [path[-1] if path else 'T'])
        receiver = decode(h)['P1']
        assert receiver == prior['P1'] - ({1} if loss == 1 else set())
        assert receiver_sizes[:-1] == [len(prior['P1'])] * (len(receiver_sizes) - 1)
        results.append(dict(cut_label=loss, receiver_size=len(receiver),
                            receiver_sizes_after_cut=receiver_sizes,
                            receiver_signal_labels=sorted(receiver & {0, 1}),
                            forced_sites=path, flagged_sites=flagged, tree_counts=tree_counts))
    assert results[0]['receiver_size'] == results[1]['receiver_size'] + 1
    return dict(depth=depth, sites=len(names), labels=len(labels), initial_receiver_size=len(prior['P1']),
                complete_states=graph.cache_info().currsize, arms=results)


if __name__ == '__main__':
    print(json.dumps(dict(panel=[audit(d) for d in (2, 3, 4)],
                          depth_one_control=depth_one_control()), sort_keys=True, indent=2))
