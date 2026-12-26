"""Independent exact control reconstruction of the supplied 27D model.
Not a third-party review or search. Tested with SymPy 1.14.0.
"""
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
for label,rows,Tgoal,Kgoal,sgoal in [
    ("identity",identity,24*D,target,a),
    ("removed Gram",badgram,sp.diag(q(377,42),q(631,42)),target,0),
    ("removed full K",badsign,24*D, W*eta*sp.Matrix([[0,q(4,5)],[q(6,5),0]])*W,0)]:
    T,K=stocks(rows);eq(T,Tgoal);eq(K,Kgoal);eq(suff_leak(rows,z),sgoal)
    assert (T==24*D)==(label!="removed Gram")
    assert (K==target)==(label!="removed full K")
    rr=tuple(r*Wi for r in rows);count=0
    for E in effects:
        actual=pull(E,rr);expected=pull(E,base)
        for B in priors:
            eq(tr(B*(actual-expected)));count+=1
    assert count==30
    for B in priors:
        expected=q(17,4032) if label=="identity" else 0
        eq(J(rows,B,z),expected)
        eq(J(tuple(P*r for r in rows),B,P*z),expected)
        whiten=Wi*B*Wi;ev=list(whiten.eigenvals())
        assert all(v>q(1,10) for v in ev)
        if label=="identity":assert J(rows,B,z)>q(17,233280000000)
    Tp,Kp=stocks(tuple(P*r for r in rows))
    eq(Tp,T);eq(Kp,K);eq(suff_leak(tuple(P*r for r in rows),P*z),sgoal)
    print(label+": both nulls, 30/30 actual priors, diagnostic, exact Gram/K and complex pointer covariance checked")
# Mathematical plane perturbation control, not an additional physical state.
# Plane P0 is span(z,x), P1 is span(w,x), and w has a complex component along u.
w=q(399,401)*z+I*q(40,401)*u
normal=I*q(40,401)*z+q(399,401)*u
eq(w.H*w,sp.eye(1));eq(w.H*normal,sp.zeros(1))
P0=h(z)+h(x);P1=h(w)+h(x)
eq((P1-P0)**2,q(40,401)**2*(h(z)+h(u)))
A0=rt(a)*w*ex
R=x*ex+w*eu+normal*(I*ex+eu)/20
B=x*ex+normal*eu
F=B-3*R/2
U=w*ex+x*eu+normal*(ex+I*eu)/30
V=x*ex+normal*eu
eq(B.H*A0,sp.zeros(2));eq(P1*B*eu.T,sp.zeros(3,1))
Rhat=P1*R;Uhat=P1*U;Rp=R-Rhat;Up=U-Uhat
eq(Rp.H*Uhat,sp.zeros(2))
K=(R+F).H*U+V.H*(R+3*F)/rt(3)
Kh=(Rhat+F).H*Uhat+V.H*(Rhat+3*F)/rt(3)
eq(K-Kh,(R+F).H*Up+V.H*Rp/rt(3))
def WW(R,F):return 22*R.H*R+66*F.H*F+21*(R.H*F+F.H*R)
eq(WW(R,F)-WW(Rhat,F),22*Rp.H*Rp+21*(Rp.H*F+F.H*Rp))
cross=sp.re(tr(Rhat.H*F))
eq(WW(Rhat,F)[0,0],22*fro2(Rhat)+41*fro2(Rhat*eu.T)+66*fro2(F*ex.T)+42*cross)
print("Complex plane rotation, projected null, exact K/W perturbation identities checked")
