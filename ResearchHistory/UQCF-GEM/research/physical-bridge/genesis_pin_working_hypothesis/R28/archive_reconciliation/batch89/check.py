"""Exact finite controls. Python 3, standard library only."""
from itertools import product,combinations
from fractions import Fraction as F
def dist2(x,y):
    return sum((a-b)**2 for a,b in zip(x,y))/4
rays=[(j,0,k) for j,k in [(1,0),(0,1),(-1,0),(0,-1)]]
rotate=lambda r:(r[2],r[1],-r[0])
dephase=lambda r:(0,0,r[2])
for a,b in combinations(rays,2):
    assert dist2(a,b)==dist2(rotate(a),rotate(b))
    assert rotate(a)!=a and rotate(rotate(a))!=rotate(a)
p,q=(F(3,5),0,F(4,5)),(F(3,5),0,F(-4,5))
assert dist2(p,q)==dist2(dephase(p),dephase(q)) and dephase(p)!=p
def tv(x,y):
    return sum(abs(a-b) for a,b in zip(x,y))/2
states=[tuple(F(x,4) for x in r) for r in product(range(5),repeat=3) if sum(r)==4]
def collapse(r):
    return r[0]+r[2],r[1],0
assert all(collapse(collapse(x))==collapse(x) for x in states)
def test(t):
    a,b,c=t
    return ((b[0]-a[0])*(c[1]-a[1])!=(c[0]-a[0])*(b[1]-a[1])
            and all(tv(x,y)==tv(collapse(x),collapse(y)) for x,y in combinations(t,2)))
triples=list(combinations(states,3))
assert test([(F(1,2),0,F(1,2)),(0,1,0),(F(1,4),F(3,4),0)])
print(len(triples),sum(map(test,triples)))
# Dimension-free criterion, two qutrit controls. Rational row reduction.
def rank(rows):
    pivots={}
    for row in rows:
        for i in range(len(row)):
            x=row[i]
            if not x: continue
            if i not in pivots:
                pivots[i]=[v/x for v in row]
                break
            row=[v-x*y for v,y in zip(row,pivots[i])]
    return len(pivots)
idx=range(3)
for last,expected in [((0,1,1),1),((0,0,1),2)]:
    rows=[]
    for v in [(1,0,0),(1,1,0),last]:
        P=[[F(a*b,sum(x*x for x in v)) for b in v] for a in v]
        assert sum(P[i][i] for i in idx)==1
        for i,j in product(idx,repeat=2):
            assert sum(P[i][k]*P[k][j] for k in idx)==P[i][j]
            rows.append([(i==k)*P[l][j]-P[i][k]*(l==j) for k,l in product(idx,repeat=2)])
    assert 9-rank(rows)==expected
    print("commutant dimension",9-rank(rows))
# Singular control
rows=[]
moved=0
for v,n in [((1,0,0),1),((1,1,0),2),((1,0,1),1)]:
    assert v[n]==0
    P=[[F(a*b,sum(x*x for x in v)) for b in v] for a in v]
    B=[[P[i][j] if (i==0)==(j==0) else 0 for j in idx] for i in idx]
    moved+=int(P!=B)
    assert sum(B[i][i] for i in idx if i!=n)==1 and B[n][n]==0
    for i,j in product(idx,repeat=2):
        rows.append([(i==k)*P[l][j]-P[i][k]*(l==j) for k,l in product(idx,repeat=2)])
assert 9-rank(rows)==1 and moved==2
print("singular pairs: 3 distances preserved, 2 positive states moved")
