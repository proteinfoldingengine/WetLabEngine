"""Compare all matched visits, irrespective of the number of differing initial cells."""
import json
import sys
from collections import Counter, defaultdict
from itertools import combinations, product

from common import certified, prepared, producer, verifier, moves_and_priors, originals
from reader import token_replay

TREES = dict(verifier.SHAPES, balanced=(verifier.B, verifier.B))
LABELS = tuple(range(1, 8))


def generated(shape):
    tree = TREES[shape]
    ch, parents, _ = verifier.topology(tree)
    # Visit sites in parent-before-child order. The root holds all three labels.
    def extend(rows):
        if len(rows) == len(ch):
            yield tuple(rows)
            return
        for row in LABELS:
            if row & ~rows[parents[len(rows)]] == 0:
                yield from extend(rows + [row])
    for num, rows in enumerate(extend([7])):
        state = [sum(1 << v for v, mask in enumerate(rows) if mask & (1 << j)) for j in range(3)]
        q = verifier.profile_check(tree, 3, state)
        if shape == 'A' and q[0] == 2:
            continue
        try:
            path = producer.normalize(state, tree, 3, q)
            error = None
        except producer.ConstructionFailure as exc:
            path, error = exc.path, str(exc.original)
        yield num, shape, tuple(q), path, error


def check_witness(a, b, key, paths, trees):
    shape, q, table, j, u, _ = key
    tree = trees[shape]
    ch, par, _ = verifier.cached_topology(tree)
    p = par[u]
    rows = []
    for case, idx, sent, prior in (a, b):
        path = paths[case]
        assert producer.normalize(path[0], tree, len(table), list(q)) == path
        verifier.path_check(tree, len(table), list(q), path, path[0], path[-1])
        triple = originals(path, idx, j, u, ch, par)
        assert triple == [sent, prior[j], sent + prior[j]]
        ids, history = token_replay(path[:idx+2], par)
        at = dict(zip(ids, history[idx]))
        sibling_mass = {}
        for child in ch[p]:
            below = {child}
            for v in ch:
                if par.get(v) in below:
                    below.add(v)
            sibling_mass[child] = sum(lab == j and owner in below for (lab, _), owner in at.items())
        rows.append(dict(case=case, index=idx, source_prior_posterior=triple, parent_grades=prior,
                         child_subtree_grades=sibling_mass, initial=path[0]))
    assert rows[0]['parent_grades'] == rows[1]['parent_grades']
    assert sum(rows[0]['child_subtree_grades'].values()) == sum(rows[1]['child_subtree_grades'].values())
    return dict(shape=shape, rank=q, pre=table, label=j, source=u, receiver=p, arms=rows,
                identical_suffix=paths[a[0]][a[1]:] == paths[b[0]][b[1]:])


def study(inputs):
    groups = defaultdict(list)
    paths = {}
    counts = Counter()
    examples = {}
    errors = Counter()
    for number, shape, q, path, error in inputs:
        counts['inputs'] += 1
        if error is not None:
            errors[error] += 1
            continue
        paths[number] = path
        ch, par, _ = verifier.cached_topology(TREES[shape])
        for idx, j, u, sent, prior in moves_and_priors(path, par, len(ch)):
            key = (shape, q, tuple(path[idx]), j, u, path[0][j])
            groups[key].append((number, idx, sent, prior))
            counts['loss_visits'] += 1
    for key, group in groups.items():
        counts['matched_visit_pairs'] += len(group) * (len(group)-1) // 2
        by_grade = defaultdict(list)
        for row in group:
            by_grade[row[2]].append(row)
        for left, right in combinations(by_grade.values(), 2):
            counts['unequal_sent'] += len(left) * len(right)
            for a, b in product(left, right):
                if a[3][key[3]] != b[3][key[3]]:
                    continue
                counts['equal_label_prior'] += 1
                if a[3] != b[3]:
                    continue
                counts['equal_all_priors'] += 1
                tags = ['equal_all_priors']
                if a[0] == b[0]:
                    tags.append('same_run')
                shape, q, _, _, u, _ = key
                _, parents, _ = verifier.cached_topology(TREES[shape])
                p = parents[u]
                sa, sb = paths[a[0]][0], paths[b[0]][0]
                mask = 0
                for col_a, col_b in zip(sa, sb):
                    mask |= col_a ^ col_b
                if not mask & (1 << p):
                    tags.append('same_initial_parent_row')
                if not mask & ((1 << p) | (1 << u)):
                    tags.append('both_initial_rows_equal')
                if paths[a[0]][a[1]:] == paths[b[0]][b[1]:]:
                    tags.append('same_suffix')
                    if 'both_initial_rows_equal' in tags:
                        tags.append('both_rows_and_suffix')
                if sa == sb:
                    tags.append('same_initial_table')
                score = (sum((x^y).bit_count() for x,y in zip(sa,sb)), a[1]+b[1], a[:2], b[:2])
                for tag in tags:
                    if tag != 'equal_all_priors':
                        counts[tag] += 1
                    if tag not in examples or score < examples[tag][0]:
                        examples[tag] = (score, a, b, key)
    for name in ('matched_visit_pairs','unequal_sent','equal_label_prior','equal_all_priors','same_run',
                 'both_rows_and_suffix','same_initial_table'):
        counts.setdefault(name, 0)
    return dict(counts=counts, errors=errors, examples={
        tag: check_witness(a,b,k,paths,TREES) for tag,(_,a,b,k) in examples.items()})


if __name__ == '__main__':
    domain = sys.argv[3]
    cohorts = {'campaign': certified, 'rank_two': prepared, 'other_ranks': lambda: generated('A'),
               'balanced': lambda: generated('balanced')}
    print(json.dumps(study(cohorts[domain]()), indent=2, sort_keys=True))
