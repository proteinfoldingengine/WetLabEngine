"""Finite diagnostics for A7–A10. Run with ordinary Python 3, assertions on."""
from collections import Counter
from itertools import combinations as choose, product
import json

P = set(range(1, 8))
F = [set(map(int, t)) for t in ("123", "145", "167", "246", "257", "347", "356")]


def minima(roots):
    labels = sorted(set().union(*roots))
    for k in range(len(labels) + 1):
        hits = [set(s) for s in choose(labels, k) if all(r.intersection(s) for r in roots)]
        if hits:
            return hits
    raise ValueError("empty support")


def tau(roots):
    return len(minima(roots)[0])


def path(start, end, together=False):
    """Single toggles, additions before deletions, lexicographic within phase."""
    x = list(start)
    yield x.copy()
    order = list(range(len(x)))
    for group in ([order] if together else [[i] for i in order]):
        for adding in (True, False):
            for i in group:
                for u in sorted(end[i] - x[i] if adding else x[i] - end[i]):
                    x[i] = x[i] ^ {u}
                    yield x.copy()
    assert x == end


def cycles(p, blocks, u, v):
    graph = {x: set() for x in p - next(b for b in blocks if {u, v} <= b)}
    for b in blocks:
        if len(b & {u, v}) == 1:
            x, y = b - {u, v}
            graph[x].add(y)
            graph[y].add(x)
    assert all(len(z) == 2 for z in graph.values())
    unseen, sizes = set(graph), []
    while unseen:
        component = {min(unseen)}
        while True:
            new = component.union(*(graph[x] for x in component))
            if new == component:
                break
            component = new
        unseen -= component
        sizes.append(len(component))
    return sorted(sizes)


def design(p, blocks):
    counts = Counter(pair for b in blocks for pair in choose(sorted(b), 2))
    assert counts == Counter(choose(sorted(p), 2)) and all(len(b) == 3 for b in blocks)


def a7():
    design(P, F)
    assert all(cycles(P, F, *pair) == [4] for pair in choose(sorted(P), 2))
    a = [P - b for b in F]
    for i, j in choose(range(7), 2):
        assert len({tuple(u in b for k, b in enumerate(F) if k not in (i, j)) for u in P}) == 7
        c = a.copy()
        c[i], c[j] = c[j], c[i]
        steps = list(path(a, c, together=True))
        assert len(steps) == 9 and tau(steps[4]) == 2
        assert tau(a) == tau(c) == 3
        assert all(min(map(len, x)) >= 4 and 2 <= tau(x) <= 3 for x in steps)
    return dict(swaps=21, edits_each=8, union_tau=2)


def a8():
    p = set(range(25))
    bases = [((0,0),(0,1),(1,0)), ((0,0),(0,2),(2,1)),
             ((0,0),(1,1),(2,3)), ((0,0),(1,3),(3,3))]
    d = [{5*((x+a) % 5) + (y+b) % 5 for a,b in t}
         for t in bases for x,y in product(range(5), repeat=2)]
    e = [{(x+a) % 25 for a in t}
         for t in [(0,1,12), (0,2,9), (0,3,8), (0,4,10)] for x in range(25)]
    design(p, d)
    design(p, e)
    assert all(cycles(p, d, *pair) == [22] for pair in choose(sorted(p), 2))
    splits = cycles(p, e, 0, 4)
    ring = [5,22,20,17,18,16,5]
    assert 6 in splits and all({(i % 2)*4, x, y} in e for i, (x, y) in enumerate(zip(ring, ring[1:])))
    # New direct diagnostic for these exact ordered endpoints. It skips normalization.
    a, c = [p - b for b in d], [p - b for b in e]
    levels = []
    for x in path(a, c):
        assert min(map(len, x)) >= 22 and not set.intersection(*x)
        # No singleton hits all supports. At most 100 of 2300 triples can miss a root.
        pairs = {k for r in x for k in choose(sorted(p - r), 2)}
        levels.append(3 if len(pairs) == 300 else 2)
    assert len(levels)-1 == sum(len(u ^ v) for u, v in zip(a, c)) == 300
    assert levels == [3] + [2]*299 + [3]
    return dict(source_22_cycles=300, destination_04=splits, edits=300, interior_tau=2)


def a9():
    def check(seq, expected):
        states = [[set(x) for x in s.split()] for s in seq]
        assert [tau(x) for x in states] == expected
        assert all(sum(len(u ^ v) for u, v in zip(x, y)) == 1 for x, y in zip(states, states[1:]))
    fiber_sizes = []
    for n in (2, 3):
        options = [set('u'), set('v'), set('uv')]
        fiber = [[set('x'), set('x'), *s] for s in product(options, repeat=n)]
        good = [s for s in fiber if tau(s) >= 3]
        assert tau(fiber[-1]) == 2 and max(map(tau, fiber)) == 3
        if n == 2:
            assert len(good) == 2 and sum(len(u ^ v) for u,v in zip(*good)) == 4
        fiber_sizes.append(len(good))
    check(['x x u v', 'x xy u v', 'x y u v', 'x y uv v', 'x y uv uv',
           'x y v uv', 'x y v u', 'x xy v u', 'x x v u'], [3,3,4,3,3,3,4,3,3])
    check(['x x '+s for s in ('u u v','u uv v','u v v','u v uv','u v u','uv v u','v v u')], [3]*7)
    return dict(lower_fiber_sizes=fiber_sizes, saturation_tau=2, escape_edits=8, within_fiber_edits=6)


def certificate(x, y):
    i, = [k for k, (a, b) in enumerate(zip(x, y)) if a != b]
    u, = x[i] ^ y[i]
    v = min(x[i] & y[i])
    pair = {u, v}
    inactive = [a for a in x if not a & pair]
    covers = minima(inactive)
    if len(covers[0]) >= 2:
        return 'safe'
    assert len(covers[0]) == 1
    assert all(any(r & pair == {w} and not r & h for r in y) for h in covers for w in pair)
    return 'critical'


def a10():
    e = [P - set(t) for t in choose(sorted(P), 3)]
    extra = iter([P - b for b in F for _ in range(4)])
    d = [a if P - a in F else next(extra) for a in e]
    assert tau(e) == 4 and tau(d) == 3
    assert Counter(map(frozenset, d)) == Counter({frozenset(P-b): 5 for b in F})
    for pair in choose(sorted(P), 2):
        inactive = [r for r in d if not r.intersection(pair)]
        assert len(inactive) == 5 and tau(inactive) == 1
    for i, j in choose(range(35), 2):
        union = d.copy()
        union[i] = union[j] = d[i] | d[j]
        assert tau(union) == 3
    steps = list(path(e, d))
    assert len(steps)-1 <= 168 and all(min(map(len, x)) >= 4 and 3 <= tau(x) <= 4 for x in steps)
    directions = [Counter(certificate(x, y) for x, y in zip(s, s[1:])) for s in (steps, steps[::-1])]
    return dict(blocked_pairs=21, slot_pairs=595, edits_each_way=len(steps)-1,
                certificates_out_back=directions)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    print(json.dumps(dict(A7=a7(), A8=a8(), A9=a9(), A10=a10()), indent=2, sort_keys=True))
