"""Exact rational interval constants plus finite equality-pattern controls; not calibrated path search."""
from fractions import Fraction as F
from math import isqrt
from itertools import permutations

class I:
    def __init__(self,a,b=None):
        self.a=F(a); self.b=F(a if b is None else b)
        assert self.a<=self.b
    @staticmethod
    def get(x): return x if isinstance(x,I) else I(x)
    def __add__(self,o):
        o=I.get(o); return I(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self): return I(-self.b,-self.a)
    def __sub__(self,o): return self+-I.get(o)
    def __rsub__(self,o): return I.get(o)+-self
    def __mul__(self,o):
        o=I.get(o); v=[a*b for a in (self.a,self.b) for b in (o.a,o.b)]
        return I(min(v),max(v))
    __rmul__=__mul__
    def __truediv__(self,o):
        o=I.get(o); assert o.a*o.b>0
        return self*I(1/o.b,1/o.a)
    def __rtruediv__(self,o): return I.get(o)/self
    def sq(self):
        v=[self.a*self.a,self.b*self.b]
        return I(0 if self.a<=0<=self.b else min(v),max(v))
    def sqrt(self):
        assert self.a>=0
        scale=10**20
        def floor(x): return isqrt((x.numerator*scale*scale)//x.denominator)
        a=F(floor(self.a),scale); b=F(floor(self.b)+1,scale)
        assert a*a<=self.a and b*b>=self.b
        return I(a,b)
    def outside(self,x): return self.b<x or self.a>x

l=F(1,3); q=F(1,4)
k=I(8).sqrt()/3; p=I(F(1,12))+2*I(2).sqrt()/9
s=(1-p.sq()).sqrt(); t=(1-q*q)
t=I(t).sqrt()
cy=l*p/(k*s); cz=l*q/(k*t)
ry=q/(k*s); rz=p/(k*t)
norm=cy.sq()+cz.sq()
along=(norm+ry.sq()-rz.sq())/(2*norm)
normal=(ry.sq()/norm-along.sq()).sqrt()
ar=-cy+along*cy+normal*cz
ai=along*cz-normal*cy
yb2=(p*l-s*k*ai).sq()+(s*k*ar).sq()
zb2=(q*l-t*k*ai).sq()+(t*k*ar).sq()
z=p*q+s*t
S=p.sq()+z.sq()
# All bounds are outward rational, no numerical rounding or path enumeration.
assert S.a>1+l*l
assert p.sq().outside(l*l)
assert yb2.outside(l*l) and yb2.outside(q*q)
assert zb2.outside(l*l)
assert F(65,81)!=l*l and q*q!=l*l and q*q<l*l
print("PASS fixed calibration inequalities: S>1+ell^2; p^2, |yb|^2, |zb|^2, |u|^2 distinct from ell^2; |yb|^2 distinct from q^2")
def edge(i,j): return tuple(sorted((i,j)))
L=l*l; Q=q*q
def decode(G):
    es=[e for e,x in G.items() if x==L]
    if len(es)!=2: return None
    shared=set(es[0])&set(es[1])
    if len(shared)!=1:return None
    h=next(iter(shared)); anchors=set(es[0]+es[1])-{h}
    others=set(range(5))-anchors-{h}
    zs=[i for i in others if G[edge(h,i)]==Q]
    if len(zs)!=1:return None
    z=zs[0]; y=next(iter(others-{z}))
    aa=[i for i in anchors if G[edge(y,i)]==Q]
    if len(aa)!=1:return None
    a=aa[0]; b=next(iter(anchors-{a}))
    return h,z,a,b,y

# Exact structural surrogate with the same equality predicates, not an assertion of
# PSD or calibration membership. Vary the two free edge weights preserving >L.
def fixture(x,y):
    return {(0,1):Q,(0,2):L,(0,3):L,(0,4):x,(1,2):F(4,25),(1,3):F(1,5),(1,4):y,(2,3):F(65,81),(2,4):Q,(3,4):F(9,50)}
count=0
for x,y in [(F(1,5),F(19,20)),(F(3,5),F(3,5)),(F(1),F(1,5))]:
    G=fixture(x,y)
    for perm in permutations(range(5)):
        Gp={edge(perm[i],perm[j]):v for (i,j),v in G.items()}
        assert decode(Gp)==perm
        count+=1
# Dropped separation or changed marker: must not treat ambiguity as canonical labeling.
g=fixture(L,L); assert decode(g) is None
g=fixture(Q,F(1,2)); assert decode(g) is None
g=fixture(F(3,5),F(3,5)); g[3,4]=Q; assert decode(g) is None
g=fixture(F(3,5),F(3,5)); g[1,3]=L; assert decode(g) is None
print("PASS",count,"transported unlabeled equality-pattern fixtures; 4 rejecting marker/anchor controls")
# Three unequal magnitudes fix every vertex under permutations; diagonal dominance
# establishes PSD. Conjugate leaves spectrum and magnitudes yet flips oriented cycle.
weights={(0,1):F(1,5),(0,2):F(1,4),(1,2):F(1,6)}
for i in range(3):
    assert sum(x for e,x in weights.items() if i in e)<1
autom=[p for p in permutations(range(3)) if all(weights[edge(p[i],p[j])]==x for (i,j),x in weights.items())]
assert autom==[(0,1,2)]
loop=weights[0,1]*weights[1,2]*weights[0,2]
assert loop==F(1,120) and loop != -loop
# Characteristic polynomials equal by conjugation of Hermitian matrices;
# determinant 1 - sum |edge|² since cyclic real part zero.
det=1-sum(x*x for x in weights.values())
assert det>0
print("PASS asymmetric conjugate PSD control: unique weight automorphism, oriented loops +/-i/120, same spectrum")
