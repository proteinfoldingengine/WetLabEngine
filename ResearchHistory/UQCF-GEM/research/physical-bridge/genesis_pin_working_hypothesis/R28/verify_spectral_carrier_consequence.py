"""Deterministic symbolic certificates for the spectral carrier consequence.
No numerical search, inherited code execution, or RNG. Matrices reconstructed
from the pinned upstream.py, README.md, and predictive_consumer.py.
"""
import sympy as s
I = s.I
r = s.Rational
q = s.sqrt
N = 0

def check(a, b=0):
    global N
    v = a-b
    if isinstance(v, s.MatrixBase):
        assert all(s.simplify(t) == 0 for t in v), v
    else:
        assert s.simplify(v) == 0, v
    N += 1

def positive(a):
    global N
    assert s.simplify(a).is_positive is True, a
    N += 1

def pr(v):
    return v*v.H

def ptr(R, p, c):
    return s.Matrix(p,p,lambda i,j: sum(R[i*c+k,j*c+k] for k in range(c)))

def car(R, p, c):
    return s.Matrix(c,c,lambda i,j: sum(R[k*c+i,k*c+j] for k in range(p)))

def poly(R, vals):
    t = s.Symbol("t")
    check(s.expand(R.charpoly(t).as_expr()-s.prod(t-v for v in vals)))

def spec_pair(M):
    gap = q(s.simplify((M[0,0]-M[1,1])**2+4*M[0,1]*M[1,0]))
    return ((1+gap)/2,(1-gap)/2)

z,x,u = [s.eye(3)[:,k] for k in range(3)]
n = s.Matrix([q(3),q(2),q(6)])/q(11)
AAt = (s.eye(3)-pr(n))[1:,1:]
B0 = AAt / s.trace(AAt)
target = s.Matrix([[9,-q(12)],[-q(12),5]])/14
check(B0,target)
check(s.trace(AAt),r(14,11))
t2 = (z+x+u)/q(3)
h = (z.H*t2)[0]
check(h,1/q(3))
B1 = target.copy()
B1[0,1] /= h
B1[1,0] /= h
B1 = s.simplify(B1)
check(B1,s.Matrix([[9,-6],[-6,5]])/14)
check(s.trace(AAt.inv()*B1),(15-4*q(3))/7)
positive(B0.det())
positive(B1.det())
Q=pr((x+z)/q(2))
K=(s.eye(3)+Q)/q(2)
P=s.Matrix.hstack(x,u)
H=s.simplify(P.H*K.H*K*P)
check(H,s.diag(r(5,4),r(1,2)))
d = r(55,56)
for B in (B0,B1):
    check(s.trace(H*B),d)
def build(B, tag, focus):
    F=K if focus else s.eye(3)
    V=s.Matrix.hstack(s.kronecker_product(F*x,tag),s.kronecker_product(F*u,z))
    R=s.simplify(V*B*V.H/(d if focus else 1))
    check(s.trace(R),1)
    D=ptr(R,3,3)
    C=car(R,3,3)
    T=(s.diag(q(5)/2,1/q(2))*B*s.diag(q(5)/2,1/q(2))/d if focus else B)
    T=s.simplify(T)
    W=s.Matrix(T)
    ov=(z.H*tag)[0]
    W[0,1] *= ov
    W[1,0] *= s.conjugate(ov)
    W=s.simplify(W)
    m=spec_pair(T)
    e=spec_pair(W)
    poly(R,[*m,*([0]*7)])
    poly(D,[*e,0])
    expected_car=T[0,0]*pr(tag)+T[1,1]*pr(z)
    check(C,s.simplify(expected_car))
    return R,D,C,m[0],e[0]
rows={}
for label,B,tag in (("original",B0,t2),("altered",B1,t2),("settled",B0,z)):
    for focus in (False,True):
        rows[label,focus] = build(B,tag,focus)
        _,_,C,m,e=rows[label,focus]
        if label=="settled":
            check(C,pr(z));check(m,e)
        else:
            check(s.trace((s.eye(3)-pr(z))*C),r(6,11) if focus else r(3,7))
            impurity=(11-q(73))/22 if focus else (7-q(19))/14
            poly(C,[1-impurity,impurity,0])
            positive(impurity-(m-e))
            positive(2-m-e-impurity)
        print(label, "focus" if focus else "before",
              "joint-max",s.simplify(m),"pointer-max",s.simplify(e))
expect = [
 ("original",False,r(11,14),(7+2*q(2))/14),
 ("altered",False,(7+2*q(10))/14,r(11,14)),
 ("original",True,(55+q(1705))/110,(55+q(1385))/110),
 ("altered",True,(55+q(2665))/110,(55+q(1705))/110)]
for name,focus,m,e in expect:
    check(rows[name,focus][3],m);check(rows[name,focus][4],e)
# The raw source's altered branch matches the settled pointer BEFORE selection,
# but its joint spectrum differs. The inferred spectral bound is not used by
# the source to compute its selected outcome or trigger a physical action.
check(rows["altered",False][1],rows["settled",False][1])
positive(rows["altered",False][3]-rows["settled",False][3])
low=(2*q(10)-4)/14
high=1-(q(2665)+q(1705))/110
# Rational sign certificate: sqrt(10)>31622/10000,
# sqrt(2665)>51623/1000, sqrt(1705)>41291/1000.
for n,a in ((10,r(31622,10000)),(2665,r(51623,1000)),(1705,r(41291,1000))):
    positive(n-a*a)
cert=(2*r(31622,10000)-4)/14-1+(r(51623,1000)+r(41291,1000))/110
positive(cert-r(1,100))
positive(low-high-r(1,100))
# Explicit equality controls and stationary carrier for original preparation.
# All spectra and C are checked; matching the exact pointer matrices follows by
# rotating only the pointer eigenbasis. No common physical channel is claimed.
def model(m,e,J):
    a=(1-J+e-(1-m))/2
    b=(1-J-e+(1-m))/2
    for t in (a,b,m-a,1-m-b):
        assert s.simplify(t).is_nonnegative is True, t
    e0,e1=s.eye(2)[:,0],s.eye(2)[:,1]
    # unnormalized orthogonal vectors, with norms squared m and 1-m
    v=q(a)*s.kronecker_product(e0,e0)+q(m-a)*s.kronecker_product(e1,e1)
    w=q(b)*s.kronecker_product(e1,e0)+q(1-m-b)*s.kronecker_product(e0,e1)
    check((v.H*w)[0],0)
    check((v.H*v)[0],m);check((w.H*w)[0],1-m)
    R=s.simplify(pr(v)+pr(w))
    check(ptr(R,2,2),s.diag(e,1-e))
    check(car(R,2,2),s.diag(1-J,J))
    # orthogonal vector norms already certify full joint spectrum
    return R,car(R,2,2)
models=[]
for focus in (False,True):
    m,e=rows["original",focus][3:]
    _,C=model(m,e,r(1,4))
    models.append(C)
check(*models)
# sharp lower / upper intervals for the altered branch separately
for focus in (False,True):
    m,e=rows["altered",focus][3:]
    _,C=model(m,e,m-e)
    check(C,s.diag(1-m+e,m-e))
    J=2-m-e
    _,C=model(m,e,J)
    check(C,s.diag(1-J,J))
# Identity and complete silence controls: same state, or pure fixed carrier.
D=rows["altered",False][1]
R=s.kronecker_product(D,pr(z))
check(ptr(R,3,3),D)
check(car(R,3,3),pr(z))
poly(R,[rows["altered",False][4],1-rows["altered",False][4],*([0]*7)])
# Simultaneous complex frame re-expression: spectrum and carrier impurity.
F=s.Matrix([[1,I,0],[I,1,0],[0,0,q(2)]])/q(2)
check(F.H*F,s.eye(3))
_,_,C,m,e=rows["altered",False]
poly(s.simplify(F*C*F.H),[(7+q(19))/14,(7-q(19))/14,0])
print("altered pre lower:",low)
print("altered focus upper:",high)
print("forced decrease >",r(1,100),"certified by rational",cert)
print("stationary original control: carrier diag(3/4,1/4) at both endpoints")
print("symbolic checks passed:",N)
