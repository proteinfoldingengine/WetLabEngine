"""Invariant steps from packed binary and ternary trees. Python 3.10+.

One order per unordered rooted shape. Every endpoint counts as a labeled
assignment to the same leaf positions. Searches include the initial state.
A dot is a leaf. The root holds all labels. Search uses all orbits of
nonroot memberships under the combined symmetries of the start.
"""
from collections import Counter, deque
from functools import cache
from itertools import permutations, product
from math import factorial
import json


@cache
def shapes(n):
    if n == 1:
        return ('.',)
    out = set()
    for d in (2, 3):
        for sizes in product(range(1, n), repeat=d):
            if sum(sizes) == n:
                for kids in product(*(shapes(m) for m in sizes)):
                    out.add('(' + ''.join(sorted(kids)) + ')')
    return tuple(sorted(out))


def tree(code):
    parent, children, names, swaps = [], [], [], []
    stream = iter(code)

    def build(p, token):
        v = len(parent)
        parent.append(p)
        children.append([])
        names.append('.')
        if token == '(':
            while (c := next(stream)) != ')':
                children[v].append(build(v, c))
            assert len(children[v]) in (2, 3)
            for j, b in enumerate(children[v]):
                for a in children[v][:j]:
                    if names[a] == names[b]:
                        length = sum(x != ')' for x in names[a])
                        swaps.append((a, b, length))
            names[v] = '(' + ''.join(names[a] for a in children[v]) + ')'
        else:
            assert token == '.'
        return v

    assert build(None, next(stream)) == 0 and names[0] == code
    leaves = [i for i, kids in enumerate(children) if not kids]
    # Swapping isomorphic blocks by their common preorder gives generators.
    generators = []
    for a, b, length in swaps:
        g = list(range(len(parent)))
        g[a:a+length], g[b:b+length] = g[b:b+length], g[a:a+length]
        h = tuple(leaves.index(g[v]) for v in leaves)
        generators.append((g, h))
    return parent, children, names, leaves, generators


def counts(parent, children, names, leaves, generators):
    """Predictions use only the shape. Compute local fixed leaves recursively."""
    fixed = {v for v in range(len(parent)) if all(g[v] == v for g, _ in generators)}

    def local(v):
        if not children[v]:
            return 1
        freq = Counter(names[c] for c in children[v])
        return sum(local(c) for c in children[v] if freq[names[c]] == 1)

    f = local(0)
    assert f == len(fixed.intersection(leaves))
    predicted = factorial(f)
    opening = 0
    factors = []
    for v in sorted(fixed):
        freq = Counter(names[c] for c in children[v])
        pair = [c for c in children[v] if freq[names[c]] == 2]
        if not pair:
            continue
        t = local(pair[0])
        predicted *= 2**t * factorial(t)
        # Fixed children outside this pair or off the path down to v.
        s = sum(c in fixed for c in children[v])
        u = v
        while u:
            p = parent[u]
            s += sum(c != u and c in fixed for c in children[p])
            u = p
        opening += t*(1+s)
        factors.append((t, s))
    return f, predicted, opening, factors


def incidence_orbits(children, generators, n):
    unseen = {(v, i) for v in range(1, len(children)) for i in range(n)}
    while unseen:
        seed = min(unseen)
        orbit = {seed}
        work = [seed]
        while work:
            v, i = work.pop()
            for g, h in generators:
                y = (g[v], h[i])
                if y not in orbit:
                    orbit.add(y)
                    work.append(y)
        unseen.difference_update(orbit)
        change = Counter()
        for v, i in orbit:
            change[v] |= 1 << i
        yield len(orbit), tuple(sorted(change.items()))


@cache
def loss(row):
    # Check a singleton, then each pair of labels when needed.
    union = common = row[0]
    for a in row[1:]:
        common &= a
        union |= a
    if common:
        return len(row)-1
    if len(row) == 2:
        return 0
    while union:
        bit = union & -union
        union ^= bit
        other = union
        while other:
            pair = bit | (other & -other)
            if all(a & pair for a in row):
                return 1
            other &= other-1
    return 0


def test(code):
    parent, children, names, leaves, gens = tree(code)
    n = len(leaves)
    start = [0] * len(parent)
    for i, v in enumerate(leaves):
        start[v] = 1 << i
    for v in reversed(range(len(parent))):
        if children[v]:
            start[v] = sum(start[c] for c in children[v])
    start = tuple(start)
    internal = [kids for kids in children if kids]
    orbits = sorted(incidence_orbits(children, gens, n))

    def cost(x):
        total = 0
        for kids in internal:
            total += loss(tuple(x[c] for c in kids))
            if total > 1:
                break
        return total

    def search(cap):
        # Each invariant same-sign step is a union of incidence orbits.
        # All members of one orbit have the same depth. Unions serialize by
        # increasing depth for gains and decreasing depth for losses. Nesting
        # is preserved and q is monotone, so one orbit per step suffices.
        queue = deque([(start, 0, 0)])
        seen = {start}
        endpoints = set()
        first = Counter()
        distance = None
        while queue:
            x, deficit, steps = queue.popleft()
            if deficit == 0:
                assert all(x[v].bit_count() == 1 for v in leaves)
                endpoints.add(tuple(x[v].bit_length()-1 for v in leaves))
                if steps and distance is None:
                    distance = steps
            for size, changes in orbits:
                if size > cap:
                    break
                # Membership values are constant over each combined orbit.
                v, mask = changes[0]
                removing = bool(x[v] & mask)
                if removing:
                    if x[v] == mask or any(x[c] & mask for c in children[v]):
                        continue
                elif mask & ~x[parent[v]]:
                    continue
                new = list(x)
                for u, bits in changes:
                    assert (x[u] & bits) == (bits if removing else 0)
                    new[u] ^= bits
                y = tuple(new)
                if y in seen:
                    continue
                if not all(y[u] and not y[u] & ~y[parent[u]] and
                           all(not y[c] & ~y[u] for c in children[u])
                           for u, _ in changes):
                    continue
                d = cost(y)
                if d <= 1:
                    if steps == 0:
                        first[size] += 1
                    seen.add(y)
                    queue.append((y, d, steps+1))
        # Every invariant strict superset reachable under this bound is
        # itself the result of one admissible unrestricted addition.
        opening_count = sum(all(a & b == a for a,b in zip(start,y)) for y in seen)-1
        return endpoints, len(seen), first, distance, opening_count

    one, two, free = (search(c) for c in (1, 2, n*len(parent)))
    f, expected, openings, factors = counts(parent, children, names, leaves, gens)
    # Allow arbitrary mixed signs. A commuting permutation is itself a
    # packed destination and can be reached in one symmetric-difference jump.
    mixed = {p for p in permutations(range(n))
             if all(all(p[h[i]] == h[p[i]] for i in range(n)) for _, h in gens)}
    assert one[0] <= two[0] == free[0] <= mixed, code
    assert len(one[0]) == factorial(f) and len(two[0]) == expected, code
    def transitive(v):
        kids = children[v]
        return not kids or (len({names[c] for c in kids})==1 and transitive(kids[0]))
    unique = len(children[0]) == 2 and transitive(0)
    assert (free[4]==1)==unique
    if unique and n>2:
        assert free[1]==2 and len(free[0])==1
    if f == 0:
        assert not one[2] and two[2][2] == openings, (code, openings, two[2])
    return dict(tree=code, leaves=n, fixed=f, factors_ts=factors,
                states=[one[1], two[1], free[1]],
                packed=[len(one[0]), len(two[0]), len(free[0]), len(mixed)],
                first_pair_orbits=two[2][2], all_openings=free[4], min_orbit_steps_cap2=two[3])


def run():
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    rows = [test(code) for n in range(2, 7) for code in shapes(n)]
    comb = '(((..).).)'
    tripod = '((...).)'
    for branch in (comb, tripod):
        rows.append(test('(' + branch + branch + ')'))
    index = {r['tree']: r for r in rows}
    assert rows[-2]['packed'][1] == 8
    assert rows[-1]['first_pair_orbits'] == 1 and rows[-1]['min_orbit_steps_cap2'] == 4
    assert index['((..)(..))']['packed'] == [1, 1, 1, 2]
    # A binary fork itself contributes a third opening. A tripod does not.
    assert index['((..)..)']['first_pair_orbits'] == 3
    assert index['((...)..)']['first_pair_orbits'] == 2
    assert index['(...)']['packed'] == [1, 1, 1, 1]
    return dict(key='States use caps 1, 2, unrestricted same-sign. Packed adds '
                'a fourth count for unrestricted mixed signs. Endpoints include '
                'the start. First pair counts are single size-two orbits. The '
                'opening formula applies when fixed=0. All openings counts every '
                'same-sign starting set without size cap. Steps count single-orbit '
                'moves, null if unreachable.',
                by_leaves=dict(Counter(r['leaves'] for r in rows)),
                shapes=len(rows), no_fixed=sum(r['fixed'] == 0 for r in rows),
                unique_pair=sum(r['fixed'] == 0 and r['first_pair_orbits'] == 1
                                for r in rows),
                need_pair=sum(r['packed'][0] == 1 < r['packed'][1] for r in rows),
                totals={key: list(map(sum, zip(*(r[key] for r in rows))))
                        for key in ('states', 'packed')}, rows=rows)


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
