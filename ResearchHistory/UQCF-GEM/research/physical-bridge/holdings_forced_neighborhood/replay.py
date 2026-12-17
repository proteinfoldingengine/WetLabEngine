"""Infer unordered tree completions, then replay the historical rules on them."""
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
import json
import sys

DEMOS = Path(__file__).resolve().parents[3] / 'demos'
sys.path.insert(0, str(DEMOS / 'v16.53-four-child-boundary'))
sys.path.insert(0, str(DEMOS / 'v16.26-consistency-increment-law'))
import engine as atom
import verify as atom_verifier
import producer
import verifier


def holdings(y):
    rows = dict(R=range(9), A=(0,1,2,3,4,8), B=(0,1,5,6,7,8), C=(2,4,5,7),
                D=(3,6), E=(1,2), F=(2,3), G=(3,4), H=(1,5),
                I=(5,6), J=(6,7), X=(0,1), Y=y)
    return {site: frozenset(row) for site, row in rows.items()}


def root_of(rows):
    assert len(set(rows.values())) == len(rows)
    universe = frozenset.union(*rows.values())
    root, = [site for site, row in rows.items() if row == universe]
    return root


def parent_assignments(rows, cap):
    """Distinct holdings force strict inclusion and therefore preclude cycles."""
    root = root_of(rows)
    others = list(rows.keys() - {root})
    choices = [[p for p in rows if rows[v] < rows[p]] for v in others]
    answers = set()
    for parents in product(*choices):
        if all(2 <= n <= cap for n in Counter(parents).values()):
            answers.add(tuple(sorted(zip(others, parents))))
    return answers


def block_partitions(rows, cap):
    """Independent exact cover of every nonroot by disjoint child blocks."""
    root = root_of(rows)
    remaining = frozenset(rows.keys() - {root})
    blocks = {}
    for p, row in rows.items():
        below = [v for v in remaining if v != p and not (rows[v] - row)]
        if len(below) >= 2:
            blocks[p] = [()] + [c for n in range(2, min(len(below), cap) + 1)
                                for c in combinations(below, n)]
    answers = set()

    def cover(parents, available, edges):
        if not parents:
            if not available:
                answers.add(tuple(sorted(edges)))
            return
        p, *rest = parents
        for children in blocks[p]:
            if available.issuperset(children):
                cover(rest, available.difference(children), edges + [(c, p) for c in children])
    # Leave the root to last: its direct children must be exactly the residual sites.
    parents = list(blocks.keys() - {root})
    cover(parents + [root], remaining, [])
    return answers


def serialize(edges, rows, upper, reversed_children):
    root = root_of(rows)
    names, parents = [], []

    def visit(site, parent):
        index = len(names)
        names.append(site)
        parents.append(parent)
        children = [v for v, p in edges if p == site]
        if site == root:
            children = sorted(children, key=upper.index)
        else:
            children = sorted(children, reverse=reversed_children)
        return tuple(visit(child, index) for child in children)

    shape = visit(root, -1)
    assert set(names) == set(rows)
    return shape, names, parents


def native_run(edges, rows, upper, reversed_children, palette, detail=False):
    shape, names, parents = serialize(edges, rows, upper, reversed_children)
    initial = [sum(1 << i for i, site in enumerate(names) if label in rows[site])
               for label in palette]
    ranks = verifier.profile_check(shape, len(palette), initial)
    path = producer.normalize(initial, shape, len(palette), ranks)
    verifier.path_check(shape, len(palette), ranks, path, initial,
                        verifier.model(shape, ranks, len(palette))[2])
    moves = []
    for before, after in zip(path, path[1:]):
        changes = [(names[i], label, bool(new & (1 << i)))
                   for label, old, new in zip(palette, before, after)
                   for i in range(len(names)) if (old ^ new) & (1 << i)]
        move, = changes
        moves.append(move)
    end_x = [label for label, z in zip(palette, path[-1]) if z & (1 << names.index('X'))]
    result = dict(endpoint_X=sorted(end_x), edits_X=[m[1:] for m in moves if m[0] == 'X'])
    if detail:
        views = [[i for i in range(len(names)) if mask & (1 << i)] for mask in initial]
        legality = {}
        for site in ('A', 'B'):
            try:
                receipt = atom.atomic(parents, views, palette.index(0), names.index(site))
            except ValueError as exc:
                legality[site] = str(exc)
            else:
                atom_verifier.verify_atomic(receipt)
                legality[site] = 'accepted'
        internal_names = [name for name, children in zip(names, producer.layout(shape)) if children]
        result.update(cut_zero=legality, profile=dict(zip(internal_names, ranks)),
                      frames=len(path), physical_edits=moves)
    return result


def main():
    arms = {'two': (8,2), 'five': (8,5), 'ambiguous': (8,)}
    trees, completion_counts = {}, {}
    for arm, y in arms.items():
        rows = holdings(y)
        completion_counts[arm] = {}
        for cap in (4, 5, 12):
            by_parent = parent_assignments(rows, cap)
            assert by_parent == block_partitions(rows, cap)
            completion_counts[arm][cap] = len(by_parent)
            if cap == 4:
                trees[arm] = sorted(by_parent)
        # A simultaneous relabeling and reordering of every input site and label.
        pairs = list(rows)[::-1]
        rename = {name: str(i) for i, name in enumerate(pairs)}
        shuffled = {rename[s]: frozenset(8-l for l in rows[s]) for s in pairs}
        expected = {tuple(sorted((rename[s], rename[p]) for s, p in e)) for e in trees[arm]}
        assert parent_assignments(shuffled, 4) == expected
    assert [len(trees[k]) for k in arms] == [1, 1, 2]
    assert set(trees['ambiguous']) == {trees['two'][0], trees['five'][0]}
    for arm, parent_x in [('two','B'), ('five','A')]:
        assert dict(trees[arm][0])['X'] == parent_x

    detailed = {}
    panel = []
    labels = tuple(range(9))
    for upper in permutations('ABCD'):
        for reverse_children, reverse_labels in product((False, True), repeat=2):
            palette = labels[::-1] if reverse_labels else labels
            key = dict(root_order=''.join(upper), reverse_children=reverse_children,
                       reverse_labels=reverse_labels)
            reference = upper == tuple('ABCD') and not reverse_children and not reverse_labels
            pair = {}
            for arm in ('two', 'five'):
                rec = native_run(trees[arm][0], holdings(arms[arm]), upper, reverse_children,
                                 palette, detail=reference)
                if reference:
                    detailed[arm] = rec
                pair[arm] = {k: rec[k] for k in ('endpoint_X', 'edits_X')}
            panel.append(dict(**key, outcomes=pair))
    assert detailed['two']['cut_zero'] == {'A':'accepted','B':'non-leaf'}
    assert detailed['five']['cut_zero'] == {'A':'non-leaf','B':'accepted'}
    counts = {k:sum(r['outcomes']['two'][k] != r['outcomes']['five'][k] for r in panel)
              for k in ('endpoint_X','edits_X')}
    return dict(completion_counts=completion_counts, recovered_edges=trees,
                references=detailed, paired_presentations=len(panel), differing_at_X=counts,
                panel=panel)


if __name__ == '__main__':
    print(json.dumps(main(), indent=2, sort_keys=True))
