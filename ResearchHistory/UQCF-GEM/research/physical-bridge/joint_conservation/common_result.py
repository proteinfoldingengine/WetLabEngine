"""Build the candidate strictly from archived two-record withdrawal columns."""
from collections import Counter, defaultdict
from itertools import product, permutations
from exchange import load_stock, star_bits
from crosscheck import kernel, sector

if not __debug__:
    raise RuntimeError("Run without -O")

def chart(pair):
    return tuple(frozenset("abcde"[k] for k in range(5) if v & 1 << k) for v in pair)

def apply(left, right, s):
    return Counter(z for t in right[s] for z in left[t])

def plus(*cols):
    return sum(cols, Counter())

def main():
    oid, stock = load_stock()
    print("stock blob", oid)
    W = [defaultdict(list) for _ in range(2)]
    adj = [defaultdict(list) for _ in range(2)]
    counts = Counter()
    pairs = list(product(range(32), repeat=2))
    for s in pairs:
        ys = star_bits(s)
        for i in range(2):
            for x in ys[i][1:]:
                try:
                    a = stock.atomic((-1,0,0,0,0,0), ys, i, x)
                except ValueError as exc:
                    assert str(exc)=="same union"
                    counts["rejected"] += 1
                    continue
                t = tuple(sum(1 << (k-1) for k in row if k) for row in a["after"])
                W[i][s].append(t)
                adj[i][t].append(s)
                counts["accepted"] += 1
    print("pairs", len(pairs), "attempts", sum(counts.values()), dict(sorted(counts.items())))
    assert counts == {"accepted": 2560, "rejected": 2560}
    V = {}
    for s in pairs:
        v = plus(apply(adj[1],W[0],s), apply(adj[0],W[1],s))
        w = plus(apply(W[1],adj[0],s), apply(W[0],adj[1],s))
        g = apply(adj[0],adj[1],s)
        assert g == apply(adj[1],adj[0],s)
        assert apply(W[0],W[1],s) == apply(W[1],W[0],s)
        a,b = s
        expected = Counter()
        for i,j in [(0,1),(1,0)]:
            for x,y in permutations([1,2,4,8,16],2):
                if s[i] & s[j] & x and s[i] & y and not s[j] & y:
                    z = list(s)
                    z[i] -= x
                    z[j] += y
                    expected[tuple(z)] += 1
        assert v == expected
        if not a & b:
            assert not v
        if s == (1,2):
            assert w == {(0,3):1,(3,0):1}
            assert g == {(3,3):1}
            print("disjoint singleton control: candidate=0, gain-first transfers=2, double gains=1")
        V[chart(s)] = {chart(t):n for t,n in v.items()}
    print("common-result directed terms",sum(sum(c.values()) for c in V.values()),
          "active pairs",sum(bool(c) for c in V.values()))
    checks = 0
    for r in sector():
        out = Counter()
        for i,j in [(0,1),(0,2),(1,2)]:
            for (a,b), val in V[r[i],r[j]].items():
                z = list(r)
                z[i],z[j] = a,b
                out[tuple(z)] += val
        expected = Counter({z:n for (z,k),n in kernel(r).items() if k==1})
        assert out == expected
        checks += sum(out.values())
    print("matched independently generated three-record v terms", checks)
    assert checks == 45360

if __name__ == "__main__":
    main()
