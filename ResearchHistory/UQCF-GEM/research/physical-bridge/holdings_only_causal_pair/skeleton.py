"""Independent count using a small explicit skeleton and uniform-label forests."""
import itertools
import math
from collections import Counter
from functools import cache


@cache
def forest_given_roots(n,r):
    # T=x*(1+T^2/2!+T^3/3!+T^4/4!) for unordered labelled rooted trees.
    # Multiply Lagrange's coefficient by (n-r)! to prescribe the root identities.
    if not 1<=r<=n:
        return 0
    degree=n-r
    # Expand phi^n by counts of 2-, 3- and 4-child factors.
    scale=math.factorial(degree)
    numerator=0
    for a in range(degree//2+1):
        for b in range(degree//3+1):
            rem=degree-2*a-3*b
            if rem<0 or rem%4:
                continue
            c=rem//4
            if a+b+c>n:
                continue
            choose=math.comb(n,a)*math.comb(n-a,b)*math.comb(n-a-b,c)
            div=2**a*6**b*24**c
            numerator+=choose*(scale//div)
    count,left=divmod(r*numerator,n)
    assert left==0
    return count


@cache
def attach(n,loads):
    r=sum(loads)
    if not 1<=r<=n:
        return 0
    assignments=math.factorial(n)//(math.factorial(n-r)*math.prod(math.factorial(k) for k in loads))
    return assignments*forest_given_roots(n,r)


def count(rows):
    zero=[v for v in rows if rows[v]=={0}]
    five=[v for v in rows if rows[v]=={5}]
    named=sorted(set(rows)-set(zero)-set(five))
    root,=(v for v in named if rows[v]==frozenset.union(*rows.values()))
    assert len(zero)==14 and len(five)==3
    six,=(v for v in named if rows[v]=={6})
    others=[v for v in named if v!=root]
    options=[[p for p in named if p!=v and rows[v]<=rows[p]] for v in others]
    sums=Counter(total=0,U_enables_H=0,H_enables_U=0,neither=0)
    for selected in itertools.product(*options):
        parent=dict(zip(others,selected))
        if parent["H"]=="U" and parent["U"]=="H":
            continue
        degree=Counter(selected)
        if any(n>4 for n in degree.values()):
            continue
        total=0
        for z0,z1,z2,f in itertools.product(range(5),range(5),range(5),range(1,4)):
            loads=degree.copy()
            loads.update({root:z0+f,"H":z1,"U":z2})
            if any(n not in (0,2,3,4) for n in loads.values()):
                continue
            total+=attach(len(zero),(z0,z1,z2))*attach(len(five),(f,))
        sums["total"]+=total
        if parent["U"]=="H" and parent[six] not in ("H","U"):
            sums["U_enables_H"]+=total
        elif parent["H"]=="U" and parent[six] not in ("H","U"):
            sums["H_enables_U"]+=total
        else:
            sums["neither"]+=total
    return dict(sums)
