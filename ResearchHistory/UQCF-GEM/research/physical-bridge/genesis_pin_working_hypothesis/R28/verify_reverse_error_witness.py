"""Deterministic exact author checks; no optimization or random sampling."""
import sympy as s
import json
from itertools import combinations, product
assert __debug__
checks=0
def eq(a,b):
    global checks
    if isinstance(a,s.MatrixBase):
        assert a.shape==b.shape and all(s.simplify(t)==0 for t in a-b),(a,b)
    else: assert s.simplify(a-b)==0,(a,b)
    checks+=1
def positive(m):
    global checks
    eq(m,m.H)
    for k in range(1,m.rows+1):
        for ix in combinations(range(m.rows),k):
            assert s.simplify(m.extract(ix,ix).det()).is_nonnegative is True
            checks+=1
def pr(v):return v*v.H/(v.H*v)[0]
I=s.eye(3); E=s.eye(5); z,x,u=I.columnspace(); f0,f1,f2,f3,f4=E.columnspace()
k=s.kronecker_product
P0=I-pr(z); P1=I-pr(z+x); P2=I-pr(z+x+u)
legs=[I-P0,(I-P1)*P0,(I-P2)*P1*P0,(I-P0)*P2*P1*P0,P0*P2*P1*P0]
W=sum((k(t,f) for t,f in zip(legs,E.columnspace())),s.zeros(15,3))
eq(W.H*W,I)
def partial(R,C,dd):
    return sum((k(v.H,s.eye(dd))*R*k(v,s.eye(dd)) for v in C.columnspace()),s.zeros(dd))
def cross(W0,ss,dd):
    return partial(W0*ss*u.H*W0.H,I,dd)
n,l=cross(W,x,5),cross(W,z,5)
a,b,c,d=f1-f3,f1+f4,f2-f3,f2-f4
eq(n,(a*c.H+b*d.H)/6); eq(l,f0*c.H/3)
witness=s.trace(l.H*l*n)
eq(witness,s.Rational(1,27))
eq(s.trace(n),0);eq(s.trace(l),0)
# Independent certificate of both needed norm bounds, via all principal minors.
positive(E/4-n.H*n);positive(E/4-l.H*l)
eq((n.H*n).charpoly().as_expr().factor(),(lambda t: t**3*(t-s.Rational(1,4))*(t-s.Rational(1,36)))((n.H*n).charpoly().gen))
# Exact shared grading for N only, and L only.
J=s.Matrix.hstack(f0,f1,-f2,-f4,-f3)
eq(J**2,E);eq(J.H,J);eq(J*n*J,-n)
J_L=2*pr(f0)-E
eq(J_L*l*J_L,-l);eq(s.trace(l.H*l*(n-J_L*n*J_L)/2),0)
# For any common off-diagonal compression, the odd word vanishes by grading.
for grading in (J,J_L):
    no=(n-grading*n*grading)/2;lo=(l-grading*l*grading)/2
    eq(grading*no*grading,-no);eq(grading*lo*grading,-lo)
    eq(s.trace(lo.H*lo*no),0)
    positive(E/4-no.H*no);positive(E/4-lo.H*lo)
Ps=[pr(f0),pr(f1)+pr(f3-f4),pr(f2)+pr(f3+f4)]
As=[s.zeros(3),pr(-z+x-2*u),pr(z+x)+pr(u)]
def logical(W0,AA,BB,dd):
    eq(sum(BB,s.zeros(dd)),s.eye(dd))
    F=sum((k(A,B) for A,B in zip(AA,BB)),s.zeros(3*dd))
    return W0.H*F*W0
def errors(M):return [M[0,0],M[1,1],1-M[2,2]]
eq(logical(W,As,Ps,5),pr(u))
Q=Ps[2];P=E-Q
G=logical(W,As[1:],[P,Q],5)
eq(G,pr(u)+pr(z)/6)
# Named nonprojective binary POVM (strictly positive overlapping supports).
B=(3*P+Q)/4
positive(B);positive(E-B)
H=logical(W,As[1:],[B,E-B],5)
err=errors(H);delta=max(err)
assert delta>=s.Rational(1,6561);checks+=1
# Identity/null embedding preserves the entire logical state and attains exact target locally.
WI=k(I,f0); eq(WI.H*WI,I)
eq(logical(WI,[pr(u)],[E],5),pr(u))
eq(cross(WI,x,5),s.zeros(5));eq(cross(WI,z,5),s.zeros(5))
# Complex common coordinate change; all physical objects transported.
R=s.Matrix.hstack(s.I*f2,f4,f0,f3,-f1)
V=s.Matrix([[s.Rational(3,5),4*s.I/5,0],[4*s.I/5,s.Rational(3,5),0],[0,0,s.I]])
eq(R.H*R,E);eq(V.H*V,I)
W2=k(V,R)*W
n2,l2=cross(W2,x,5),cross(W2,z,5)
eq(n2,R*n*R.H);eq(l2,R*l*R.H)
eq(s.trace(l2.H*l2*n2),witness)
eq(logical(W2,[V*A*V.H for A in As],[R*B*R.H for B in Ps],5),pr(u))
# Extra empty record directions neither erase the invariant nor lower this bound.
T=s.eye(7)[:,:5];W7=k(I,T)*W
eq(W7.H*W7,I)
n7,l7=cross(W7,x,7),cross(W7,z,7)
eq(n7,T*n*T.H);eq(l7,T*l*T.H);eq(s.trace(l7.H*l7*n7),witness)
eq(logical(W7,As,[T*Ps[0]*T.H+s.eye(7)-T*T.H]+[T*B*T.H for B in Ps[1:]],7),pr(u))
# Scalar certificate only; general inequality is analytic, not enumerated.
eq(witness**2/9,s.Rational(1,6561))
print(json.dumps({"finding":"F16/Q02-R28-REVERSE-ERROR-WITNESS","checks":checks,
"odd_trace":str(witness),"uniform_binary_error_lower_bound":"1/6561",
"relaxed_quiet_binary_errors":[str(t) for t in errors(G)],
"overlap_binary_errors":[str(t) for t in err],
"three_alternative_error":"0","stationary_error":"0","complex_and_extension":"pass",
"domain":"fixed five-leg isometry, exact named controls; no numerical campaign; bound nonsharp"},indent=2,sort_keys=True))
