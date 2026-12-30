"""Exact direct 27D counterconstruction. Inherited basis and effects adapted from pinned be020de6 verify_controls.py; new compensated-anchor test. No random search."""
from itertools import combinations
import sympy as sp
if not __debug__:raise RuntimeError("Assertions required")
q=sp.Rational; rt=sp.sqrt; I=sp.I
a,b=q(9,14),q(5,14)
D=sp.diag(a,b); W=sp.diag(rt(a),rt(b)); Wi=W.inv()
eta=1/rt(3); tau=2*eta*rt(a*b); X=sp.Matrix([[0,1],[1,0]])
priors=(D-rt(3)*X/7,D-3*X/7)
z,x,u=sp.eye(3).columnspace(); ex=sp.Matrix([[1,0]]); eu=sp.Matrix([[0,1]])
def eq(lhs,rhs=0):
    d=lhs-rhs
    if isinstance(d,sp.MatrixBase):assert d.applyfunc(sp.simplify)==sp.zeros(*d.shape),d
    else:assert sp.simplify(d)==0,d
def tr(A):return sp.simplify(sp.trace(A))
def h(v):return v*v.H
def fro2(A):return tr(A.H*A)
# Direct construction of the 27D embedding from its nine Hermitian directions.
eye=sp.eye(3)
basis=[eye/rt(3),sp.diag(1,-1,0)/rt(2),sp.diag(1,1,-2)/rt(6)]
rays=[z,x,u]
for p,r in combinations((z,x,u),2):
    basis.extend([(p*r.H+r*p.H)/rt(2), I*(p*r.H-r*p.H)/rt(2)])
    rays.extend([(p+k*r)/rt(2) for k in (1,-1,I,-I)])
ops=[rt(q(8,3))*basis[0]]+[f/rt(24) for f in basis[1:]]
C=sp.Matrix.hstack(*(sp.kronecker_product(sp.Matrix([op[i,j] for op in ops]),ptr)
    for j,ptr in ((1,(z+x+u)/rt(3)),(2,z)) for i in range(3)))
assert C.shape==(27,6)
gram=(C.H*C).applyfunc(sp.simplify)
eq(gram[:3,:3],sp.diag(1,22,1)/24)
def pull(E,rows):
    return sum((c*rows[i].H*rows[j] for (i,j),c in E.todok().items()),sp.zeros(2)).applyfunc(sp.simplify)
base=(z*ex,x*ex,u*ex,z*eu,x*eu,u*eu)
identity=tuple(r*W for r in base)
# Published exact signed/relaxed-Gram control (a90b96b...).
badgram=(rt(a)*u*ex,rt(a)*x*eu,2*eta*rt(b)*x*ex,rt(b)*u*eu,rt(q(11,21))*u*eu,rt(b)*z*ex)
# Published exact Gram/relaxed-sign control (f43f967...).
c,s=rt(q(31,42)),rt(q(11,42))
v0=sp.Matrix([2*c,I*s])/rt(5); v3=sp.Matrix([-2*s,I*c])/rt(5)
badsign=tuple(r*W for r in (u*v0.H*Wi,x*ex,rt(122)/15*u*ex,u*v3.H*Wi,4*eta/5*z*ex+q(6,5)*x*eu,z*eu))
tag0=sp.diag(1,22,1)
target=tau*eu.T*ex
# Precompute actual 15 effects, different grouping from certificate verifier.
effects=[]
for ray in rays:
    t=sp.Matrix([tr(f.H*(6*h(ray)-eye))/(3*rt(3)) for f in basis])
    A=sp.kronecker_product(t.H,eye)*C
    effects.append((18*A.H*A).applyfunc(sp.simplify))
assert len(effects)==15
def stocks(rows):
    A0,R,U,A3,V,S=rows
    for M,v in [(A0.H*A0,a),(R.H*R,a),(A3.H*A3,b),(S.H*S,b),
                (R.H*S+S.H*R,0),(U.H*U+V.H*V,1),(U.H*V+V.H*U,0)]:
        eq(tr(M),v);eq(tr(X*M))
    eq((3*R/2+eta*S).H*A0,sp.zeros(2))
    eq((3*S/2+eta*R).H*A3,sp.zeros(2))
    G=U.H*U+V.H*V
    T=22*(R.H*R+S.H*S)+21*eta*(R.H*S+S.H*R)+G+A0.H*A0+A3.H*A3
    K=(R+eta*S).H*U+V.H*(S+eta*R)
    eq(24*pull(gram,rows),T)
    eq(tr(T),24);eq(tr(X*T))
    return T.applyfunc(sp.simplify),K.applyfunc(sp.simplify)
def suff_leak(rows,normal):return sp.simplify(sum(fro2(normal.H*r) for r in rows[:3]))
def J(rows,B,normal):
    unweighted=tuple(r*Wi for r in rows)
    out=sp.Matrix.vstack(*(normal.H*r for r in unweighted[:3]))
    return sp.simplify(q(17,2592)*tr(tag0*out*B*out.H))
P=sp.Matrix([[0,0,I],[1,0,0],[0,1,0]])
eq(P.H*P,eye)

# Pure rational coefficients for the complex anchor.
k2=q(243,20); k=rt(k2); eq(k,3*rt(a)/(2*eta*rt(b)))
n=a/(1+k2); detG=k2*n*n; d0=a-detG/(a-b)
v=(d0-n)/(k2-1); w=n-v
assert 0<v<n and 0<w<n
p,t=rt(w),rt(v)
A0=x*sp.Matrix([[p,I*t]])+u*sp.Matrix([[-I*k*t,-k*p]])
Q=(D-A0.H*A0).applyfunc(sp.simplify)
eq(tr(Q),b);eq(Q.det());assert Q[0,0]>0 and Q[1,1]>0
A3=z*sp.Matrix([[rt(Q[0,0]),Q[0,1]/rt(Q[0,0])]])
eq(A3.H*A3,Q)
rows=(A0,identity[1],identity[2],A3,identity[4],identity[5])
def check(rows, expected_gram=True, expected_null=True, expected_silent=True, expected_prob=True):
 A,R,U,A3,V,S=rows
 K=((R+eta*S).H*U+V.H*(S+eta*R)).applyfunc(sp.simplify)
 N=((3*R/2+eta*S).H*A).applyfunc(sp.simplify)
 N2=((3*S/2+eta*R).H*A3).applyfunc(sp.simplify)
 eq(K,target);eq(N2,sp.zeros(2));eq(tr(N));eq(tr(X*N));assert (N==sp.zeros(2))==expected_null
 T=24*pull(gram,rows);assert (T.applyfunc(sp.simplify)==24*D)==expected_gram
 rr=tuple(r*Wi for r in rows);same=0
 for E in effects:
  M=pull(E,rr)-pull(E,base)
  for B in priors: same+=int(sp.simplify(tr(B*M))==0)
 assert (same==30)==expected_prob
 for B in priors:
  val=J(rows,B,z);assert (val==0)==expected_silent
 print('Gram exact:',expected_gram,'full K exact:',True,'first null exact:',expected_null,'second null exact:',True,'actual probabilities:',same,'silence:',expected_silent)
 return N
print('Rational squared amplitudes',w,v,'residual det',Q.det().simplify())
N=check(rows,True,False,True,True)
# Removing the compensating second anchor preserves ray means and the silent cut, but fails exact Gram.
check((A0,*identity[1:3],identity[3],*identity[4:]),False,False,True,True)
check(identity,True,True,False,True)
# Common pointer coordinate covariance, transform the normal and all coefficient rows.
rot=tuple(P*r for r in rows)
eq(pull(gram,rot),pull(gram,rows))
for E in effects: eq(pull(E,rot),pull(E,rows))
for B in priors:eq(J(rot,B,P*z))
# Nonzero matrix despite zero real prior traces.
assert N[0,0]!=0;eq(N[0,0],3*rt(a)*p/2);eq(N[1,1],-N[0,0]);eq(N[0,1]+N[1,0]);print('All 30 actual probabilities, exact full Gram/K and second null retained; first full null violated; two silent priors. Covariance checked.')
