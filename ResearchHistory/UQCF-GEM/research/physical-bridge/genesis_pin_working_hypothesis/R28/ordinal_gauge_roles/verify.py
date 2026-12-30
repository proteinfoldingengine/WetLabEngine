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
# Fixed exact inherited interval lower bounds; test a predeclared margin 1/50.
L=l*l
gaps=[S.a-1-L,p.sq().a-L,yb2.a-L,zb2.a-L,F(65,81)-L,F(65,81)-p.sq().b]
assert min(gaps)>F(1,50), [(float(g)) for g in gaps]
print("PASS six strict calibrated ordinal margins > 1/50 in squared weights")
def edge(i,j): return tuple(sorted((i,j)))
def decode(G):
    ordered=sorted(G,key=G.get)
    if G[ordered[3]]>=G[ordered[4]]: return None
    E=set(ordered[:4])
    adj={i:{j for j in range(5) if j!=i and edge(i,j) in E} for i in range(5)}
    if sorted(map(len,adj.values()))!=[1,1,1,2,3]: return None
    h=next(i for i in adj if len(adj[i])==3)
    a=next(i for i in adj if len(adj[i])==2)
    if a not in adj[h]: return None
    B=adj[h]-{a}
    if len(B)!=2 or any(len(adj[i])!=1 for i in B):return None
    yy=adj[a]-{h}
    if len(yy)!=1:return None
    y=next(iter(yy))
    if len(adj[y])!=1:return None
    b,z=sorted(B,key=lambda i:G[edge(a,i)],reverse=True)
    if G[edge(a,b)]==G[edge(a,z)]:return None
    return h,z,a,b,y
def fixture(same=False):
    low={(0,1):F(1,20),(0,2):F(1,21),(0,3):F(1,22),(2,4):F(1,23)}
    # If same, exact automorphism swaps 1 and 3. All entries real positive.
    if same: low={e:F(1,20) for e in low}
    G={e:low.get(e,F(1,10)) for e in ((i,j) for i in range(5) for j in range(i+1,5))}
    if not same: G[2,3]=F(3,20)
    return G
def psd(G): return all(sum(x for e,x in G.items() if i in e)<1 for i in range(5))
def sq(G):return {e:x*x for e,x in G.items()}
def transport(G,p):return {edge(p[i],p[j]):x for (i,j),x in G.items()}
G=fixture();assert psd(G)
assert len(set(G[e] for e in [(0,1),(0,2),(0,3),(2,4)]))==4
for p0 in permutations(range(5)):
    assert decode(sq(transport(G,p0)))==p0
# all four small edges tied: internal order does not matter
G0={e:(F(1,20) if x<F(1,10) else x) for e,x in G.items()}
assert psd(G0)
for p0 in permutations(range(5)):assert decode(sq(transport(G0,p0)))==p0
symmetric=fixture(True); assert psd(symmetric)
swap=(0,3,2,1,4)
assert transport(symmetric,swap)==symmetric
assert decode(sq(symmetric)) is None
# Tie across selected/unselected cutoff, still PSD.
tie=G.copy();tie[0,4]=max(G[e] for e in [(0,1),(0,2),(0,3),(2,4)])
assert psd(tie) and decode(sq(tie)) is None
# Flip ordering at a: roles swap without other graph changes.
flip=G.copy();flip[1,2],flip[2,3]=flip[2,3],flip[1,2]
assert psd(flip) and decode(sq(flip))==swap
# Discrete exact ray rephases ±1, ±i preserve squared magnitude.
for p0 in permutations(range(5)):
    X=transport(G,p0)
    phases=[1,1j,-1,-1j,1]
    # pairs of exact phase coordinates: unit squared norm
    for (i,j),v in X.items():
        u=phases[i].conjugate()*phases[j]
        assert F(int(u.real)**2+int(u.imag)**2)*v*v==v*v
print("PASS 240 transported PSD ordinal fixtures; symmetric sibling, cutoff tie, flipped order, exact unit phase controls")
