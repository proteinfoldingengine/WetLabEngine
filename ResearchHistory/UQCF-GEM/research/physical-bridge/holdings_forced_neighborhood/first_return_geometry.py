"""Shortest primitive excursions between exact assignments in a saturated sibling group."""
from collections import Counter, deque
from functools import lru_cache
from itertools import combinations, permutations, product
import json

from exchange_boundary import native_errors
from write import clone_verifier


def cycles(target):
    seen = set()
    result = []
    for i in range(len(target)):
        if i in seen:
            continue
        cycle = []
        j = i
        while j not in seen:
            cycle.append(j)
            seen.add(j)
            j = target[j]
        if len(cycle) > 1:
            result.append(cycle)
    return result


def excursion(target):
    """Start with identity holdings. Carry the unused label through each later cycle."""
    m = len(target)
    order = cycles(target)
    rows = [frozenset({i}) for i in range(m)]
    path = [tuple(rows)]

    def replace(i, x):
        old, = rows[i]
        assert old != x
        rows[i] = frozenset({old, x})
        path.append(tuple(rows))
        rows[i] = frozenset({x})
        path.append(tuple(rows))

    first = order[0]
    hole = first[0]
    replace(hole, target[hole])
    for cycle in order[1:]:
        pivot = cycle[0]
        replace(pivot, hole)
        for i in reversed(cycle[1:]):
            replace(i, target[i])
        replace(pivot, target[pivot])
    for i in reversed(first[1:]):
        replace(i, target[i])
    return path


def split_excursion(target, segments):
    """Group cycles into the requested number of rank excursions."""
    order = cycles(target)
    groups = [[cycle] for cycle in order[:segments - 1]] + [order[segments - 1:]]
    assert 1 <= segments <= len(order)
    labels = list(range(len(target)))
    path = [tuple(frozenset({x}) for x in labels)]
    for group in groups:
        local_target = list(range(len(target)))
        for cycle in group:
            for i in cycle:
                local_target[i] = target[i]
        for frame in excursion(local_target)[1:]:
            path.append(tuple(frozenset(labels[x] for x in row) for row in frame))
        labels = [next(iter(row)) for row in path[-1]]
    return path


def stock_path(path, segments):
    m = len(path[0])
    nodes = [list(range(1, m + 1))] + [[] for _ in range(m)]
    frames = [(frozenset(range(m)),) + frame for frame in path]
    assert not native_errors(frames, nodes, {0: m})
    ranks = [clone_verifier.covering_number(frame) for frame in path]
    assert ranks[0] == ranks[-1] == m
    assert set(ranks) == {m - 1, m} and ranks.count(m) == segments + 1


def direct_rank(rows, m):
    return min(mask.bit_count() for mask in range(1, 1 << m) if all(x & mask for x in rows))


def neighbor_states(rows, palette_size):
    for i, row in enumerate(rows):
        for j in range(palette_size):
            updated = row ^ (1 << j)
            if updated:
                yield rows[:i] + (updated,) + rows[i + 1:]


def bfs(initial, graph, stop=frozenset()):
    queue = deque([initial])
    distance = {initial: 0}
    while queue:
        source = queue.popleft()
        for target in graph[source]:
            if target not in distance:
                distance[target] = distance[source] + 1
                if target not in stop:
                    queue.append(target)
    return distance


def small_graph(m):
    # Independent search. Admission is obtained by direct enumeration of hitting sets.
    bits = tuple(1 << i for i in range(m))
    rank = {r: direct_rank(r, m) for r in product(range(1, 1 << m), repeat=m)}
    exact = {r for r, q in rank.items() if q == m}
    admitted = {r for r, q in rank.items() if q >= m - 1}
    graph = {r: [s for s in neighbor_states(r, m) if s in admitted] for r in admitted}
    first = bfs(bits, graph, stop=exact)
    ordinary = bfs(bits, graph)
    assert set(first) == set(ordinary) == admitted
    deficient = admitted - exact
    defect_graph = {r: [s for s in graph[r] if s in deficient] for r in deficient}
    assert set(bfs(next(iter(deficient)), defect_graph)) == deficient
    # With named rows and labels, symmetry transports this distance table to every exact start.
    histogram = Counter()
    for end in exact - {bits}:
        target = tuple(x.bit_length() - 1 for x in end)
        order = cycles(target)
        moved = sum(map(len, order))
        assert ordinary[end] == 2 * moved
        assert first[end] == 2 * (moved + len(order) - 1)
        histogram[moved, len(order), ordinary[end], first[end]] += 1
    return dict(siblings=m, exact=len(exact), one_below=len(deficient),
                undirected_edges=sum(map(len, graph.values())) // 2,
                distances=[dict(moved=s, cycles=c, ordinary=h, first_return=d, targets=n)
                           for (s, c, h, d), n in sorted(histogram.items())])


def three_cycle_lower_control():
    """Independently exclude shorter six-row paths at one and two excursions."""
    m = 6
    initial = tuple(1 << i for i in range(m))
    target = tuple(1 << i for i in (1, 0, 3, 2, 5, 4))
    four_labels = [sum(1 << i for i in group) for group in combinations(range(m), m - 2)]

    @lru_cache(None)
    def is_deficient(rows):
        if any(all(row & mask for row in rows) for mask in four_labels):
            return False
        return any(x & y for x, y in combinations(rows, 2))

    @lru_cache(None)
    def can_finish(rows, remaining, permitted_returns):
        if remaining == 0:
            return False
        for after in neighbor_states(rows, m):
            if after == target:
                return True
            lower = sum((a ^ b).bit_count() for a, b in zip(after, target))
            if lower > remaining - 1:
                continue
            if is_deficient(after):
                if can_finish(after, remaining - 1, permitted_returns):
                    return True
            elif permitted_returns and len(set(after)) == m and all(row.bit_count() == 1 for row in after):
                if can_finish(after, remaining - 1, permitted_returns - 1):
                    return True
        return False

    assert not can_finish(initial, 14, 0)
    assert not can_finish(initial, 12, 1)
    return dict(rejected=[[14, 1], [12, 2]], columns=['max_edits', 'max_excursions'],
                visited_state_budget_pairs=can_finish.cache_info().currsize)


def possible_intermediate_links():
    target = (1, 0, 3, 2)
    base = excursion(target)
    links = set()
    for perm in permutations(range(4)):
        if any(perm[target[i]] != target[perm[i]] for i in range(4)):
            continue
        path = []
        for frame in base:
            moved = [None] * 4
            for i, row in enumerate(frame):
                moved[perm[i]] = frozenset(perm[j] for j in row)
            path.append(tuple(moved))
        assert path[0] == base[0] and path[-1] == base[-1]
        stock_path(path, 1)
        transient = {(i, x) for f in path for i, row in enumerate(f)
                     for x in row - base[0][i] - base[-1][i]}
        bridge, = transient
        links.add(bridge)
    assert links == {(i, j) for i in range(4) for j in range(4) if i // 2 != j // 2}
    return sorted(links)


def main():
    panel = [small_graph(m) for m in (2, 3, 4)]
    verified = {}
    for m in range(2, 7):
        total = 0
        for target in permutations(range(m)):
            order = cycles(target)
            if not order:
                continue
            for segments in range(1, len(order) + 1):
                path = split_excursion(target, segments)
                assert path[-1] == tuple(frozenset({j}) for j in target)
                assert len(path) - 1 == 2 * (sum(map(len, order)) + len(order) - segments)
                stock_path(path, segments)
                total += 1
        verified[m] = total
    print(json.dumps(dict(exhaustive_graphs=panel, stock_paths_by_sibling_count=verified,
                          double_swap_single_link_witnesses=possible_intermediate_links(),
                          three_disjoint_swaps=three_cycle_lower_control()), indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
