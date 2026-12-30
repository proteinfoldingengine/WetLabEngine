"""Check root q = 2 for stars with indexed leaves and labels. Python 3.10+.

Enumerate actual center and leaf sets, including all possible intermediate
states at total profile deviation <= 1 in each search. No symmetry reduction.
"""
from itertools import product
from math import factorial
import json


def build(k, degrees, selected=None):
    colors = range(1, 1 << k)
    covers = sorted(colors, key=int.bit_count)

    def q(sets):
        return next(c.bit_count() for c in covers if all(c & s for s in sets))

    # A local state includes the center followed by the ordered leaves.
    stars, edges = [], []
    for m in degrees:
        by_value, ids = {}, {}
        for a in colors:
            choices = [x for x in colors if x & a == x]
            for leaves in product(choices, repeat=m):
                star = (a,) + leaves
                ids[star] = len(ids)
                by_value.setdefault(q(leaves), {}).setdefault(a, []).append(ids[star])
        graph = []
        for star in ids:
            moves = []
            for j, x in enumerate(star):
                for bit in range(k):
                    y = star[:j] + (x ^ (1 << bit),) + star[j+1:]
                    if y in ids:
                        moves.append(ids[y])
            graph.append(moves)
        stars.append((by_value, list(ids)))
        edges.append(graph)

    def states(root, h):
        pools = [star[0].get(value, {}) for star, value in zip(stars, h)]
        for row in product(*pools):
            if q(row) == root:
                yield from product(*(pool[a] for pool, a in zip(pools, row)))

    def test(h):
        target = set(states(2, h))
        capacity = sum(k-i for i in h)
        if bool(target) != (capacity >= k):
            raise AssertionError(('attainment', h))
        if not target:
            return dict(h=h, targets=0, classes=[])

        packed = [i for i, m in enumerate(degrees) if m == h[i] == k]
        can_release = sum(1 << (i+1) for i, value in enumerate(h) if value >= 2)

        def signature(x, mask):
            # Used only to evaluate resulting endpoint components.
            if capacity == k and not (mask & (1 | can_release)):
                return tuple(options[z] if degree == value else options[z][:1]
                             for (_, options), degree, value, z in zip(stars, degrees, h, x))
            return tuple(x[i] for i in packed if not mask & (1 << (i+1)))

        def compare(mask, layers):
            unseen = target.copy()
            for i, layer in enumerate(layers):
                if mask & (1 << i):
                    unseen.update(layer)
            keys = set()
            for seed in target:
                if seed not in unseen:
                    continue
                key = signature(seed, mask)
                if key in keys:
                    raise AssertionError(('split class', h, mask, seed))
                keys.add(key)
                stack = [seed]
                unseen.remove(seed)
                while stack:
                    x = stack.pop()
                    if x in target and signature(x, mask) != key:
                        raise AssertionError(('merged classes', h, mask, seed, x))
                    for i, z in enumerate(x):
                        for new in edges[i][z]:
                            y = x[:i] + (new,) + x[i+1:]
                            if y in unseen:
                                unseen.remove(y)
                                stack.append(y)
            return len(keys)

        counts = [compare(0, [])]
        expected = factorial(k)**len(packed)
        if capacity == k:
            expected = factorial(k)
            for degree, value in zip(degrees, h):
                expected //= factorial(k-value)
                if degree == value:
                    expected *= factorial(value)
        if counts[0] != expected:
            raise AssertionError(('count', h))
        if counts[0] > 1:
            layers = [set(states(1, h)) | set(states(3, h))]
            for i, value in enumerate(h):
                layers.append({x for sign in (-1, 1)
                               for x in states(2, h[:i] + (value+sign,) + h[i+1:])})
            for mask in range(1, 1 << len(layers)):
                counts.append(compare(mask, layers))
        return dict(h=h, targets=len(target), classes=counts)

    profiles = selected or product(*(range(1, min(k, m)+1) for m in degrees))
    return dict(k=k, degrees=degrees, selection='listed' if selected else 'all',
                profiles=[test(h) for h in profiles])


if __name__ == '__main__':
    runs = [build(2, (2, 2, 2)), build(2, (2, 2, 2, 2)), build(3, (2, 2, 2)),
            build(3, (3, 2, 2), [(3, 1, 1), (3, 2, 1), (2, 2, 2), (3, 2, 2)])]
    rows = [row for run in runs for row in run['profiles']]
    print(json.dumps(dict(
        key='Root target 2. Classes indexed by allowed-location bitmask, bit 0 root, '
            'bit i+1 center i. Empty for unattained, mask zero alone if exact connected.',
        tests=len(rows), attained=sum(bool(row['targets']) for row in rows),
        endpoints=sum(row['targets'] for row in rows),
        exact_components=sum(row['classes'][0] for row in rows if row['targets']),
        graph_searches=sum(len(row['classes']) for row in rows),
        cases=runs), indent=2))
