"""Exhaust all small two-role endpoint tables using projected integer sources as an oracle."""
from collections import Counter
from itertools import combinations_with_replacement, product
import json


def distributions(sites):
    for total in range(3):
        for units in combinations_with_replacement(sites, total):
            yield tuple(units.count(v) for v in sites)


def check(parent):
    sites = tuple(range(len(parent)))
    full = frozenset(sites)
    views = [frozenset(v for v in sites if mask >> v & 1) for mask in range(1, 1 << len(sites), 2)]
    views = [view for view in views if all(parent[v] in view for v in view if v)]
    tables = [(x, y) for x, y in product(views, repeat=2) if x | y == full]
    grades = list(distributions(sites))

    def nearest(v, view):
        while v not in view:
            v = parent[v]
        return v

    def projection(grade, view):
        result = [0] * len(sites)
        for v in sites:
            result[nearest(v, view)] += grade[v]
        return tuple(result)

    def closure(grade):
        core = {0}
        for v in sites:
            if grade[v]:
                while v not in core:
                    core.add(v)
                    v = parent[v]
        return frozenset(core)

    # Each goal is obtained by actually projecting one common source. A compatible
    # source on the covered carrier has integral subtree totals for integral marginals.
    goals = {}
    for x, y in tables:
        for grade in grades:
            key = projection(grade, x), projection(grade, y)
            goals.setdefault(key, set()).add((x, y))

    counts = Counter()
    for gx, gy in product(grades, repeat=2):
        cx, cy = closure(gx), closure(gy)
        core = cx | cy
        eligible = [frozenset(v for v in sites if nearest(v, core) in ci) for ci in (cx, cy)]
        ends = goals.get((gx, gy), set())
        feasible = any(projection(g, cx) == gx and projection(g, cy) == gy
                       for g in grades if not any(g[v] for v in full - core))
        for x, y in tables:
            if not (cx <= x and cy <= y):
                continue
            assert bool(ends) == feasible
            counts['covered_starts'] += 1
            if not ends:
                continue
            counts['silent_feasible'] += 1
            compulsory = full - ((x & eligible[0]) | (y & eligible[1]))
            losses = len(x - eligible[0]) + len(y - eligible[1])
            mandatory_sites = set(full)
            costs = []
            for a, b in ends:
                # Grow to the union with this goal, then trim. Each differing
                # incidence is changed once and every removed incidence has grade zero.
                mandatory_sites.intersection_update((a-x) | (b-y))
                costs.append((len(a-x) + len(b-y), len(x-a) + len(y-b)))
            assert mandatory_sites == compulsory
            assert min(g for g, _ in costs) == len(compulsory)
            assert min(l for _, l in costs) == losses
            assert (len(compulsory), losses) in costs
            if compulsory:
                counts['gain_required'] += 1
            if losses:
                counts['loss_required'] += 1
    return dict(parent=parent, **counts)


if __name__ == '__main__':
    shapes = [(-1,), (-1, 0), (-1, 0, 0), (-1, 0, 1), (-1, 0, 0, 0),
              (-1, 0, 0, 1), (-1, 0, 1, 1), (-1, 0, 1, 2)]
    print(json.dumps([check(shape) for shape in shapes], indent=2))
