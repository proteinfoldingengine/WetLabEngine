"""Exact finite checks for F16/Q02-R28-MINIMAL-CONDITIONAL-DISTINCTION."""
import sympy as s
import json
from itertools import product
assert __debug__
n=0
def clean(A):return A.applyfunc(s.expand)
def eq(a,b):
    global n
    if isinstance(a,s.MatrixBase):
        assert a.shape==b.shape and all(s.simplify(v)==0 for v in a-b),(a,b)
    else: assert s.simplify(a-b)==0,(a,b)
    n+=1
def pr(a):return a*a.H/(a.H*a)[0]
def proj(cols,d):
    if not cols:return s.zeros(d)
    A=clean(s.Matrix.hstack(*cols))
    A=s.Matrix.hstack(*A.columnspace())
    return clean(A*(A.H*A).inv()*A.H)
I=s.eye(3); E=s.eye(5); z,x,u=I.columnspace(); f=E.columnspace()
P0=I-pr(z);P1=I-pr(z+x);P2=I-pr(z+x+u)
K=[I-P0,(I-P1)*P0,(I-P2)*P1*P0,(I-P0)*P2*P1*P0,P0*P2*P1*P0]
k=s.kronecker_product
W=sum((k(t,v) for t,v in zip(K,f)),s.zeros(15,3))
eq(W.H*W,I); U=pr(u);eq(K[2].H*K[2],U/3)
Z,X,Y=[(W*a).reshape(3,5) for a in (z,x,u)]
eq(Z,z*f[0].T)
eq(X,(z*(f[1]-f[3]).T+x*(f[1]+f[4]).T)/2)
eq(Y,(z*(f[2]-f[3]).T+x*(f[2]-f[4]).T+u*(f[2]+2*f[4]).T)/3)
M=6*Y*X.H
eq(M,s.Matrix([[1,0,0],[0,-1,0],[0,2,0]]))
eq(Y*Z.H,s.zeros(3))
# Independent reduction by environment basis contractions of the full ket-bra.
def traceE(R):
    return sum((k(I,v.H)*R*k(I,v) for v in f),s.zeros(3))
eq(6*traceE(W*u*x.H*W.H),M)
eq(traceE(W*u*z.H*W.H),s.zeros(3))
eq(M.rank(),2);eq(M.H.rank(),2)
eq(proj(M.columnspace(),3),pr(z)+pr(x-2*u))
eq(proj(M.H.columnspace(),3),pr(z)+pr(x))
# Intersection = perpendicular to both kernels of range projectors.
intersection=I-proj((I-proj(M.columnspace(),3)).columnspace()+
                    (I-proj(M.H.columnspace(),3)).columnspace(),3)
eq(intersection,pr(z));eq(intersection*M*intersection,pr(z))
# For given positive carrier A, maximize the quiet-safe complementary effect:
# annihilate all quiet record slices on support(A).
def best_record(A,Z0,X0):
    cols=[]
    for a in A.columnspace():
        cols.extend([clean((a.H*Z0).T),clean((a.H*X0).T)])
    return E-proj([v for v in cols if v!=s.zeros(5,1)],5)
def test_given(W0,As,Z0,X0,expected=None):
    eq(sum(As,s.zeros(3)),I)
    F=s.zeros(15)
    for A in As:
        B=best_record(A,Z0,X0)
        eq(B.H,B);eq(B*B,B)
        F+=clean(k(A,B))
    P=clean(W0.H*F*W0)
    p=s.simplify((u.H*P*u)[0])
    eq(P,p*U)
    for i,j in product(range(3),repeat=2):
        R=I[:,i]*I[:,j].H
        eq(s.trace(clean(F*W0*R*W0.H)),s.trace(P*R))
    if expected is not None:eq(p,expected)
    return p
plus=pr(z+x);minus=pr(z-x)
three=test_given(W,[plus,minus,U],Z,X,1)
# These are illustrative attainable upper bounds for fixed binary choices ONLY.
binary={}
for key,A in [('z',pr(z)),('x',pr(x)),('u',U),('plus',plus),('minus',minus),
              ('soft_plus',(I+plus)/2),('both_full',I/2)]:
    p=test_given(W,[A,I-A],Z,X)
    assert (1-p).is_positive
    binary[key]=str(p)
# Positive control: remove the off-diagonal u row of M, preserving the
# isometry via a different record association, not the original channel.
Y1=(z*(f[2]-f[3]).T+x*(f[2]-f[4]).T+s.sqrt(5)*u*f[2].T)/3
W1=s.Matrix.hstack(W*z,W*x,Y1.reshape(15,1))
eq(W1.H*W1,I);eq(6*Y1*X.H,s.diag(1,-1,0))
eq(Y1*Z.H,s.zeros(3))
eq(test_given(W1,[plus,I-plus],Z,X,1),1)
# Stationary isometry: local carrier alone suffices.
WI=k(I,f[0]);ZI,XI=[(WI*t).reshape(3,5) for t in (z,x)]
eq(test_given(WI,[U,I-U],ZI,XI,1),1)
# Complex carrier phase/rotation, independent record permutation and phase.
V=s.Matrix([[s.Rational(3,5),4*s.I/5,0],[4*s.I/5,s.Rational(3,5),0],[0,0,s.I]])
T=s.Matrix.hstack(s.I*f[2],f[4],f[0],f[3],-f[1])
eq(V.H*V,I);eq(T.H*T,E)
W2=clean(k(V,T)*W)
Z2,X2,Y2=[(W2*t).reshape(3,5) for t in (z,x,u)]
eq(6*Y2*X2.H,V*M*V.H);eq(Y2*Z2.H,s.zeros(3))
eq(I-proj((I-proj((clean(V*M*V.H)).columnspace(),3)).columnspace()+
          (I-proj((clean(V*M.H*V.H)).columnspace(),3)).columnspace(),3),V*pr(z)*V.H)
eq(test_given(W2,[V*A*V.H for A in (plus,minus,U)],Z2,X2,1),1)
print(json.dumps({"domain":"fixed one-qutrit five-leg isometry; exact named controls; analytic arbitrary complex POVM theorem",
                  "checks":n,"range_intersection":"span(z)","compression":"[z]",
                  "three_branch":str(three),"fixed_binary_quiet_safe_maxima":binary,
                  "modified_isometry_binary":"1","identity_binary":"1","complex_covariance":"1"},
                 sort_keys=True,indent=2))
