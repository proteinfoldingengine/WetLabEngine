import itertools as it
import sympy as S
I=S.I
rat=S.Rational
J=S.eye(4)
P=S.diag(1,0,1,0)
R=S.Matrix([[rat(3,5),-rat(4,5)],[rat(4,5),rat(3,5)]])
rot=S.diag(R,R)
rho=S.diag(rat(3,8),rat(3,8),rat(1,8),rat(1,8))
H=lambda t:S.diag(t,1,t,1)
def eq(a,b):
    assert (a-b).applyfunc(S.simplify)==S.zeros(*a.shape)
def simp(x): return S.simplify(S.expand_complex(x))
def norm2(x): return simp(x*S.conjugate(x))
def proj(v): return v.H*P*v
def pair_equiv(a,b):
    # Replicated 2x2 unitaries, independent row and column phases.
    a,b=a[:2,:2],b[:2,:2]
    assert all(norm2(a[i,j])==norm2(b[i,j]) for i,j in it.product(range(2),repeat=2))
    if all(a[i,j]!=0 for i,j in it.product(range(2),repeat=2)):
        d0=b[0,0]/a[0,0]; d1=b[0,1]/a[0,1]
        l=b[1,0]/(a[1,0]*d0)
        assert all(norm2(x)==1 for x in (d0,d1,l))
        eq(S.diag(1,l)*a*S.diag(d0,d1),b)
    else:
        # Permutation support: choose row phases, column phases unity.
        l=[next(b[i,j]/a[i,j] for j in range(2) if a[i,j]!=0) for i in range(2)]
        assert all(norm2(x)==1 for x in l)
        eq(S.diag(*l)*a,b)
plus=(J,rot,rot*H(I)*rot)
minus=(J,rot,rot*H(-I)*rot)
for vs in (plus,minus):
    for v in vs:
        eq(v.H*v,J); eq(v*rho*v.H,rho)
for i,j in it.permutations(range(3),2):
    pair_equiv(plus[j]*plus[i].H,minus[j]*minus[i].H)
print('6 directed complete pair-class equivalences')
for vs,sign in ((plus,1),(minus,-1)):
    for perm in it.permutations(range(3)):
        a,b,c=[proj(vs[k]) for k in perm]
        parity=(-1)**sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
        assert simp(S.trace(rho*a*b*c))==rat(81,1250)+sign*parity*rat(72,625)*I
print('12 exact three-role moments; conjugate imaginary parts')
for t in (1,-1,I,-I,rat(3,5)+I*rat(4,5),rat(3,5)-I*rat(4,5)):
    u=rot*H(t)*rot
    assert norm2(u[0,0])==rat(337,625)-rat(288,625)*S.re(t)
    assert rat(49,625)<=norm2(u[0,0])<=1
pair_equiv(rot*H(-1)*rot,J)
assert norm2((rot*rot)[0,0])==rat(49,625)
assert norm2(S.Matrix([[0,-1],[1,0]])[0,0])==0
print('triangle squared cosine range [49/625,1]; swap excluded, identity allowed')
# Original quartet in spectral-first coordinates (0,3,1,2).
X=S.Matrix([[0,1],[1,0]]);Y=S.Matrix([[0,-I],[I,0]]);Z=S.diag(1,-1)
perm=S.eye(4)[:,[0,3,1,2]]
A=[perm.H*S.diag(m,-m)*perm for m in (X,Y,Z)]
A.append(-(2*A[0]+3*A[1]+6*A[2])/7)
B=[(J+a/2)/4 for a in A]
eq(B[2],rho)
D=H(I)
for b in B:eq(D*b*D.H,b)
for order in it.permutations(range(4)):
    gram=S.Matrix(4,4,lambda i,j:simp(S.trace(B[order[i]]*B[order[j]])))
    hub=next(i for i in range(4) if all(gram[i,j]!=rat(1,4) for j in range(4) if i!=j))
    assert order[hub]==3
    assert [order[j] for j in sorted((j for j in range(4) if j!=hub),key=lambda j:gram[hub,j],reverse=True)]==[0,1,2]
U=S.ones(4,4)/2-J
for vs in (plus,minus):
    eq(U.H*U,J)
    a,b,c=[U*proj(v)*U.H for v in vs]
    assert simp(S.trace(U*rho*U.H*a*b*c))==simp(S.trace(rho*proj(vs[0])*proj(vs[1])*proj(vs[2])))
assert rot*rho*rot.H==rho
assert rot*B[0]*rot.H!=B[0]
uneq=perm.H*S.diag(rat(7,16),rat(1,16),rat(3,16),rat(5,16))*perm
assert rot*uneq*rot.H!=uneq
for b in B:eq(J*b*J,b)
print('24 input relabelings; dense covariance, identity, native-silent and unequal-state controls')
