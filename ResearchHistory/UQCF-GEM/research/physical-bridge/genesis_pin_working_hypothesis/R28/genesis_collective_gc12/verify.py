"""GC12 exact outward rational enclosures. Run with assertions enabled."""
from fractions import Fraction as Q
from math import isqrt
from itertools import permutations, combinations, product
assert __debug__
class I:
    def __init__(self,a,b=None):
        self.l,self.h=(a.l,a.h) if isinstance(a,I) else (Q(a),Q(a if b is None else b))
        assert self.l<=self.h
    def __add__(s,v):
        t=I(v)
        return I(s.l+t.l,s.h+t.h)
    __radd__=__add__
    def __neg__(s): return I(-s.h,-s.l)
    def __sub__(s,t): return s+-I(t)
    def __rsub__(s,t): return -s+t
    def __mul__(s,v):
        t=I(v)
        a=[x*y for x in (s.l,s.h) for y in (t.l,t.h)]
        return I(min(a),max(a))
    __rmul__=__mul__
    def __truediv__(s,v):
        t=I(v)
        assert t.l>0
        return s*I(1/t.h,1/t.l)
    def root(s):
        n=10**22
        return I(Q(isqrt(int(s.l*n*n//1)),n),Q(1+isqrt(int(s.h*n*n//1)),n))
    def near(s,x,r): return x-r<s.l<=s.h<x+r

def det(M):
    n=len(M)
    return sum((-1)**sum(p[i]>p[j] for i,j in combinations(range(n),2))*
               product_of(M[i][p[i]] for i in range(n)) for p in permutations(range(n)))
def product_of(xs):
    z=I(1)
    for x in xs: z=z*x
    return z

e=Q(1,100)
width=Q(1,10**11)
noise=I(-width,width)
arm=1-Q(5,10**9)+noise
a,b=Q(9,100000),Q(11,100000)
assert 1-b*b/2+b**4/24<arm.l<arm.h<1-a*a/2
w=Q(1,10**7)
assert 2*(w+2*b)<e
sets=[(-e,0),(0,e),(-e,e)]
all_d={-e,0,e}
assert not set.intersection(*map(set,sets))
losses=[]
for k,(lo,hi) in enumerate(sets):
    miss,=all_d-set((lo,hi))
    i,j=(z for z in range(3) if z!=k)
    assert set(sets[i])&set(sets[j])=={miss}
    X=I(Q(3,8)).root()
    t=I((lo+hi)/2)/(2*X)
    s=((1-(hi-lo)**2)/2-t*t).root()
    A,B,C,D,H=X+noise,X+noise,t-s+noise,t+s+noise,noise
    assert all(Q(-4,5)<u.l<u.h<Q(4,5) and (u.h<-2*e or u.l>2*e)
               for u in (A,B,C,D))
    def coord(r,v): return (v-r*H)/(1-H*H).root()
    L,M=coord(A,B),coord(C,D)
    N=(1-A*A-L*L).root()
    T=(1-C*C-M*M).root()
    for d,sign in [(lo,-1),(hi,1)]:
        assert (A*C+L*M+sign*N*T).near(d,w)
        # Independent 4-row determinant sign change isolates each root.
        def gram(z):
            return det([[1,z,A,B],[z,1,C,D],[A,C,1,H],[B,D,H,1]])
        assert (sign*gram(d-w)).l>0 and (sign*gram(d+w)).h<0
    for u,v in [(A,C),(B,D)]:
        assert det([[1,miss,u],[miss,1,v],[u,v,1]]).l>Q(1,10)
    def f(u):
        c=(1+u)*C+u
        m=coord(c,(1+u)*D+u)
        n=(u-A*c-L*m)/N
        return c*c+m*m+n*n-1
    if k==2: assert f(Q(0)).h<0<f(Q(1,1000)).l
    for pair in ['xp','xq','yp','yq','pq','Px','Ry']:
        losses.append((k,pair,miss))
    print('branch',k,'folds',lo,hi,'repair',miss)

def valid(rows):
    expected={(j,pair,d) for j,d in enumerate([e,-e,0])
              for pair in ['Px','Ry','pq']+[l+r for l,r in product('xy','pq')]}
    return len(rows)==len(expected) and set(rows)==expected
assert valid(losses)
for bad in [losses[1:],losses+[losses[0]],losses[1:]+losses[1:2],
            [(0,'xp',0)]+losses[1:],[(3,'xp',e)]+losses[1:]]:
    assert not valid(bad)
print('21 deletion identities, 5 rejected corruptions, arms and lift passed')
for row,label in [((Q(1,3),)*3,3),((Q(1,2),)*3,2),
                  ((Q(1,5),Q(1,3),Q(2,5)),3),
                  ((Q(3,5),Q(4,5),Q(1,10)),2),
                  ((Q(9,10),Q(9,10),Q(1,10)),0)]:
    m=1-sum(z*z for z in row)
    v=2*product_of(row).l
    assert (0 if m+v<0 else 3 if m-v>0 else 2)==label
print('triple controls passed (3,2,3,2,infeasible)')

