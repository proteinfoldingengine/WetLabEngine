"""Exact deterministic controls for F16/Q02-R28-RAW-CARRIER-READOUT-DOMAIN.
Run: python3 verify_raw_carrier_readout_domain.py
Requires SymPy. No RNG, source execution, numerical campaign or new physical event.
Uses the original stored JSON as data, independently pinned by Git blob digest.
"""
import hashlib
import json
import sys
from pathlib import Path
import sympy as s

R = s.Rational
I = s.eye(3)
P = s.diag(1,0,0)
Q = I-P
z,x,u = [I[:,i] for i in range(3)]
P1 = I-(z+x)*(z+x).T/2
P2 = I-(z+x+u)*(z+x+u).T/3
effects = (Q,P1,P2)
K = (P,(I-P1)*Q,(I-P2)*P1*Q,P*P2*P1*Q,Q*P2*P1*Q)
C = K[-1]
E = C.H*C
M = s.Matrix([[R(1,2),-R(1,3)],[0,R(2,3)]])
assert C[1:,1:] == M and C*z == s.zeros(3,1)
assert sum((k.H*k for k in K),s.zeros(3)) == I
def readings(r): return s.Matrix([s.trace(a*r) for a in effects])
def prob(r): return s.trace(C*r*C.H)
def inverse(y):
    d=2*y[1]-1
    a=y[0]-d
    b=1-R(3,2)*y[2]
    return s.Matrix([[a,b],[b,d]])
def predict(y): return y[0]/4+11*y[1]/18+y[2]/2-R(23,36)
def pinch(r): return P*r*P+Q*r*Q
D=P-Q
W=s.kronecker_product(P,s.Matrix([1,0]))+s.kronecker_product(Q,s.Matrix([0,1]))
assert W.H*W == I and D.H*D == I
Eaff=Q/4+11*P1/18+P2/2-23*I/36
assert Eaff-E == s.Matrix([[0,-R(17,36),-R(1,6)],[-R(17,36),0,0],[-R(1,6),0,0]])
for i in range(3):
    for j in range(3):
        r=I[:,i]*I[:,j].T
        joint=W*r*W.H
        reduced=s.Matrix(3,3,lambda a,b: sum(joint[2*a+t,2*b+t] for t in range(2)))
        assert reduced==pinch(r)
        for k in K: assert k*r*k.H==k*pinch(r)*k.H
        if i==j or i>0 and j>0: assert s.trace((Eaff-E)*r)==0
# Independent symbolic entry derivation and covariance.
a,d,br,bi,vxr,vxi,vur,vui=s.symbols('a d br bi vxr vxi vur vui',real=True)
r=s.Matrix([[1-a-d,vxr-s.I*vxi,vur-s.I*vui],[vxr+s.I*vxi,a,br+s.I*bi],[vur+s.I*vui,br-s.I*bi,d]])
y=readings(r)
expected=s.Matrix([a+d,(1+d)/2-vxr,R(2,3)-R(2,3)*(br+vxr+vur)])
assert s.simplify(y-expected)==s.zeros(3,1)
assert s.simplify(predict(y)-prob(r))==-R(17,18)*vxr-vur/3
assert s.simplify(inverse(readings(pinch(r)))-s.Matrix([[a,br],[br,d]]))==s.zeros(2)
assert s.simplify(readings(r)-readings(pinch(r)))==s.Matrix([0,-vxr,-R(2,3)*(vxr+vur)])
# The purely imaginary cross direction is invisible to these real effects (not absent).
assert s.simplify((readings(r)-readings(pinch(r))).subs({vxr:0,vur:0}))==s.zeros(3,1)
T=s.Matrix([[0,s.I,0],[1,0,0],[0,0,1]])
assert T.H*T==I
for e in (*effects,E):
    assert s.simplify(s.trace(T*e*T.H*T*r*T.H)-s.trace(e*r))==0

archive=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2]/"single_occurrence_reference"/"upstream-result.json"
raw=archive.read_bytes()
assert hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()=="acd549981b935bd014966c09783492be5e586a87"
arch=json.loads(raw)["cases"]["before_transport_original"]

def enc(v):
    if isinstance(v,s.MatrixBase): return [[str(v[i,j]) for j in range(v.cols)] for i in range(v.rows)]
    return str(v)
p0=R(9,14)
norm=p0*R(5,4)+(1-p0)*R(1,2)
p1=p0*R(5,4)/norm
assert (norm,p1)==(R(55,56),R(9,11))
n=z+x+u
out={}
for name,p,i in (("before",p0,0),("after",p1,1)):
    rho=p*n*n.T/3+(1-p)*P
    y=readings(rho)
    v=rho[1:,0]
    assert v==s.Matrix([p/3,p/3])
    assert y-readings(pinch(rho))==s.Matrix([0,-p/3,-4*p/9])
    assert y-readings(D*rho*D)==2*(y-readings(pinch(rho)))
    for k in K:
        assert k*rho*k.H==k*pinch(rho)*k.H==k*D*rho*D*k.H
    assert inverse(y)==s.Matrix([[p,p],[p,-p/3]])
    assert inverse(y).det()==-4*p*p/3
    assert prob(rho)==17*p/108 and predict(y)==-29*p/108
    assert prob(pinch(rho))==prob(rho)==predict(readings(pinch(rho)))
    assert all(abs(float(val)-obs)<1e-12 for val,obs in zip(y,arch["original_readings_"+name]))
    assert abs(float(prob(rho))-arch["actual_closure_weights"][i])<1e-12
    out[name]={"p":enc(p),"readings":enc(y),"pinch_gap":enc(y-readings(pinch(rho))),"sign_flip_gap":enc(y-readings(D*rho*D)),"actual_closure":enc(prob(rho)),"misapplied_predictor":enc(predict(y)),"reconstructed_block_det":enc(inverse(y).det())}
H=s.Matrix([[0,R(1,2),-R(1,2)],[R(1,2),-1,0],[-R(1,2),0,1]])
assert s.trace(H)==0 and readings(H)==s.zeros(3,1) and s.trace(E*H)==R(11,36)
assert max(sum(abs(H[i,j]) for j in range(3)) for i in range(3))==R(3,2)
rplus=I/3+H/12
rminus=I/3-H/12
for rr in (rplus,rminus):
    assert s.trace(rr)==1 and all(rr[:j,:j].det()>0 for j in range(1,4))
assert readings(rplus)==readings(rminus)==s.Matrix([R(2,3)]*3)
assert prob(rplus)-prob(rminus)==R(11,216)
out["collision"]={"readings":enc(readings(rplus)),"closure_plus":enc(prob(rplus)),"closure_minus":enc(prob(rminus)),"gap":enc(prob(rplus)-prob(rminus)),"lower_eigenvalue_bound":"5/24"}
out["controls"]="exact five-leg completeness and blindness on all nine matrix units; flag isometry and sign-flip; general complex entry formula, canonical real recovery, imaginary null and simultaneous complex-frame covariance; archived decimals within 1e-12; strict-positive same-reading collision"
out["domain"]="finite qutrit, exact rational/symbolic; no RNG, no empirical occurrence"
print(json.dumps(out,indent=2,sort_keys=True))
