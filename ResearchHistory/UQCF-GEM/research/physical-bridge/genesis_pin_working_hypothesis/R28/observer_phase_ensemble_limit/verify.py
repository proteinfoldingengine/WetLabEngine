"""PECL prospective exact verifier; run python verify.py (SymPy)."""
import sympy as s
from itertools import product
I=s.I
R=s.Rational
def eq(A,B):
    return all(s.expand_complex(x).simplify()==0 for x in A-B)
def rho(v):
    return v*v.conjugate().T
def kron(A,B):
    return s.kronecker_product(A,B)
e0,e1,e2=[s.eye(3)[:,j] for j in range(3)]
swap=s.zeros(9)
for i,j in product(range(3),repeat=2):
    swap[3*j+i,3*i+j]=1
anti=(s.eye(9)-swap)/2
rows=[]
for (a,b),h,z,t in product([(R(3,5),R(4,5)),(R(5,13),R(12,13))],[e2,3*I*e1/5+4*e2/5],[1,I,(3+4*I)/5,-1],[0,R(1,3),R(2,3),1]):
    q=a*a
    w=(1+t)/2 if isinstance(t,s.Basic) else R(1+t,2)
    k=t*z
    probs=[]
    for v in [b*e1,b*h]:
        plus=rho(a*z*e0+v)
        minus=rho(-a*z*e0+v)
        M=rho(a*e0)+rho(v)+k*a*e0*v.conjugate().T+s.conjugate(k)*v*a*e0.T
        assert eq(M,w*plus+(1-w)*minus)
        prod=kron(M,M)
        independent=w*w*kron(plus,plus)+w*(1-w)*(kron(plus,minus)+kron(minus,plus))+(1-w)**2*kron(minus,minus)
        same=w*kron(plus,plus)+(1-w)*kron(minus,minus)
        assert eq(prod,independent)
        # independent scalar calculation using determinant, no swap matrix
        det=q*(1-q)*(1-t*t)
        assert s.simplify(s.trace(anti*prod)-det)==0
        assert s.simplify(s.trace(anti*same))==0
        assert s.simplify(s.trace(anti*kron(plus,minus))-2*q*(1-q))==0
        assert eq(plus*plus,plus) and eq(minus*minus,minus)
        probs.append(det)
    assert probs[0]==probs[1]
    rows.append((str(a),str(h),str(z),str(t),str(probs[0])))
assert len(set(rows))==64
# Negative controls: missing, duplicate, substituted, wrong value; full canonical index identity.
expected={(str(a),str(h),str(z),str(t)) for a,h,z,t in product([R(3,5),R(5,13)],[e2,3*I*e1/5+4*e2/5],[1,I,(3+4*I)/5,-1],[0,R(1,3),R(2,3),1])}
def valid(rr):
    return len(rr)==len(expected) and {r[:4] for r in rr}==expected and all(s.sympify(r[-1])==s.sympify(r[0])**2*(1-s.sympify(r[0])**2)*(1-s.sympify(r[3])**2) for r in rr)
assert valid(rows)
for bad in [rows[:-1],rows+[rows[0]],rows[:-1]+[rows[0]],rows[:-1]+[rows[-1][:-1]+("99",)]]:
    assert not valid(bad)
import hashlib,json
print("canonical cases",len(rows),"target matrices",2*len(rows))
print("four rejecting controls passed")
print("canonical sha256",hashlib.sha256(json.dumps(rows,separators=(",",":")).encode()).hexdigest())
