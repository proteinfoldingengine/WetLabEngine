"""Reproduce the finite graph checks with Python 3.10+ and no dependencies.

Run python groups37.py > groups37.check and compare with groups37.json.
Vertices are labelled. Each set partition occurs once, in order of first
appearance of its groups. No connectivity requirement is imposed on a group.
Only the matrix criterion is enumerated. The argument about arbitrary local
functions is analytic. This check does not certify any historical workflow.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json


def partitions(n):
    """Restricted growth strings with 2 through n nonempty groups."""
    def extend(prefix, largest):
        if len(prefix) == n:
            if largest:
                yield prefix
            return
        for label in range(largest + 2):
            yield from extend(prefix + (label,), max(largest, label))
    yield from extend((0,), 0)


def connected_graphs(n):
    pairs = list(combinations(range(n), 2))
    for size in range(n - 1, len(pairs) + 1):
        for selected in combinations(pairs, size):
            reached = {0}
            while True:
                count = len(reached)
                for u, v in selected:
                    if u in reached or v in reached:
                        reached.update((u, v))
                if len(reached) == count:
                    break
            if len(reached) == n:
                yield tuple((u, v, 1) for u, v in selected)


def boundary_shares(edges, group):
    """Count crossing edge weights directly, separately per destination."""
    n = len(group)
    totals = [Counter() for _ in range(max(group) + 1)]
    degree = [Counter() for _ in range(n)]
    for u, v, weight in edges:
        i, j = group[u], group[v]
        if i != j:
            totals[i][j] += weight
            totals[j][i] += weight
            degree[u][j] += weight
            degree[v][i] += weight
    shares = []
    for v, i in enumerate(group):
        ratios = {Fraction(degree[v][j], weight)
                  for j, weight in totals[i].items()}
        if len(ratios) != 1:
            return None
        shares.append(ratios.pop())
    return shares


def laplacian(n, edges):
    L = [[0] * n for _ in range(n)]
    for u, v, weight in edges:
        assert u != v and weight > 0
        L[u][u] += weight
        L[v][v] += weight
        L[u][v] -= weight
        L[v][u] -= weight
    return L


def local_solve(L, group):
    """Solve (P L P^T) X = P L, then test locality and normalization.

    Ground the last group. The remaining principal minor is positive
    definite by connectivity. Integer row operations keep all pivots exact.
    Every solution differs from the grounded one by a constant per column.
    The off-group entries in a column must admit one common shift to zero.
    """
    n, m = len(group), max(group) + 1
    blocks = [[v for v in range(n) if group[v] == i] for i in range(m)]
    B = [[sum(L[u][v] for u in block) for v in range(n)] for block in blocks]
    H = [[sum(row[v] for v in block) for block in blocks] for row in B]
    rows = [H[i][:-1] + B[i] for i in range(m - 1)]
    for j, pivot in enumerate(rows):
        assert pivot[j] > 0
        for i, row in enumerate(rows):
            if i != j and row[j]:
                rows[i] = [pivot[j] * a - row[j] * b
                           for a, b in zip(row, pivot)]
    weights = []
    for v, owner in enumerate(group):
        column = [Fraction(row[m - 1 + v], row[i])
                  for i, row in enumerate(rows)] + [Fraction(0)]
        offset = column[(owner + 1) % m]
        if any(x != offset for i, x in enumerate(column) if i != owner):
            return None
        w = column[owner] - offset
        assert all(H[i][owner] * w == B[i][v] for i in range(m))
        weights.append(w)
    assert all(sum(weights[v] for v in block) == 1 for block in blocks)
    return weights


def check(L, edges, group):
    result = local_solve(L, group)
    expected = boundary_shares(edges, group)
    assert result == expected, (edges, group, result, expected)
    return result


def controls():
    path = ((0, 1, 1), (1, 2, 1))
    cases = [
        ('path', path, (0, 1, 1), [1, 1, 0]),
        ('triangle', path + ((0, 2, 1),), (0, 1, 1),
         [1, Fraction(1, 2), Fraction(1, 2)]),
        ('weighted_triangle', ((0, 1, 2), (1, 2, 1), (0, 2, 1)),
         (0, 1, 1), [1, Fraction(2, 3), Fraction(1, 3)]),
        ('path_middle_pair', path + ((2, 3, 1),), (0, 1, 1, 2), None),
    ]
    records = {}
    for name, edges, group, expected in cases:
        solution = check(laplacian(len(group), edges), edges, group)
        assert solution == expected, (name, solution)
        records[name] = dict(edges=edges, groups=group,
                             weights=None if solution is None else list(map(str, solution)))
    # An explicit clash even without a linearity requirement. Two singleton
    # groups must report different values at the same coarse source as zero.
    phi = (1, 1, -1, -1)
    L = laplacian(4, cases[-1][1])
    J = [sum(a * b for a, b in zip(row, phi)) for row in L]
    coarse = [J[0], J[1] + J[2], J[3]]
    assert sum(phi) == 0 and coarse == [0, 0, 0] and phi[0] - phi[3] == 2
    records['path_middle_pair'].update(potential=phi, source=J,
                                        group_source=coarse, outer_contrast=2)
    return records


def enumerate_cases():
    totals = Counter()
    fields = ('cases', 'compatible', 'all_positive', 'has_zero', 'impossible')
    sizes = []
    for n, graph_count, partition_count in [(2, 1, 1), (3, 4, 4),
                                             (4, 38, 14), (5, 728, 51)]:
        groups = list(partitions(n))
        assert len(set(groups)) == len(groups) == partition_count
        seen = set()
        bins = {m: Counter(dict.fromkeys(fields, 0)) for m in range(2, n + 1)}
        for edges in connected_graphs(n):
            assert edges not in seen
            seen.add(edges)
            L = laplacian(n, edges)
            for group in groups:
                result = check(L, edges, group)
                counts = bins[1 + max(group)]
                counts['cases'] += 1
                if result is None:
                    counts['impossible'] += 1
                else:
                    assert min(result) >= 0
                    counts['compatible'] += 1
                    counts['all_positive' if min(result) > 0 else 'has_zero'] += 1
        assert len(seen) == graph_count
        combined = {key: sum(entry[key] for entry in bins.values()) for key in fields}
        assert combined['cases'] == graph_count * partition_count
        assert combined['cases'] == combined['compatible'] + combined['impossible']
        assert combined['compatible'] == combined['all_positive'] + combined['has_zero']
        totals.update(combined)
        sizes.append(dict(vertices=n, graphs=len(seen), partitions=len(groups),
                          totals=combined, by_group_count=bins))
    return dict(domain='connected simple labelled graphs, unweighted, 2 to 5 vertices',
                partitions='all set partitions with at least two groups',
                totals=totals, sizes=sizes, controls=controls())


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    print(json.dumps(enumerate_cases(), indent=2, sort_keys=True))
