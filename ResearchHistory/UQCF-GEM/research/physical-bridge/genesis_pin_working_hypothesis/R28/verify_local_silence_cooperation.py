"""Finite exact author checks: one archived instrument, no random campaign."""
import json
import sympy as s
from itertools import product

count=0
def eq(a,b):
    global count
    if isinstance(a,s.MatrixBase) or isinstance(b,s.MatrixBase):
        assert a.shape==b.shape
        assert all(s.simplify(v)==0 for v in a-b),(a,b)
    else:
        assert s.simplify(a-b)==0,(a,b)
    count+=1
def pr(v):
    return v*v.H/(v.H*v)[0]
def colproj(cols,n):
    b=s.Matrix.hstack(*cols)
    assert b.rank()==len(cols)
    return b*(b.H*b).inv()*b.H
def trC(v,w):
    # record matrix from carrier x record coefficient matrices
    return v.T*w.conjugate()
def trE(v,w):
    return v*w.H
def pull(op):
    return W.H*op*W
def check_pull(op,expected):
    eq(pull(op),expected)
    # independent direct Born trace on matrix units, including complex off-diagonal
    for i,j in product(range(3),repeat=2):
        x=I[:,i]*I[:,j].H
        eq(s.trace(op*W*x*W.H),s.trace(expected*x))
I=s.eye(3); J=s.eye(5)
z,x,u=[I[:,i] for i in range(3)]
f=[J[:,i] for i in range(5)]
k0=I-pr(z); k1=I-pr(z+x); k2=I-pr(z+x+u)
K=[I-k0,(I-k1)*k0,(I-k2)*k1*k0,(I-k0)*k2*k1*k0,k0*k2*k1*k0]
W=sum((s.kronecker_product(k,e) for k,e in zip(K,f)),s.zeros(15,3))
eq(W.H*W,I)
eq(s.Matrix.hstack(*(k.reshape(9,1) for k in K)).rank(),5)
U=pr(u); G=K[2].H*K[2];eq(G,U/3)
Z,X,Y=[(W*v).reshape(3,5) for v in [z,x,u]]
eq(Z,z*f[0].T)
eq(X,(z*(f[1]-f[3]).T+x*(f[1]+f[4]).T)/2)
eq(Y,(z*(f[2]-f[3]).T+x*(f[2]-f[4]).T+u*(f[2]+2*f[4]).T)/3)
quietC=trE(Z,Z)+trE(X,X)
quietE=trC(Z,Z)+trC(X,X)
eq(quietC.rank(),2);eq(quietE.rank(),3)
PC=I-colproj(quietC.columnspace(),3)
PE=J-colproj(quietE.columnspace(),5)
v=f[1]+f[3]-f[4]
eq(PC,U);eq(PE,pr(f[2])+pr(v))
C=s.kronecker_product(PC,J); E=s.kronecker_product(I,PE)
OR=C+E-C*E; AND=C*E
check_pull(C,5*U/9);check_pull(E,5*U/9)
check_pull(AND,7*U/27);check_pull(OR,23*U/27)
R=s.eye(15)-OR
check_pull(R,I-23*U/27)
q=R*W*u
eq((q.H*q)[0],s.Rational(4,27))
eq((W*z).H*q,s.zeros(1));eq((W*x).H*q,s.zeros(1))
r=q.reshape(3,5)
eq(r,(z*(f[1]-2*f[3]-f[4]).T+x*(-f[1]-f[3]-2*f[4]).T)/9)
eq(r.rank(),2)
eq((r*r.H)*s.Rational(27,4),s.Matrix([[s.Rational(1,2),s.Rational(1,4),0],[s.Rational(1,4),s.Rational(1,2),0],[0,0,0]]))
check_pull(pr(q),4*U/27)
# Derived blockwise test, no joint entangling projector necessary
rr=[(z+x)/s.sqrt(2),(z-x)/s.sqrt(2),u]
eq(sum((pr(a) for a in rr),s.zeros(3)),I)
F=s.zeros(15); probs=[]
for a in rr:
    aZ=(a.H*Z).T; aX=(a.H*X).T; aY=(a.H*Y).T
    eq((aZ.H*aY)[0],0);eq((aX.H*aY)[0],0)
    b=pr(aY);eq(b*b,b)
    F+=s.kronecker_product(pr(a),b)
    probs.append(s.simplify((aY.H*aY)[0]))
eq(F*F,F)
check_pull(F,U)
check_pull(F/3,G)
eq(s.Matrix(probs),s.Matrix([s.Rational(1,3),s.Rational(1,9),s.Rational(5,9)]))
# Rank-one complementary effect bound: eigenvalues of PE rho_E(u) PE
restricted=PE*trC(Y,Y)*PE
lam=sorted(restricted.eigenvals().items(),key=lambda p:float(p[0]))
eq(restricted.rank(),2);eq(s.trace(restricted),s.Rational(5,9))
eq(lam[1][0],(15-s.sqrt(57))/54);eq(lam[2][0],(15+s.sqrt(57))/54)
# Dephased fine record: only f2 is silent on both z,x
quiet_diag=s.diag(*quietE.diagonal());eq(quiet_diag.rank(),4)
D=J-colproj(quiet_diag.columnspace(),5);eq(D,pr(f[2]))
check_pull(s.kronecker_product(I,D),G)
check_pull(C+s.kronecker_product(I,D)-C*s.kronecker_product(I,D),7*U/9)
# Identity with untouched pure environmental record: full local carrier available; no complement signal.
WI=s.kronecker_product(I,f[0])
eq(WI.H*s.kronecker_product(I,J-pr(f[0]))*WI,s.zeros(3))
eq(WI.H*C*WI,U)
# Quiet z alone (not x) fails specificity: original closure K4 already hits x.
eq((x.H*K[4].H*K[4]*x)[0],s.Rational(1,4))
eq((z.H*K[4].H*K[4]*z)[0],0)
# settled carrier z globally allowed, no U response.
eq((z.H*U*z)[0],0)
# environment relabeling and nontrivial real rotation: covariant optimal effects
P=s.Matrix.hstack(f[3],f[0],f[4],f[1],f[2])
R2=s.eye(5);R2[0,0]=s.Rational(3,5);R2[0,2]=s.Rational(4,5);R2[2,0]=-s.Rational(4,5);R2[2,2]=s.Rational(3,5)
for a in [P,R2]:
    eq(a.H*a,J)
    A=s.kronecker_product(I,a);WV=A*W
    for v,expected in [(E,5*U/9),(OR,23*U/27),(F,U)]:
        eq(WV.H*A*v*A.H*WV,expected)
print(json.dumps(dict(domain="one qutrit / five coherent stopped legs; exact symbolic checks",
 checks=count,local_carrier="5/9",local_environment="5/9",intersection="7/27",
 union="23/27",residual="4/27",residual_schmidt=["3/4","1/4"],
 conditional_weights=[str(p) for p in probs],conditional_effect="U",
 rank_one_environment_max=str(lam[2][0]),classical_fine_effect="U/3",
 classical_fine_plus_carrier_union="7/9"),sort_keys=True,indent=2))
