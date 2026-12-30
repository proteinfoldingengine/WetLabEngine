import sympy as s
from itertools import permutations, combinations
I=s.I; Q=s.Rational; eye=s.eye(2)
def clean(M): return M.applyfunc(s.simplify)
def rot(c,t): return s.Matrix([[c,t],[-t,c]])
A=rot(Q(3,5),Q(4,5)); B=rot(Q(5,13),Q(12,13))
z=(3+4*I)/5; w=s.expand(z*z); bad=s.conjugate(w)
def D(v): return s.diag(v,1)
def F(v): return (clean(A*D(v)*A.H),clean(B*D(v)*B.H))
def block(g): return s.diag(*g)
def ratio(g): return s.simplify(g[0][0,0]/g[1][0,0])
def mod2(v): return s.simplify(v*s.conjugate(v))
rho=s.diag(Q(3,8),Q(3,8),Q(1,8),Q(1,8)); P=s.diag(1,0,1,0)
G=(A,B); one=(eye,eye)
# The two blocks' overlap Gram data come from one explicit consistent lift.
roles=[s.eye(4),block(G),block(G)*block((D(z),D(z))),block(G)*block((D(w),D(w))) ]
E={}
for i,j in combinations(range(4),2):
    V=clean(roles[j]*roles[i].H); E[i,j]=(V[:2,:2],V[2:,2:])
assert E[1,2]==F(z) and E[2,3]==F(z) and E[1,3]==F(w)
wrong=dict(E); wrong[1,3]=F(bad)
assert ratio(F(w))!=ratio(F(bad))
assert s.simplify(w-bad)!=0
for edge in E:
    for k in range(2):
        assert E[edge][k].applyfunc(mod2)==wrong[edge][k].applyfunc(mod2)
    for table in [E,wrong]:
        g=table[edge]; V=block(g)
        assert clean(V*V.H)==s.eye(4)
        assert clean(V*rho*V.H)==rho
        assert s.simplify(g[0].det()/g[1].det())==1
# Shared row/column phases leave corresponding entry ratio invariant.
for v in [1,z,w,bad,-1,I]:
    g=F(v); L=s.diag(I,1); R=s.diag(z,-1)
    assert ratio(tuple(clean(L*m*R) for m in g))==ratio(g)
    assert s.simplify(ratio(g)-(Q(9,25)*v+Q(16,25))/(Q(25,169)*v+Q(144,169)))==0
# Each anchor triangle is independently realizable, even in the wrong table.
for i,j in combinations(range(1,4),2):
    v={(1,2):z,(2,3):z,(1,3):bad}[i,j]
    U=block(G); W=U*block((D(v),D(v)))
    assert clean(W*U.H)==block(wrong[i,j])
# Relative phase cycle under all role permutations of the nonanchor triangle.
phase={(1,2):z,(2,3):z,(1,3):bad}
def phase_at(i,j): return phase[i,j] if i<j else s.conjugate(phase[j,i])
for i,j,k in permutations([1,2,3]):
    assert s.simplify(phase_at(i,j)*phase_at(j,k)*phase_at(k,i)-1)!=0
# Identity/silent phases fix every native matrix, including cross-spectral entries.
# Native sector basis spans are {0,2} and {1,3} in spectral-first coordinates.
H=block((D(z),D(z)))
for inds in [(0,2),(1,3)]:
    for i in inds:
        for j in inds:
            M=s.zeros(4); M[i,j]=1
            assert clean(H.H*M*H)==M
            assert clean(s.eye(4)*M)==M
# Covariance: common change of coordinates preserves full state and moments.
T=s.diag(A,B); T[0,0]=A[0,0] # exact unitary basis change below mixes spectral blocks
T=s.kronecker_product(rot(Q(3,5),Q(4,5)),rot(Q(5,13),Q(12,13)))
rhot=clean(T*rho*T.H)
Ps=[clean(V.H*P*V) for V in roles]
for i,j in combinations(range(4),2):
    assert s.simplify(s.trace(rhot*T*Ps[i]*Ps[j]*T.H)-s.trace(rho*Ps[i]*Ps[j]))==0
assert clean(T.H*rhot*T)==rho
print('Both block overlap tables identical on 6 edges; all determinant ratios 1.')
print('All 3 anchor triangles fit; bad shared phase cycle =',s.simplify(z*z*s.conjugate(bad)))
print('Correct outer ratio =',ratio(F(w)),'; wrong outer ratio =',ratio(F(bad)))
print('6 triangle relabelings, identity, silent phases, exact density and covariance controls passed.')
