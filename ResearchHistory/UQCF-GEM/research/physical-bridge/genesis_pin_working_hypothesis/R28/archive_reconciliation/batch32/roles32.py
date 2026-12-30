"""Independent A2/A5/A6 finite controls. Run Python 3.12 with assertions enabled."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, permutations, product
from math import inf
import json


@cache
def cover(family):
    """Exact transversal number, discarding duplicate constraints only."""
    if not family:
        return 0
    return min((1 + cover(frozenset(r for r in family if x not in r))
                for x in min(family, key=len)), default=inf)


def tau(roots):
    return cover(frozenset(map(frozenset, roots)))


def labels(pool, size):
    return (set(h) for h in combinations(pool, size))


def bridge(source, destination, floors):
    """All additions, then all deletions, one incidence at a time."""
    X = list(map(set, source))
    for adding in (True, False):
        for i, c in enumerate(destination):
            for x in sorted(c - X[i] if adding else X[i] - c):
                X[i] ^= {x}
                assert len(X[i]) >= floors[i]
                yield tau(X)
    assert X == destination


def sequential():
    A = list(map(set, 'abcd'))
    counts = Counter()
    guards = list(labels(range(4), 3))
    examples = {}
    for dest in permutations('abcde', 4):
        C = list(map(set, dest))
        for I, J in product(guards, repeat=2):
            K = I & J
            prepared = [C[i] if i in J-I else A[i] for i in range(4)]
            F = [prepared[i] for i in range(4) if i not in K]
            H = [h for n in range(3) for h in labels('abcde', n) if all(h & r for r in F)]
            misses = [({i for i in K if not h & A[i]}, {i for i in K if not h & C[i]}) for h in H]
            assert all(L and R for L,R in misses)
            obligations = [(L,R) for L,R in misses if not L & R]
            union = [A[i] | C[i] if i in K else prepared[i] for i in range(4)]
            assert (tau(union) >= 3) == (not obligations)
            safe = []
            for order in permutations(sorted(K)):
                done = set()
                X = prepared.copy()
                actual = True
                for i in order:
                    X[i] = A[i] | C[i]
                    active_ok = tau(X) >= 3
                    local = all((R & done) or L - done - {i} or i in L & R for L,R in misses)
                    assert active_ok == local
                    X[i] = C[i]
                    actual &= active_ok and tau(X) >= 3
                    done.add(i)
                assert all(X[i] == C[i] for i in J)
                predicted = all(min(map(order.index, R)) < max(map(order.index, L)) for L,R in obligations)
                assert predicted == actual
                counts['orders'] += 1
                if actual:
                    safe.append([i+1 for i in order])
                    counts['safe_orders'] += 1
            counts['fixtures'] += 1
            counts['safe_some_order'] += bool(safe)
            counts['full_union_safe'] += not obligations
            if I == {0,1,2} and J == {0,1,3} and ''.join(dest) in ('bedc','badc'):
                assert tau(union) == 2
                examples[''.join(dest)] = safe
    assert examples == {'bedc': [[2,1]], 'badc': []}
    for end, order in [('bedc',[3,1,0,2]), ('badc',[0,1,2,3])]:
        X, C = A.copy(), list(map(set,end))
        groups = [[i] for i in order] if end == 'bedc' else [order[:2],order[2:]]
        for group in groups:
            Y = [C[i] if i in group else X[i] for i in range(4)]
            assert set(bridge(X,Y,[1]*4)) <= {3,4}
            X = Y
        assert X == C
    return dict(counts=counts, safe_shared_orders_1_based=examples)


def roles():
    # All 15^4 ordered nonempty supports. Role labels 0 and 1, background 2 and 3.
    supports = [frozenset(h) for k in range(1,5) for h in labels(range(4),k)]
    pair = {0,1}
    levels = defaultdict(set)
    def key(X):
        return tuple((r-pair, bool(r & pair)) for r in X)
    for X in product(supports, repeat=4):
        levels[key(X)].add(tau(X))
    counts = Counter()
    for X in product(supports, repeat=4):
        fiber = key(X)
        inactive = [d for d,on in fiber if not on]
        g = tau(inactive)
        base = tau(d for d,on in fiber)
        a,b = [tau(d for (d,on),r in zip(fiber,X) if x not in r) for x in pair]
        assert tau(X) == min(base,1+a,1+b,2+g)
        S = [d | pair if on else d for d,on in fiber]
        assert tau(S) == min(base,1+g)
        counts['states'] += 1
        for q in levels[fiber] & {3,4}:
            lower = min(a,b) >= q-1
            assert (tau(X) >= q) == lower
            assert (tau(X) == q) == (lower and q in (base,1+a,1+b,2+g))
            assert q-1 <= tau(S) <= q
            counts['state_level_checks'] += 1
            if g == q-2:
                pure = all(all(any(r & pair == {x} and not r & h for r in X) for x in pair)
                           for h in labels((2,3), g) if all(d & h for d in inactive))
                assert pure == (tau(X) == q)
                counts['critical_checks'] += 1
    # q=4, h=3, N=4. Eight active roots change. Six grow in size.
    fixed = [{2,3,4}, {5,6,7}]
    A = fixed + [{8,9,0}]*4 + [{10,11,1}]*4
    S = fixed + [r | pair for r in A[2:]]
    C = S.copy()
    C[2], C[6] = {8,9,1}, {10,11,0}
    assert [tau(Z) for Z in (A,S,C)] == [4,3,4]
    path = list(bridge(A,S,[3]*10)) + list(bridge(S,C,[3]*10))
    assert len(path) == 10 and set(path) == {3,4}
    # Three-role saturation fails. Two root swaps suffice instead.
    A, B, C = [list(map(set,s)) for s in ('yzxx','xzyx','xxyz')]
    assert tau(A) == tau(C) == 3
    assert tau([set('xyz')]*4) == tau([a|c for a,c in zip(A,C)]) == 1
    assert set(bridge(A,B,[1]*4)) | set(bridge(B,C,[1]*4)) == {2,3}
    return dict(counts=counts, higher_floor_edits=len(path), three_role_union_tau=1)


def transpose(m, order):
    ids = list(range(m)) + [0]
    A = [{(i,j) for j in range(m)} for i in ids]
    C = [{(j,i) for j in range(m)} for i in ids]
    X = [r.copy() for r in A]
    assert tau(A) == tau(C) == m
    remaining = {(i,x) for i in range(m+1) for x in A[i]^C[i]}
    edits = len(remaining)
    assert edits == 2*(m*m-1)
    degree = [0]*m
    prev = -(m+1)
    balanced, peak = set(), 0
    first_star = None
    for a,b in order:
        x,y = (a,b),(b,a)
        degree[a] += 1
        degree[b] += 1
        for adding in (True,False):
            for i,j in enumerate(ids):
                if j not in (a,b):
                    continue
                z = y if (j == a) == adding else x
                remaining.remove((i,z))
                assert (z not in X[i]) == adding
                X[i] ^= {z}
                assert len(X[i]) >= m
                o = sum(r == s for r,s in zip(X,A))
                n = sum(r == s for r,s in zip(X,C))
                d = m+1-o-n
                level = tau(X)
                assert m-1 <= level <= m and level <= max(o,n)+d
                assert abs((n-o)-prev) <= 1
                prev = n-o
                if o == n:
                    assert d >= m-3
                    balanced.add(d)
                peak = max(peak,d)
            if adding and first_star is None and max(degree) == m-1:
                assert min(degree) > 0 and d == m+1
                first_star = edits-len(remaining)
        assert tau(X) == m
    assert X == C and not remaining and balanced and first_star and peak == m+1
    return dict(edits=edits, peak=peak, first_star_expanded=first_star,
                balanced_departures=sorted(balanced), necessary=m-3)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    cases = {}
    for m in (6,8,12):
        pairs = list(combinations(range(m),2))
        cases[m] = [transpose(m, order) for order in (pairs,pairs[::-1],pairs[::2]+pairs[1::2])]
    print(json.dumps(dict(sequential=sequential(), roles=roles(), transpose=cases),
                     sort_keys=True, indent=2))
