"""Exact equality-pattern census. Python standard library, assertions enabled."""
from collections import Counter
from itertools import combinations, product
from math import gcd
if not __debug__:
    raise RuntimeError("Enable assertions")

# Local order 0,2,1,3,4,5,6. Code numbers follow first appearance.
W=(36,36,36,36,-10,-3,-131)
D=(1,-1,0,0,0,0,0)
H=(1139,1139,-432,-432,-1419,5,0)
K=(-49,-49,18,18,62,0,0)
assert all(sum(row)==0 for row in (W,D,H,K))
def codes(a=(0,)):
    if len(a)==7:
        yield a
        return
    for j in range(max(a)+2):
        yield from codes(a+(j,))
def aggregate(row,a):
    return [sum(x for x,k in zip(row,a) if j==k) for j in range(max(a)+1)]
def restrict(rows,constraint):
    i=next((i for i,x in enumerate(constraint) if x),None)
    if i is None:
        return rows
    return [[x*constraint[i]-v[i]*constraint[j] for j,x in enumerate(v) if j!=i] for v in rows]
def direction(d,h,k):
    # Canonical rational coordinates of (h+sqrt(530)k)/d, or vertical.
    if not d:
        return (0,1,0) if h or k else None
    m=gcd(d,h,k)*(1 if d>0 else -1)
    return (d//m,h//m,k//m)
def image(rows):
    return frozenset(filter(None,(direction(*v) for v in zip(*rows))))
def profile(a,sign):
    n=max(a)+1
    w=aggregate(W,a)
    if sum(bool(x) for x in w)==2:
        return None
    rows=restrict([aggregate(v,a) for v in (D,H,K)],w)
    rows[0]=[sign*x for x in rows[0]]
    lines=image(rows)
    dim=min(2,len(lines))
    lost=set()
    for i,j in combinations(range(n),2):
        diff=restrict([[(k==i)-(k==j) for k in range(n)]],w)[0]
        assert any(diff)
        plane=image(restrict(rows,diff))
        if len(plane)<dim:
            assert len(plane)==dim-1
            lost.add(next(iter(plane),None))
    return (dim,next(iter(lines)) if dim==1 else None,frozenset(lost))
def fits(a,b):
    if a[0]>b[0]:
        a,b=b,a
    if a[0]==0 or (a[0]==b[0]==1 and a[1]!=b[1]):
        return not a[2] and not b[2]
    if a[0]==1 and b[0]==2:
        return a[1] not in b[2]
    return True
def census():
    allcodes=list(codes())
    assert len(allcodes)==877
    sides=[{x:y for x in allcodes if (y:=profile(x,s)) is not None} for s in (1,-1)]
    print('Local patterns per list',len(sides[0]))
    result=Counter()
    small=Counter()
    examples={}
    for (x,a),(y,b) in product(sides[0].items(),sides[1].items()):
        same=x[1]==0
        if same!=(y[1]==0):
            continue
        ok=fits(a,b)
        result[same,ok]+=1
        if not ok:
            cost=12-max(x)-max(y)-int(same)
            small[same,cost]+=1
            examples.setdefault((same,cost),(x,y))
    for same in [True,False]:
        print("Shared endpoints tied",same,"compatible",result[same,True],"excluded",result[same,False])
        if result[same,False]:
            m=min(k for s,k in small if s==same)
            print("Minimum distinct tie requirements",m,"example",examples[same,m])
    print("Total",sum(result.values()),"excluded",sum(v for (s,k),v in result.items() if not k))
    return sides,result
if __name__=='__main__':
    sides,result=census()
    assert len(sides[0])==len(sides[1])==814
    assert result=={(True,True):29200,(True,False):384,(False,True):357458,(False,False):54706}
    first,second=sides
    assert all(fits(v,v) for v in first.values())
    def flip(a):
        return tuple(1-i if a[1] and i<2 else i for i in (a[1],a[0],*a[2:]))
    assert all(fits(first[a],second[flip(a)]) for a in first)
    count=Counter()
    for x,a in first.items():
        for y,b in second.items():
            if x[1]!=y[1]:
                continue
            k=int(fits(a,b))+int(fits(a,second[flip(y)]))
            count[k]+=1
            if not k:
                assert 12-max(x)-max(y)-int(x[1]==0)>=5
    print('Compatible under 0, 1 or 2 assignments of endpoint scores',sorted(count.items()))
    assert count=={0:47802,1:14576,2:379370}
    x=(0,1,2,3,0,0,0)
    y=(0,1,2,3,4,4,4)
    assert all(not fits(first[x],second[j]) for j in (y,flip(y)))
    for u,v in [(x,(0,1,-3,2,0,0,0)),(y,(0,1,3,4,2,2,2))]:
        assert sum(i*j for i,j in zip(v,W))==0
        assert all((u[i]==u[j])==(v[i]==v[j]) for i,j in combinations(range(7),2))
    print('Five ties witness and 814 matched controls PASS')
    print('PASS')
