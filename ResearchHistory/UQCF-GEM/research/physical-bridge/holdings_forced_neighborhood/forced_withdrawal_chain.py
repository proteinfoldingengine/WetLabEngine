"""Enumerate all stock withdrawals on a family whose capped tree is decoded from its rows."""
import json

from replay import atom, atom_verifier, block_partitions, parent_assignments, root_of


def fixture(depth):
    rows = {}
    for level in range(depth + 1):
        name = 'R' if level == 0 else f'P{level}'
        rows[name] = frozenset({0, 1} | set(range(2 + 3 * level, 5 + 3 * depth)))
        for j in range(3):
            rows[f'L{level}_{j}'] = frozenset({2 + 3 * level + j})
    rows['T'] = frozenset({0, 1})
    return rows


def infer(rows):
    """Prove uniqueness when four maximal subrows exhaust each parent's slots."""
    top = root_of(rows)
    edges = {}

    def visit(parent, below):
        if not below:
            return
        maximal = {s for s in below if not any(rows[s] < rows[t] for t in below)}
        assert len(maximal) == 4
        subtrees = {child: set() for child in maximal}
        for s in below - maximal:
            owner, = [child for child in maximal if rows[s] < rows[child]]
            subtrees[owner].add(s)
        for child, rest in subtrees.items():
            edges[child] = parent
            visit(child, rest)

    visit(top, set(rows) - {top})
    assert set(edges) == set(rows) - {top}
    return edges


def audit(depth, reverse=False):
    prior = fixture(depth)
    edges = infer(prior)
    names = ['R'] + sorted(edges, reverse=reverse)
    labels = sorted(prior['R'], reverse=reverse)
    parents = [-1] + [names.index(edges[s]) for s in names[1:]]
    start = tuple(tuple(i for i, s in enumerate(names) if x in prior[s]) for x in labels)
    paths = []
    checked = 0
    frames = set()
    generic_checks = 0

    def successors(h):
        nonlocal checked, generic_checks
        rows = {s: frozenset(x for x, column in zip(labels, h) if i in column)
                for i, s in enumerate(names)}
        assert infer(rows) == edges
        if depth <= 2:
            expected = {tuple(sorted(edges.items()))}
            assert parent_assignments(rows, 4) == expected == block_partitions(rows, 4)
            generic_checks += 1
        frames.add(h)
        choices = {}
        for i, name in enumerate(names):
            for j, label in enumerate(labels):
                try:
                    receipt = atom.atomic(parents, h, j, i)
                except ValueError as exc:
                    assert str(exc) in ('leaf', 'non-leaf', 'same union')
                    continue
                delta, trigger = atom_verifier.verify_atomic(receipt)
                assert (delta, trigger) == (0, False)
                assert receipt['tau_before'] == receipt['tau_after'] == 4
                assert receipt['h_before'] == receipt['h_after'] == 4
                checked += 1
                choices[name, label] = tuple(map(tuple, receipt['after']))
        return choices

    choices = successors(start)
    assert set(choices) == {('T', 0), ('T', 1)}
    branch_starts = [choices['T', x] for x in (0, 1)]
    ends = []
    histories = []
    for x, h in enumerate(branch_starts):
        path = []
        history = [h]
        while True:
            allowed = successors(h)
            if not allowed:
                break
            (event, h), = allowed.items()
            path.append(event)
            history.append(h)
        assert path == [(f'P{i}', x) for i in range(depth, 0, -1)]
        paths.append(path)
        ends.append(h)
        histories.append(history)
    diffs = lambda a, b: {s for i, s in enumerate(names) if any(
        (i in v) != (i in w) for v, w in zip(a, b))}
    assert diffs(*branch_starts) == {'T'}
    assert diffs(*ends) == {'T'} | {f'P{i}' for i in range(1, depth + 1)}
    for left, right in zip(*histories):
        swapped = list(left)
        a, b = labels.index(0), labels.index(1)
        swapped[a], swapped[b] = swapped[b], swapped[a]
        assert tuple(swapped) == right
    if depth == 1:
        # With the bound lifted, the star is another compatible initial tree.
        assert tuple(sorted((s, 'R') for s in edges)) in parent_assignments(prior, len(edges))
        same = atom.factor(parents, branch_starts[0], branch_starts[0])
        assert same['steps'] == [] and atom_verifier.verify_factor(same)
    for leaf_label, end in enumerate(ends):
        # The final states are stable. At every changed receiver the other
        # signal label is still present, giving an exact local readout.
        for s in diffs(*ends):
            i = names.index(s)
            assert {x for x in (0, 1) if i in end[labels.index(x)]} == {1 - leaf_label}
    assert len(frames) == 1 + 2 * (depth + 1) and checked == len(frames) - 1
    return dict(depth=depth, sites=len(names), labels=len(labels),
                states=len(frames), verified_edges=checked,
                all_withdrawals_preserve_height_four=True, stock_trigger_count=0,
                general_tree_cross_checks=generic_checks,
                forced_followons_per_cut=depth,
                terminal_receiver_records_differ=depth, post_cut_paths=paths)


def main():
    panel = [audit(depth) for depth in (1, 2, 3, 4)]
    for rec in panel:
        assert rec == audit(rec['depth'], reverse=True)
    print(json.dumps(dict(reference=panel, reversed_label_and_site_order_matches=True),
                     sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
