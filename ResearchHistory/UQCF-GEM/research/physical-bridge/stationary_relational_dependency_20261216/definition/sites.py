"""Exact controls for homogeneous weighted lowering matches on existing sites."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product


def rays(edges):
    # Edge (i,j) imposes F_j psi = ratio * F_i psi. Every component
    # permits its vacuum. A consistent amplitude assignment adds one ray.
    graph = {i: [] for i in range(1, 34)}
    for (i, j), ratio in edges.items():
        assert ratio
        graph[i].append((j, ratio))
        graph[j].append((i, 1 / ratio))
    remaining = set(graph)
    answer = []
    while remaining:
        first = min(remaining)
        weights = {first: F(1)}
        todo, consistent = [first], True
        while todo:
            i = todo.pop()
            for j, ratio in graph[i]:
                target = weights[i] * ratio
                if j not in weights:
                    todo.append(j)
                    weights[j] = target
                consistent &= weights[j] == target
        remaining.difference_update(weights)
        if consistent:
            answer.append(weights)
    return answer


def direct_cycle_dimension(edges):
    # Independent elimination on ALL 512 amplitudes of sites 3 through 11.
    # Each row is one output coefficient of (F_j - ratio F_i) psi.
    pivots = {}
    for (i, j), ratio in edges.items():
        if not 3 <= i < j <= 11:
            continue
        for mask in range(512):
            row = {}
            for k, x in ((j, F(1)), (i, -ratio)):
                bit = 1 << (k - 3)
                if not mask & bit:
                    row[mask | bit] = x
            while row:
                k = min(row)
                scale = row[k]
                if k not in pivots:
                    pivots[k] = {m: v / scale for m, v in row.items()}
                    break
                for m, v in pivots[k].items():
                    row[m] = row.get(m, 0) - scale*v
                    if not row[m]:
                        del row[m]
    return 512 - len(pivots)


def without(edges, missing):
    return {edge: r for edge, r in edges.items() if edge != missing}


def run():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    left, right = range(1, 17), range(17, 34)
    edges = {(i, i+1): F(i+1, i) for i in range(1, 33) if i != 16}
    expected = [{i: F(i, g.start) for i in g} for g in (left, right)]
    assert len(edges) == 31 and rays(edges) == expected
    joins = 0
    for i, j in product(left, right):
        assert rays(edges | {(i, j): F(j, i)}) == [{k: F(k) for k in range(1, 34)}]
        joins += 1
    assert joins == 272
    chords = 0
    for h, group in enumerate((left, right)):
        for i, j in combinations(group, 2):
            if (i, j) in edges:
                continue
            assert rays(edges | {(i, j): F(j, i)}) == expected
            assert rays(edges | {(i, j): F(2*j, i)}) == [expected[1-h]]
            chords += 1
    assert chords == 225
    print("33 sites | 31 matches | 272 joins | 225 chords each at kappa 1 and 2")

    chord, center, split = (3, 11), (8, 9), (24, 25)
    base = without(edges, split)
    aligned = base | {chord: F(11, 3)}
    changed = base | {chord: F(22, 3)}
    degree = Counter(i for pair in changed for i in pair)
    assert [e for e in changed if all(degree[i] == 3 for i in e)] == [chord]
    # After removing that unique chord, the 16-site path has one middle edge.
    for paths in (edges, base):
        assert [e for e in paths if e[1] in left and
                sorted(len(set(r) & set(left)) for r in rays(without(paths, e))
                       if set(r) & set(left)) == [8, 8]] == [center]
    assert rays(aligned) == rays(base)
    assert rays(changed) == rays(base)[1:]
    assert list(map(len, rays(changed))) == [8, 9]
    assert 2**len(rays(edges)) == 2**len(rays(changed)) == 4
    # The vacuum is always available. Each active component on this pair
    # adds a local singleton direction with these two amplitudes.
    def pair_rays(graph):
        return [tuple(w.get(i, 0) for i in center) for w in rays(graph)
                if set(center).intersection(w)]
    assert pair_rays(edges) == pair_rays(aligned) == [(F(8), F(9))]
    assert pair_rays(changed) == []
    for graph in (edges, changed):
        assert graph[center] == F(9, 8)
        assert 2**len(rays(without(graph, center))) == 8
    assert [direct_cycle_dimension(g) for g in
            (aligned, changed, without(changed, center))] == [2, 1, 2]
    print("Edge 8-9 | global dimensions 4,4 | after deletion 8,8 | local spans 2,1")
    print("Nine-site direct elimination | aligned 2 | inconsistent 1 | reopened 2")


if __name__ == "__main__":
    run()
