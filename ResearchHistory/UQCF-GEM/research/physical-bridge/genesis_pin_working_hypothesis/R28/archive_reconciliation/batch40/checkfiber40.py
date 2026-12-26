"""Retrospective reconstruction of the v16.33 plan and v16.34 checks.

Standard-library Python 3.10+. No certificates, counts or code are imported.
Only the tree, view count and exact profile are held fixed for a fiber.
An incidence record consists of a nonempty bit set of view identities per
vertex. Whole-tree union and prefix closure are enforced during generation.
"""
import json
from collections import Counter, defaultdict
from itertools import combinations, permutations
from functools import lru_cache
from math import comb

if not __debug__:
    raise RuntimeError("Assertions are required")


def permuted(tree, p):
    """p maps old indices to new ones, fixing vertex zero."""
    a = [0] * len(tree)
    for v, u in enumerate(tree):
        a[p[v]] = p[u]
    return tuple(a)


def trees(n):
    """All n-1-edge graphs, rooted at zero, modulo permutations fixing zero."""
    group = [(0,) + p for p in permutations(range(1, n))]
    found = set()
    for edges in combinations(combinations(range(n), 2), n - 1):
        g = [[] for _ in range(n)]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)
        order = [0]
        parent = [None] * n
        parent[0] = 0
        for v in order:
            for w in g[v]:
                if parent[w] is None:
                    parent[w] = v
                    order.append(w)
        if len(order) == n:
            found.add(min(permuted(parent, p) for p in group))
    for tree in sorted(found):
        assert all(tree[i] < i for i in range(1, len(tree)))
        yield tree, [p for p in group if permuted(tree, p) == tree]


def states(tree, k):
    """Assign each child any nonempty subset of its parent's view identities."""
    masks = [(1 << k) - 1]
    def extend():
        v = len(masks)
        if v == len(tree):
            yield tuple(masks)
            return
        choices = masks[tree[v]]
        x = choices
        while x:
            masks.append(x)
            yield from extend()
            masks.pop()
            x = (x - 1) & choices
    yield from extend()


def pack(m, k):
    return sum(mask << (k * i) for i, mask in enumerate(m[1:]))


def unpack(code, n, k):
    all_bits = (1 << k) - 1
    return (all_bits,) + tuple((code >> (i * k)) & all_bits for i in range(n - 1))


def member(tree, masks, k):
    return len(masks) == len(tree) and masks[0] == (1 << k) - 1 and all(
        0 < x < 1 << k and x & masks[tree[i]] == x for i, x in enumerate(masks))


@lru_cache(None)
def local(child_sets, k):
    """Enumerate all hitting sets of smallest size, then literal E and P."""
    covers = [z for z in range(1 << k) if all(b & z for b in child_sets)]
    tau = min(mask.bit_count() for mask in covers)
    minimum = tuple(z for z in covers if z.bit_count() == tau)
    essential = (1 << k) - 1
    for z in minimum:
        essential &= z
    E = tuple(b & essential for b in child_sets)
    P = tuple(sum((m >> i) & 1 for m in minimum) for i in range(k))
    return tau, minimum, E, P


def signatures(children, m, k):
    rows = [local(tuple(m[w] for w in kids), k) for kids in children]
    return tuple(zip(*rows)) # tau,M,E,P, indexed by vertex inside each tuple


def minima(states):
    """Subset order on *all* incidences, independent of the move graph."""
    minimal = []
    for x in sorted(states, key=lambda a:(a.bit_count(), a)):
        if not any((y & x) == y for y in minimal):
            minimal.append(x)
    return minimal


def components(states, bits):
    """Flood from unseen states, trying every possible bit flip both ways."""
    todo = set(states)
    while todo:
        queue = [todo.pop()]
        for x in queue:
            for b in bits:
                y = x ^ b
                if y in todo:
                    todo.remove(y)
                    queue.append(y)
        yield queue


def orbit_count(codes, group, k):
    # The inverse permutations are also in the stabilizer group.
    n = len(group[0])
    todo = set(codes)
    count = 0
    while todo:
        code = todo.pop()
        m = unpack(code, n, k)
        count += 1
        for p in group:
            y = pack(tuple(m[i] for i in p), k)
            assert y in codes
            todo.discard(y)
    return count


def audit(tree, group, k):
    n = len(tree)
    children = [tuple(v for v in range(1,n) if tree[v] == u) for u in range(n)]
    bits = [1 << b for b in range((n - 1) * k)]
    fibers = defaultdict(dict)
    for m in states(tree, k):
        assert member(tree, m, k)
        code = pack(m, k)
        assert unpack(code, n, k) == m
        q, M, E, P = signatures(children, m, k)
        assert code not in fibers[q]
        fibers[q][code] = (M, E, P)
    total = Counter(shapes=1)
    for q, records in sorted(fibers.items()):
        comps = list(components(records, bits))
        mins = set(minima(records))
        # Independently probe one-deletion minimality and verify equivalence.
        assert mins == {x for x in records if not any(x & b and x ^ b in records for b in bits)}
        assert sum(map(len, comps)) == len(records)
        assert all(mins.intersection(C) for C in comps)
        stabilizer = [p for p in group if tuple(q[v] for v in p)==q]
        orbits = orbit_count(mins, stabilizer, k)
        total.update(states=len(records),fibers=1,nontrivial=int(len(records)>1),
                     disconnected=int(len(comps)>1),components=len(comps),
                     minima=len(mins),multiple_minima=int(len(mins)>1),
                     minima_orbits=orbits,multiple_minima_orbits=int(orbits>1),
                     multiple_state_orbits=int(orbit_count(records,stabilizer,k)>1),
                     component_pairs=comb(len(comps),2))
        for i, name in enumerate(('M','E','P')):
            sets = [{records[x][i] for x in C} for C in comps]
            total[name+'_vary'] += sum(len(s)>1 for s in sets)
            total[name+'_collide'] += sum(not s.isdisjoint(t) for s,t in combinations(sets,2))
    return total


def counterexample():
    # The bit of weight 1 identifies view 0. The bit of weight 2 identifies view 1.
    tree = (0,0,0,0)
    m, z = (3,1,2,1), (3,1,2,3)
    assert member(tree, m, 2) and member(tree, z, 2)
    assert (pack(m,2)^pack(z,2)).bit_count()==1
    assert not member(tree,(3,1,2,0),2) # changed union
    assert not member((0,0,0,1),z,2) # child present outside parent
    children = [(1,2,3),(),(),()]
    a,b = [signatures(children,x,2) for x in (m,z)]
    assert a[0]==b[0]==(2,0,0,0) and a[1]==b[1] and a[3]==b[3]
    assert a[1][0]==(3,) and a[2][0]==(1,2,1) and b[2][0]==(1,2,3)
    assert minima([pack(z,2),pack(m,2)])==[pack(m,2)]
    assert signatures(children,(3,1,3,1),2)[0]!=a[0] # changed tau
    return dict(tree=tree,view_masks=[m,z],root_minimum_masks=a[1][0],
                essential_masks_by_child=[a[2][0],b[2][0]],root_participation=a[3][0])


def run():
    by_size = []
    small = Counter()
    big = Counter()
    for n in range(1,6):
        roster = list(trees(n))
        assert len(roster)==[1,1,2,4,9][n-1]
        for k in range(1,5):
            row = Counter()
            for t, G in roster:
                row.update(audit(t,G,k))
            by_size.append(dict(n=n,k=k,**row))
            big.update(row)
            if n<=4 and k<=3:
                small.update(row)
    # Only after all enumerations, compare the historical reported subdomain.
    assert [small[k] for k in ('fibers','nontrivial','disconnected','multiple_minima','components')]==[33,23,4,23,41]
    assert [small[k] for k in ('M_vary','E_vary','P_vary','M_collide','E_collide','P_collide')]==[18,19,18,17,0,17]
    return dict(scope="Indexed views with repeats, whole-tree union. No view permutations. Totals count shapes once per k.",
                definitions="Minima use labeled incidence inclusion. Orbits use automorphisms of the rooted tree stabilizing the exact profile. Vary counts components containing two different values. Collide counts unordered pairs of distinct components sharing a value within a fiber.",
                n_k=by_size, historical_4_3=small, planned_5_4=big,
                F3_counterexample=counterexample())


if __name__ == '__main__':
    print(json.dumps(run(),indent=2))
