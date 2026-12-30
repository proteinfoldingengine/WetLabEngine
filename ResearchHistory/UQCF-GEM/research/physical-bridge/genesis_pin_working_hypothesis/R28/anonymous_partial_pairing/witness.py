"""Exact two-edge obstruction using only Python 3.10+ and integers.

Input from WetLabEngine PR #770, evidence e32844497456bbc338d2f1d317c7f0101ab3c714.
All six absolute Gram edge values per block. No cross-face phase assignments.
This certificate relaxes every retained phase list to a set of possible
quotients, independently for each endpoint of each edge on each face.
It ignores multiplicities, the full matrix cross ratio and triangle closure.
A rejection is conclusive. Acceptance is only a necessary condition.
"""
from collections import Counter
from itertools import combinations, permutations, product
from math import gcd, prod

if not __debug__:
    raise RuntimeError("assertions required")

V = range(4)
E = tuple(combinations(V, 2))
F = tuple(tuple(e for e in range(6) if k not in E[e]) for k in V)
Z = ((0,0), (1,1), (1,-1), (0,2))
W = ((0,0), (2,0), (-1,1), (1,1))
ONE = (1,0)
TUV = (
    (ONE, ONE, ONE), (ONE, (1,-1), ONE), (ONE, ONE, ONE),
    ((3,-4), (2,1), (13,-9)), (ONE, (1,-1), (1,-1)),
    ((3,4), (13,-9), (2,1)),
)


def bar(z):
    return z[0], -z[1]


def multiply(*args):
    a, b = ONE
    for x, y in args:
        a, b = a*x - b*y, a*y + b*x
    return a, b


def ray(*args):
    x, y = multiply(*args)
    g = gcd(x, y)
    assert g
    return x//g, y//g


def frames(points, reflect, switch):
    out = []
    for i, z in enumerate(points):
        if reflect:
            z = bar(z)
        rows = ((ONE, z), ((-z[0], z[1]), ONE))
        out.append(rows[::-1] if switch >> i & 1 else rows)
    return out


def dot(x, y):
    a, b = multiply(x[0], bar(y[0]))
    c, d = multiply(x[1], bar(y[1]))
    return a+c, b+d


def gram(points):
    first = [r for r,s in frames(points, 0, 0)]
    def entry(i,j):
        a,b = dot(first[i],first[j])
        d = dot(first[i],first[i])[0]*dot(first[j],first[j])[0]
        n = 45 * (2*(a*a+b*b)-d)
        assert n % d == 0
        return n//d
    return [entry(i,j) for i,j in E]


def sign_audit(points):
    """Enumerate every 4x4 Gram sign choice at scale 45."""
    g = gram(points)
    assert all(0 < abs(v) < 45 for v in g)
    def determinant(flags):
        A = [[45 if i==j else 0 for i in V] for j in V]
        for k,(i,j) in enumerate(E):
            A[i][j] = A[j][i] = flags[k]*g[k]
        return sum((-1)**sum(p[i]>p[j] for i,j in E)*prod(A[i][p[i]] for i in V)
                   for p in permutations(V))
    zero = {s for s in product((-1,1),repeat=6) if determinant(s)==0}
    orbit = {tuple(v[i]*v[j] for i,j in E) for v in product((-1,1),repeat=4)}
    assert zero == orbit and len(zero)==8
    a,b,c = g[0],g[1],g[3]
    assert 45**3 + 2*a*b*c - 45*(a*a+b*b+c*c) > 0
    print("Gram x45", g, "det-zero sign choices", len(zero))


def quotients(t,u,v):
    entries = {ray(t), ray(t,u), ray(t,bar(v)), ray(t,u,bar(v))}
    return {ray(x,bar(y)) for x in entries for y in entries}


def wedges(a,b,s,allowed):
    X = frames(Z,a,0)
    Y = frames(W,b,s)
    endpoints = []
    for e,(i,j) in enumerate(E):
        def factor(r,c):
            return ray(dot(X[j][r],X[i][c]),bar(dot(Y[j][r],Y[i][c])))
        # q[rc] = p[rc] * factor(r,c) as positive rays.
        # q00/q01 and q10/q00 are the row ratios at i and j.
        endpoints.append({
            i: {ray(p,factor(0,0),bar(factor(0,1))) for p in allowed[e]},
            j: {ray(p,factor(1,0),bar(factor(0,0))) for p in allowed[e]},
        })
    for f in F:
        for e,h in combinations(f,2):
            v, = set(E[e]) & set(E[h])
            if endpoints[e][v].isdisjoint(endpoints[h][v]):
                yield e,h


def formula(a,b,s):
    """An optional independent reduction to four binary variables."""
    t0,t1,t2,t3 = [(s>>i&1)^a^b for i in V]
    return {
        (3,4): t1==0 and t2==t3, (3,5): t1==t3, (4,5): t3==0 and t1==t2,
        (1,2): t0^t2^t3==1, (1,5): t0^t2^t3==1, (2,5): t3==1 and t0==t2,
        (0,2): t0==0 and t1==t3, (0,4): t1==0 and t0==t3, (2,4): t3==0 and t0==t1,
        (0,1): t0^t1^t2==1, (0,3): t1==1 and t0==t2, (1,3): t0^t1^t2==1,
    }


def census(allowed, reduction=False):
    reps = []
    for a,b,s in product(range(2),range(2),range(16)):
        bad = set(wedges(a,b,s,allowed))
        if reduction:
            assert bad == {pair for pair,v in formula(a,b,s).items() if not v}
        reps.append(bad)
    groups = {i: [] for i in range(5)}
    for m in range(64):
        def face_count(bad):
            return sum(not any((e,h) in bad and m>>e&1 and m>>h&1
                               for e,h in combinations(f,2)) for f in F)
        counts = Counter(map(face_count,reps))
        groups[max(counts)].append(m)
        if m.bit_count()>=5:
            print("mask",m,"#representatives passing 0,1,2,3,4 faces",
                  [counts[i] for i in range(5)])
    for i,ms in groups.items():
        if ms:
            print("Max faces",i,"count",len(ms),"masks",ms)
    return groups[0]+groups[1]+groups[2]


if __name__ == "__main__":
    for points in (Z,W):
        sign_audit(points)
    Q = [quotients(*row) for row in TUV]
    print("Per-edge quotient set sizes",list(map(len,Q)))
    excluded = census(Q,True)
    assert excluded == [31,55,59,61,62,63]
    union = set().union(*Q)
    print("Single pooled quotient set for nonconstant edges",len(union))
    assert census([q if len(q)==1 else union for q in Q]) == excluded
    print("Negative control: pooling all edges, including constant ones")
    assert census([union]*6) == []
