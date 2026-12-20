"""Exact compatibility census on Section 4.19 contrast subsets. Python 3, SymPy."""
from itertools import combinations, product
from sympy import Matrix, Rational as Q, sqrt
def pts(rows):return [Matrix(r)/1000 for r in rows]
X=pts([(601,600,600),(600,-602,-600),(-600,600,-603),(-604,-600,600)])
Y=pts([(110,170,260),(120,-180,-270),(-130,190,-280),(-140,-200,290)])
def norm2(v):return v.dot(v)
def squared_radius(rows):
    # A positive affine combination of boundary points at the center certifies optimality.
    B=Matrix.hstack(*(x-rows[0] for x in rows[1:]))
    G=B.T*B
    weights=G.inv()*G.diagonal().T/2
    assert min(weights)>0 and sum(weights)<1
    a=rows[0]+B*weights
    r=norm2(a-rows[0])
    assert all(norm2(x-a)==r for x in rows)
    return r
def fits(r,s):
    # sqrt(r)+sqrt(s) <= 2 using rationals only.
    return r+s<=4 and (4-r-s)**2>=4*r*s
rad={}
for name,V in [('X',X),('Y',Y)]:
    for k in [2,3,4]:
        for S in combinations(range(4),k):
            key=name+''.join(str(i+1) for i in S)
            rad[key]=squared_radius([V[i] for i in S])
x,y='X1234','Y1234'
assert len(rad)==22 and rad[x]>1>rad[y] and fits(rad[x],rad[y])
assert rad[x]==Q(2086981661891212798849,1927025532837596304000)
K={a:{b for b in rad if fits(rad[a],rad[b])} for a in rad}
assert all((a in K[b])==(b in K[a]) for a,b in product(rad,repeat=2))
assert all(K[a]<=K[b] for a,b in product(rad,repeat=2) if rad[a]>=rad[b])
faces={a for a in rad if a[0]=='X' and len(a)==4}
assert K[x]<K[y] and K[y]-K[x]==faces|{x}
assert all(K[x]<K[f]<K[y] for f in faces)
assert all(K[f]==set(rad)-{x} for f in faces)
assert all(K[a]==set(rad) for a in K[x])
assert all(fits(rad[a]/4,rad[b]/4) for a,b in product(rad,repeat=2))
for a in sorted(rad):
    print(a,'minimum weight %.9f'%(float(sqrt(rad[a]))/2),'compatible',len(K[a]))
print('Ordered compatible pairs',sum(map(len,K.values())),'of',len(rad)**2)
print('Witnesses',sorted(K[y]-K[x]))
print('All 484 ordered comparisons symmetric. Three nested partner sets.')
print('Half-scale restricted census: all compatible.')
print('PASS')
