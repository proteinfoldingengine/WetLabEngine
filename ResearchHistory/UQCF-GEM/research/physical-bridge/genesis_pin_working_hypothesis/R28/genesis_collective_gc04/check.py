"""GC04. Rational interval endpoints, outward square roots. Run without -O."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt
assert __debug__
D=10**14
class I:
    def __init__(self,a,b=None):
        self.l,self.u=Q(a),Q(a if b is None else b)
        assert self.l<=self.u
    def __add__(s,t):
        t=box(t)
        return I(s.l+t.l,s.u+t.u)
    __radd__=__add__
    def __neg__(s): return I(-s.u,-s.l)
    def __sub__(s,t): return s+-box(t)
    def __rsub__(s,t): return box(t)+-s
    def __mul__(s,t):
        t=box(t)
        a=[x*y for x in (s.l,s.u) for y in (t.l,t.u)]
        return I(min(a),max(a))
    __rmul__=__mul__
    def __truediv__(s,t):
        t=box(t)
        assert t.l>0
        return s*I(1/t.u,1/t.l)
def box(t): return t if isinstance(t,I) else I(t)
def root(t):
    t=box(t)
    assert t.l>=0
    return I(Q(isqrt(int(t.l*D*D)),D),Q(isqrt(int(t.u*D*D))+1,D))
def sq(x): return x*x
def report(x): return (x.l*100000//1,-(-x.u*100000//1))

# Triple controls on amplitudes, including infeasibility
for v in [(1,1,1,3),(1,1,1,2),(2,3,4,10),(9,8,1,10),(3,4,5,6)]:
    a,b,c=(Q(k,v[-1]) for k in v[:3])
    m=1-a*a-b*b-c*c
    print(v, 'impossible' if m+2*a*b*c<0 else 3 if m-2*a*b*c>0 else 2)
edges=[(i,(i+1)%4) for i in range(4)]
def counts(sign):
    return [sum(all(s[i]*s[j]==e for (i,j),e in zip(edges,sign) if k not in (i,j))
                for s in product([-1,1],repeat=4) if k==4 or s[k]==1)
            for k in range(5)]
assert counts([1,1,1,-1])==[2,2,2,2,0]
assert counts([1]*4)==[2]*5
a,b,c,d=1,4,3,2
assert a-b-(b-c)+c-d+d+a==0
print("sign counts (four rim deletions, full)",counts([1,1,1,-1]),counts([1]*4))

C=(1+root(2)/2)/2
cos=[(root(6)+root(2))/4,I(Q(1,2)),root(2)/2,root(3)/2]
x=[-v/root(1+sq(v)) for v in cos]
z=[root(1-2*sq(v)) for v in x]
f=[(1+v)/2 for v in x]
assert all(0<v.l<=v.u<Q(1,2) for v in f)
assert all(f[i].u<f[j].l for i,j in [(0,3),(3,2),(2,1)])
g=[(1+2*x[i]*x[j]+e*z[i]*z[j])/2 for (i,j),e in zip(edges,[1,1,1,-1])]
assert all(0<v.l<=v.u<1 for v in g)
def test(h):
    H=[h,I(0),I(0),I(0)]
    p=[root((v-(1-C)*sq(u))/C) for v,u in zip(f,H)]
    r=[root(1-sq(v)-sq(u)) for v,u in zip(p,H)]
    w=[]
    for (i,j),v in zip(edges,g):
        P,R=p[i]*p[j],r[i]*r[j]
        t=(v-sq(P)-sq(R))/(2*P*R)
        assert 0<t.l<=t.u<1
        w.append(t)
    def pair(a,b): return a*b-root(1-sq(a))*root(1-sq(b))
    return pair(*w[:2])-pair(*w[2:]),w
N=100
boxes=[test(I(Q(11*k,50*N),Q(11*(k+1),50*N)))[1] for k in range(N)]
print("cosines x 100000",report(I(min(v.l for w in boxes for v in w),max(v.u for w in boxes for v in w))))
left,right=test(I(0))[0],test(I(Q(11,50)))[0]
assert left.l>0>right.u
print("closure difference x 100000",report(left),report(right))
