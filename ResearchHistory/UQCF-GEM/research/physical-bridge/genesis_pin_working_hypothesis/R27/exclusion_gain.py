"""Exact same-score controls for the archived exclusion. SymPy, assertions on."""
import contextlib,io
import sympy as s
if not __debug__: raise RuntimeError("Enable assertions")
with contextlib.redirect_stdout(io.StringIO()):
    from exclusion_witness import H,Q,z,X,bracket,leading,t,K,S,tr
    from incompatibility_identity import P
I=s.I
R=s.Rational
def pair(W,A):
    return s.simplify((W*A).trace())
assert min(leading(X+R(3,4770)*bracket(1)))>0
# Physical sigma = F^(-dagger) W F^(-1) / tr(H^-1 W).
# All tests represented by A in the coefficient frame have score tr(W A)/tr(H^-1 W).
J=s.Matrix([[0,1,-1],[-1,0,0],[1,0,0]])
T=I*J
assert pair(T,H.inv())==0
assert all(pair(T,p)==0 for p in P)
assert pair(T,Q)==-262 and pair(T,X)==0
assert pair(z*z.H,Q)==0 and pair(H,Q)==0
print('Trace-neutral direction, seven zero projector pairings, bracket pairing',pair(T,Q))
Ht=S+I*t*K
assert pair(T,Ht.inv())==0
eps=R(1,10**8)
W=[z*z.H+eps*(H+sign*T) for sign in (-1,1)]
for sign in (-1,1):
    m=leading(H+sign*T)
    print("Strictly positive block minors",sign,m)
    assert min(m)>0
norm=pair(W[0],H.inv())
assert norm==pair(W[1],H.inv()) and norm>0
def score(i,A):
    return s.simplify(pair(W[i],A)/norm)
assert all(score(0,p)==score(1,p)>0 for p in P)
assert score(0,X)==score(1,X)<0
assert score(0,Q)==-score(1,Q)>0
print("Identical seven projector values", [s.N(score(0,p),10) for p in P])
print("Common signed X value",s.N(score(0,X),12))
print("Opposite D values",s.N(score(0,Q),12),s.N(score(1,Q),12))
# Separate pure-ray control: exact equality only of relative profiles.
q=s.Matrix([1,0,(-40+I)/s.sqrt(1601)])
B=[q*q.H,(q*q.H).conjugate()]
assert all(pair(B[0],p)==pair(B[1],p) for p in P)
assert pair(B[0],X)==pair(B[1],X)<0
assert pair(B[0],Q)<0<pair(B[1],Q)
assert pair(B[0],H.inv())!=pair(B[1],H.inv())
print("Pure pair: proportional profiles, raw bracket pairings",[pair(b,Q) for b in B])
# Real radial comparison: feasible completion at small t implies one at larger t.
alpha,u=s.symbols("alpha u",real=True)
Z=X+u*bracket(alpha)
assert s.simplify((1+alpha)*Z/2+(1-alpha)*Z.conjugate()/2-X-alpha*u*bracket(1))==s.zeros(3)
print("Primal nesting identity verified")
print("PASS")
