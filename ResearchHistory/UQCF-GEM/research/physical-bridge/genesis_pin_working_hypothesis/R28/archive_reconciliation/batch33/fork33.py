"""Check exact fork components and the L1 <= 1 location rule by graph search.

Run with Python 3.10+ as python fork33.py > fork33.json. No inputs.
Coordinate 0 is the root. The subsequent coordinates are the star centers.
All leaves, centers and labels are indexed. No symmetry reduction is used.
"""

from collections import defaultdict
from functools import lru_cache
from itertools import product
import json
from math import prod


def star(k, degree, hit):
    """A vertex is (center mask, leaf masks...). One edge flips one bit."""
    states = {}
    for center in range(1, 1 << k):
        options = [x for x in range(1, 1 << k) if x & center == x]
        for leaves in product(options, repeat=degree):
            states[(center,) + leaves] = hit(leaves)
    edges = {}
    for state in states:
        moves = []
        for i, mask in enumerate(state):
            for j in range(k):
                other = state[:i] + (mask ^ (1 << j),) + state[i+1:]
                if other in states:
                    moves.append(other)
        edges[state] = moves
    return states, edges


def signature(x, p, k, allowed):
    """Candidate invariant on exact endpoints. This does not guide the search."""
    r, *h = p
    if r == 1:
        return tuple(a[1:] for i, a in enumerate(x, 1)
                     if len(a)-1 == h[i-1] == k and i not in allowed)
    assert r == len(x)
    if sum(h) < k or any(p[i] > 1 for i in allowed):
        return ()
    return tuple(a if len(a)-1 == q else a[:1] for a, q in zip(x, h))


def compare(groups, p, edges, k, allowed):
    """Flood-fill the allowed graph. Compare partitions on the target vertices."""
    target = set(groups[p])
    unseen = target.copy()
    for i in allowed:
        for step in (-1, 1):
            neighbor = p[:i] + (p[i]+step,) + p[i+1:]
            unseen.update(groups.get(neighbor, ()))
    keys = set()
    for seed in groups[p]:
        if seed not in unseen:
            continue
        key = signature(seed, p, k, allowed)
        if key in keys:
            raise AssertionError(('split key', p, allowed, seed))
        keys.add(key)
        unseen.remove(seed)
        stack = [seed]
        while stack:
            x = stack.pop()
            if x in target and signature(x, p, k, allowed) != key:
                raise AssertionError(('merged keys', p, allowed, seed, x))
            for i, a in enumerate(x):
                for b in edges[i][a]:
                    y = x[:i] + (b,) + x[i+1:]
                    if y in unseen:
                        unseen.remove(y)
                        stack.append(y)
    return len(keys)


def check(k, degrees):
    masks = sorted(range(1, 1 << k), key=int.bit_count)

    @lru_cache(None)
    def hit(children):
        return next(m.bit_count() for m in masks if all(m & c for c in children))

    stars, edges = zip(*(star(k, n, hit) for n in degrees))
    groups = defaultdict(list)
    for x in product(*stars):
        p = (hit(tuple(a[0] for a in x)),) + tuple(s[a] for s, a in zip(stars, x))
        groups[p].append(x)
    count = prod(map(len, stars))
    edge_count = sum(sum(map(len, e.values())) * (count // len(e)) for e in edges) // 2
    rows = []
    for p in sorted(groups):
        if p[0] not in (1, len(degrees)):
            continue  # intermediate root profiles retained as possible path states
        exact = compare(groups, p, edges, k, ())
        tests = [exact]
        if exact > 1:
            for mask in range(1, 1 << len(p)):
                allowed = tuple(i for i in range(len(p)) if (mask >> i) & 1)
                tests.append(compare(groups, p, edges, k, allowed))
        # Exact connectivity already implies connectivity with any allowed set.
        rows.append(dict(profile=p, endpoints=len(groups[p]), counts=tests))
    return dict(k=k, degrees=degrees, admitted=count, undirected_edges=edge_count,
                endpoint_states=sum(a['endpoints'] for a in rows), tests=rows)


if __name__ == '__main__':
    cases = [(2, (2, 2)), (3, (2, 2)), (4, (2, 2)), (3, (2, 3)),
             (3, (3, 3)), (3, (2, 2, 2))]
    report = [check(k, d) for k, d in cases]
    print(json.dumps(dict(
        counts='Endpoint classes by allowed-coordinate bitmask, bit 0 = root. '
               'Only mask 0 searched when exact-connected.',
        cases=report), indent=2))
