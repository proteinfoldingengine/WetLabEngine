"""Checks for the access-profile result. Python 3 with SymPy and assertions enabled."""
from itertools import combinations, product
import sympy as s
from sympy import I, Rational as Q, Matrix as M, sqrt, eye, diag, zeros

if not __debug__:
    raise RuntimeError("assertions required")
PARENT = "01f7d1d738473842b3e956d5b273847363838309"
x,y,z = [eye(3)[:,j] for j in range(3)]
points = (x,y,z,-(2*x+3*y+6*z)/7)
k = (x-y)/sqrt(2)
K = M.hstack(*(k.cross(e) for e in (x,y,z)))
strengths = (s.S.Zero,Q(1,3),Q(1,2),Q(3,5),Q(7,10),Q(9,10))
edges = list(combinations(range(4),2))
signs = (-1,1)
D = diag(1,1,-1,-1)

def simp(v):
    return s.simplify(s.expand(v))
def clean(A):
    return A.applyfunc(simp)
def vec(v):
    a,b,c = v
    return M([[c,a-I*b],[a+I*b,-c]])
def T(v):
    return diag(vec(v),vec(v))
def S(v):
    return diag(vec(v),-vec(v))
def F(v):
    return diag(vec(v),vec(diag(-1,-1,1)*v))
def sq(v):
    return simp(v.dot(v))
def val(r,H):
    return simp((r*H).trace())
def rotation(R):
    assert clean(R.T*R)==eye(3) and simp(R.det())==1
def reject(f,*args):
    try:
        f(*args)
    except AssertionError:
        return
    raise ValueError("mutation accepted")

assert abs(M.hstack(*(v-points[-1] for v in points[:3])).det())==Q(18,7)
R = {e:(-eye(3)+4*k*k.T+e*2*sqrt(2)*K)/3 for e in signs}
for U in R.values():
    rotation(U)
    assert U*k==k
assert (R[1]-R[-1]).rank()==2
u=s.symbols('u',real=True)
assert simp(1+u/(2*(1+u))-(u+(1+u**2)/(1+u))-u*(1-4*u)/(2*(1+u)))==0
assert simp(u+(1-u)*Q(2,3)*Q(3,4)-(1+u)/2)==0
print("Two rotations and common axis, affine determinant, metric and positivity polynomial verified.")

rows=[]
for t in strengths:
    p,q=(1+t)/2,(1-t)/2
    states=[(eye(4)+diag(p*vec(v),-q*vec(v)))/4 for v in points]
    for e,U in R.items():
        H=[diag(vec(w),vec(U*w)) for w in (x,y,z)]
        assert clean(H[0]*H[1]-I*H[2])==zeros(4)
        b=[M([val(r,h) for h in H]) for r in states]
        for i,j in edges:
            delta=points[i]-points[j]
            actual=simp(4*sq(b[i]-b[j])/sq(delta))
            rows.append(((t,e,i,j),actual))
            if j<3:
                assert actual==(t*t if (i,j)==(0,1) else (1+t*t)/2)
    A=T(k)
    a=t*k
    L=sqrt(1+t*t)
    assert clean(A*A)==eye(4)
    for v,rho in zip(points,states):
        assert val(rho,A)==val(rho,S(a))==simp(a.dot(v)/2)
        for axis in (x,y,z):
            h=diag(t,t,1)*axis
            assert val(rho,T(axis))==val(rho,F(h))
    outside=diag((eye(2)+vec(k))/2,zeros(2))
    assert val(outside,A)==1 and val(outside,S(a))==t
    for j,axis in enumerate((x,y)):
        b=(axis-t*t*z)/L
        B=F((axis-t*z)/L)
        for v,rho in zip(points,states):
            assert val(rho,B)==val(rho,S(b))==simp(b.dot(v)/2)
        c=(-1)**j/(sqrt(2)*L)
        assert clean((A*B+B*A)/2-c*D)==zeros(4)
        comm=A*B-B*A
        assert clean(comm.H*comm-4*(1-c*c)*eye(4))==zeros(4)
        cross1=simp(t*a.dot((axis-z)/sqrt(2)))
        cross2=simp(L*b.dot(k)/sqrt(2))
        assert simp(cross1-cross2-(-1)**j*(t*t-1)/2)==0
        h=simp(a.dot(b))
        G={(i,l):((1+i*l*h)*eye(4)+S(i*a+l*b))/4 for i,l in product(signs,repeat=2)}
        assert clean(sum(G.values(),zeros(4)))==eye(4)
        assert clean(sum((i*g for (i,l),g in G.items()),zeros(4))-S(a))==zeros(4)
        assert clean(sum((l*g for (i,l),g in G.items()),zeros(4))-S(b))==zeros(4)
        assert abs(h)<1
        for g in G.values():
            assert clean(g-g.H)==zeros(4)
            for offset in (0,2):
                block=g[offset:offset+2,offset:offset+2]
                det=simp(block.det())
                assert simp(block.trace())>0 and det==t*t*(1-4*t*t)/(32*(1+t*t))
                assert bool(det>=0)==bool(t<=Q(1,2))
    print("t =",t,"common profile tests", "feasible" if t<=Q(1,2) else "incompatible",
          "| distance floors", "feasible" if 5*t*t<=2 else "incompatible")

# Independent direct metric in integer coordinates.
P=[M(v) for v in [(7,0,0),(0,7,0),(0,0,7),(-2,-3,-6)]]
expected={}
for n,d in [(0,1),(1,3),(1,2),(3,5),(7,10),(9,10)]:
    t=Q(n,d)
    for i,j in ((0,1),(0,2),(0,3),(1,2),(1,3),(2,3)):
        X,Y,Z=P[i]-P[j]
        perp=1-Q((X-Y)**2,2*(X*X+Y*Y+Z*Z))
        for e in (1,-1):
            expected[t,e,i,j]=t*t+Q(2,3)*(1-t*t)*perp

def validate(data,parent=PARENT,count=72):
    assert parent==PARENT and len(data)==len(expected)==count
    assert len(dict(data))==len(data) and dict(data)==expected
validate(rows)
reject(validate,rows[1:])
reject(validate,rows+[rows[0]])
reject(validate,rows[1:]+[rows[1]])
reject(validate,[(rows[0][0],-1)]+rows[1:])
reject(rotation,-eye(3))
reject(validate,rows,'0'*40)
reject(validate,rows,PARENT,71)
print("72 metric rows, 12 joint tests, profile controls, outside-state counterexamples and seven mutations verified.")
