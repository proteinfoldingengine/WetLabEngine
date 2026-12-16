"""Exact stock and finite combinatorial checks. Python 3.10+, no dependencies."""
from itertools import product
from pathlib import Path
from collections import defaultdict, Counter
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from exchange import load_stock

if not __debug__:
    raise RuntimeError("Assertions required")


def stock_cube(d, stock):
    allbits = (1<<d)-1
    edges = {}
    bins = defaultdict(list)
    def row(bits):
        return (0,) + tuple(i+1 for i in range(d) if bits >> i & 1)
    for x in range(d):
        b = 1 << x
        for lo in range(1<<d):
            if lo & b:
                continue
            s = (lo|b, allbits ^ lo)
            ends = []
            for actor in range(2):
                a = stock.atomic((-1,)+(0,)*d, tuple(map(row,s)), actor, x+1)
                v = sum(1 << (i-1) for i in a['after'][0] if i)
                assert v == lo + actor*b
                ends.append(v)
                summary = tuple(a[k] for k in ('h_before','h_after','tau_before',
                                'tau_after','delta_h','trigger','parent'))
                bins[v].append((summary, a['index'], a['leaf']))
            edges[lo,x] = tuple(ends)
    assert len(set(edges.values())) == len(edges) == d*(1<<(d-1))
    assert all(len(v)==d for v in bins.values())
    assert len(bins)==1<<d
    for v, records in bins.items():
        assert len({r[2] for r in records})==d
        assert len({r[:2] for r in records}) == (1 if v in (0,allbits) else 2)
    if d==5:
        for t in range(d+1):
            group = [r for v,r in bins.items() if v.bit_count()==t]
            vals = {(len({m[0] for m in r}),len({m[:2] for m in r}),
                     len({m[2] for m in r})) for r in group}
            assert len(vals)==1
            print("weight",t,"terminals",len(group),"summary / with actor / leaf",*vals.pop())
    return edges


def max_split(d,k,edges):
    # Orient paired axes cyclically around each square. Split remaining edges.
    paired = 2*(d-k)
    occ = Counter()
    splits = 0
    for (lo,x),(a,b) in edges.items():
        if x >= paired:
            occ.update((a,b))
            splits += 1
        else:
            y = x ^ 1
            high = ((lo >> y) & 1) == (x & 1)
            occ[b if high else a] += 1
    assert len(occ)==2**d and set(occ.values())=={k}
    assert splits==(2*k-d)*2**(d-1)
    return splits


def patterns(d):
    # A digit is the nonempty set of destinations for a layer of edges.
    # 1 = low only, 2 = high only, 3 = both.
    by_k = Counter()
    mirror = 0
    for p in product((1,2,3), repeat=d):
        mirror += all(a == {1:2,2:1,3:3}[b] for a,b in zip(p,p[::-1]))
        loads = [(t if t and p[t-1]&2 else 0) +
                 (d-t if t<d and p[t]&1 else 0) for t in range(d+1)]
        by_k[max(loads)] += 1
    assert by_k=={d:3**d} and mirror==3**(d//2)
    return sum(by_k.values()), mirror


def main():
    oid, stock = load_stock()
    print("archived source",oid)
    for d in range(1,9):
        edges = stock_cube(d,stock)
        out = [max_split(d,k,edges) for k in range((d+1)//2,d+1)]
        print("d",d,"inputs",len(edges),"leaf and joint symmetry pattern counts",patterns(d),
              "min slots", (d+1)//2,d, "max split counts",out)
    # Independent brute force on actual edges, without layer assumptions.
    for d in (1,2,3):
        edges = stock_cube(d,stock)
        best = Counter()
        for p in product((1,2,3), repeat=len(edges)):
            occ = [0]*(2**d)
            for (a,b),digit in zip(edges.values(),p):
                occ[a]+=bool(digit&1)
                occ[b]+=bool(digit&2)
            k=max(occ)
            best[k]=max(best[k],p.count(3))
        assert set(best)==set(range((d+1)//2,d+1))
        assert all(best[k]==(2*k-d)*2**(d-1) for k in best)
        print("unrestricted brute force",d,3**len(edges),"PASS")


if __name__=="__main__":
    main()
