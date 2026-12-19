"""Exact rational interval checks for the four-ray study. Python 3 and SymPy."""
from itertools import combinations,product
from sympy import I,eye,Poly,oo,symbols,Rational as Q,Matrix,sqrt
edges=list(combinations(range(4),2))
H=0*eye(4)
for (i,j),w in zip(edges,[502,505,508,511,-514,517]):
    H[i,j]=w*I
    H[j,i]=-w*I
x=symbols('x')
S=1557699
f=Poly(x**4-S*x**2+606361230864,x)
assert (x*eye(4)-H).det().expand()==f.as_expr()
assert f.count_roots(891,892)==1 and f.count_roots(892,oo)==0 and f.discriminant()!=0
lo,hi=f.refine_root(891,892,eps=Q('1e-35'))
assert 2*lo**2>S and S/hi**2-1>Q('.98')**2
class Box:
    def __init__(self,l,h=None):
        self.l=Q(l);self.h=Q(h) if h is not None else self.l
        assert self.l<=self.h
    def __add__(a,b):
        b=box(b);return Box(a.l+b.l,a.h+b.h)
    __radd__=__add__
    def __neg__(a):return Box(-a.h,-a.l)
    def __sub__(a,b):return a+-box(b)
    def __rsub__(a,b):return box(b)+-a
    def __mul__(a,b):
        b=box(b);v=[u*w for u in [a.l,a.h] for w in [b.l,b.h]]
        return Box(min(v),max(v))
    __rmul__=__mul__
    def __truediv__(a,b):
        b=box(b);assert b.l>0
        return a*Box(1/b.h,1/b.l)
    def bound(a):return max(abs(a.l),abs(a.h))
    def mid(a):return (a.l+a.h)/2
def box(a):return a if isinstance(a,Box) else Box(a)
D=Box(lo**2,hi**2)
p=[(D+q-S)/(4*D-2*S) for q in (H**2).diagonal()]
assert all(a.l>0 for a in p)
A,B,C,E=p
print('Shares', [float(q.mid()) for q in p])
# Real eigenvector sign obstruction for a whole spectral band.
bounds=[('.118','.123'),('.244','.256'),('.232','.249'),('.170','.196')]
for q,(a,b) in zip(p,bounds):
    lower=q*(1-q-Q(1)/Q('1.96'))
    upper=q*(Q('2.04')*(1-q)-1)/2
    assert lower.l>Q(a)**2 and upper.h<Q(b)**2
gaps=[]
for signs in product([-1,1],repeat=3):
    Z=sum(Box(*w)*k for w,k in zip(bounds,(1,)+signs))
    assert Z.l>0 or Z.h<0
    gaps.append(min(abs(Z.l),abs(Z.h)))
print('All eight real sign choices excluded. Minimum margin',float(min(gaps)))
# K coordinates, zero row sums. Only the two last imaginary variables vary.
a,b,c=map(Q,['-.01913','.033146','.057927'])
r=[a,b,-A-a-b,E-Q(1,2)-a-b,Q(1,2)-B-E+b,Q(1,2)-C-E+a]
den=[p[i]*p[j] for i,j in edges]
def evaluate(y,z):
    t=[c,y,-c-y,z,c-z,y+z]
    m2=[(box(h)*h+box(k)*k)/d for h,k,d in zip(r,t,den)]
    f1=sum(m2)-box(S)/D
    det=A*B*C-A*(r[3]*r[3]+z*z)-B*(b*b+y*y)-C*(a*a+c*c)+2*((r[3]*a-c*z)*b+(a*z+r[3]*c)*y)
    f2=det-A*B*C*E*2*(2-box(S)/D)
    j11=2*(y/den[1]+(y+c)/den[2]+(y+z)/den[5])
    j12=2*(z/den[3]+(z-c)/den[4]+(y+z)/den[5])
    return [f1,f2],[[j11,j12],[2*(a*z+c*r[3]-B*y),2*(a*y-b*c-A*z)]],m2
y0,z0=map(Q,['-.019661275995629127','.1063964857713801'])
rad=Q('1e-9')
F,J,_=evaluate(Box(y0),Box(z0))
L=Matrix([[q.mid() for q in row] for row in J]).inv()
_,Jall,dist=evaluate(Box(y0-rad,y0+rad),Box(z0-rad,z0+rad))
res=max(sum(F[k]*L[i,k] for k in range(2)).bound() for i in range(2))
lip=max(sum((int(i==j)-sum(Jall[k][j]*L[i,k] for k in range(2))).bound() for j in range(2)) for i in range(2))
print('Center shift',float(res),'Lipschitz bound',float(lip))
assert res+lip*rad<rad
assert all(0<q.l<q.h<1 for q in dist)
for idx,expected in [(3,'.52390217'),(4,'.39978440')]:
    assert (Q(expected)-Q('.0000001'))**2<dist[idx].l<dist[idx].h<(Q(expected)+Q('.0000001'))**2
    assert dist[idx].h<Q('.534')**2
    print('Trace distance',float(sqrt(1-(502+3*idx)**2/D.mid())),float(sqrt(1-dist[idx].mid())))
# B and C terms cannot be parallel or antiparallel.
assert Q('.244')+Q('.232')>Q('.123')+Q('.196')
assert max(Q('.256')-Q('.232'),Q('.249')-Q('.244'))<Q('.170')-Q('.123')
# Real endpoints straddling the target sum of squared overlaps
for idx,(u,v) in enumerate([('.043','-.020'),('-.050','-.065')]):
    u,v=map(Q,[u,v])
    e=E-Q(1,2)-u-v
    h=[box(u),box(v),-A-u-v,e,Q(1,2)-B-E+v,Q(1,2)-C-E+u]
    assert (A*B-u*u).l>0
    assert (A*B*C+2*u*v*e-A*e*e-B*v*v-C*u*u).l>0
    M=sum(q*q/d for q,d in zip(h,den))
    print('Real sum of squared overlaps',float(M.mid()))
    assert M.h<(box(S)/D).l if idx==0 else M.l>(box(S)/D).h
print('PASS')
