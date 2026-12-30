"""Exact author controls: Python 3, SymPy 1.14.0, assertions enabled. No search/seed."""
import sympy as S
from itertools import combinations
R=S.Rational
I=S.I
rt=S.sqrt
e=S.ones(4,1)
H=S.eye(4)-e*e.T/4
r=[S.Matrix([0,0,1]),S.Matrix([2*rt(2)/3,0,-R(1,3)]),
   S.Matrix([-rt(2)/3,rt(6)/3,-R(1,3)]),
   S.Matrix([-rt(2)/3,-rt(6)/3,-R(1,3)])]
zero=S.zeros(3,1)
def simp(a): return a.applyfunc(S.simplify) if isinstance(a,S.MatrixBase) else S.simplify(a)
def sq(a): return simp((a.T*a)[0])
def gram(xs): return simp(S.Matrix.hstack(*xs).T*S.Matrix.hstack(*xs))
def purity(x): return (1+sq(x))/2
def scalar_data(xs):
    ell=S.Matrix(4,4,lambda i,j:sq(xs[i]-xs[j]))
    p=S.Matrix([purity(x) for x in xs])
    G=simp(-H*ell*H/2)
    q=simp(H*p-H*S.Matrix([G[i,i] for i in range(4)])/2)
    return ell,p,G,q
def check(xs):
    assert all(sq(x)<=1 for x in xs)
    ell,p,G,q=scalar_data(xs)
    assert G.rank()==3
    v=simp((G+e*e.T/4).inv()*q)
    lam=simp(e/4-v)
    # Independent direct coordinate solution (not based on purity or distance).
    M=S.Matrix.vstack(S.Matrix.hstack(*xs),e.T)
    direct=simp(M.inv()*S.Matrix([0,0,0,1]))
    assert lam==direct and simp(G*v-q)==S.zeros(4,1)
    assert simp(M*lam)==S.Matrix([0,0,0,1])
    return lam,p,G,ell
assert sum(r,zero)==zero
assert gram(r)==S.Matrix(4,4,lambda i,j:1 if i==j else -R(1,3))
def family(s,t): return [simp(s*x+t) for x in r]
def verify_tet(s,t):
    lam,p,G,ell=check(family(s,t))
    assert G==4*s*s*H/3
    assert ell==s*s*scalar_data(r)[0]
    assert lam==simp(e/4-3*H*p/(4*s*s))
    assert (min(lam)<0)==(max(H*p)>s*s/3)
    return lam,p
for s,t,expected in [
    (R(1,2),zero,S.ones(4,1)/4),
    (R(1,2),r[0]/2,S.Matrix([-R(1,2),R(1,2),R(1,2),R(1,2)])),
    (R(3,4),r[0]/4,S.Matrix([0,R(1,3),R(1,3),R(1,3)])),
    (R(2,3),r[0]*R(1,3),S.Matrix([-R(1,8),R(3,8),R(3,8),R(3,8)])),
    (S.Integer(1),zero,S.ones(4,1)/4)]:
    lam,p=verify_tet(s,t)
    assert lam==expected
    delta=max(S.Integer(0),simp(rt(sq(t))-s/3))
    print('s=',s,'|t|=',rt(sq(t)),'lambda=',list(lam),'purities=',list(p),
          'delta=',delta,'b=',(1-delta)/2)
# Sharp purity-spread approach for a named exact interior epsilon.
s=R(1,2); eps=R(1,60); t=(s/3+eps)*r[0]
lam,p=verify_tet(s,t)
assert min(lam)<0
assert max(p)-min(p)==4*s*s/9+4*s*eps/3
print('purity spread near face:',max(p)-min(p),'strict infimum',4*s*s/9)
# Nonregular case: three-dimensional skew geometry; direct check.
T=S.diag(R(1,4),R(1,3),R(1,5))
xs=[T*x+r[0]*R(1,4) for x in r]
lam,p,_,_=check(xs)
assert min(lam)<0
# simultaneous record relabeling and common z-rotation
perm=[3,1,0,2]; O=S.Matrix([[0,-1,0],[1,0,0],[0,0,1]])
rot=[O*xs[j] for j in perm]
lp,pp,_,_=check(rot)
assert lp==S.Matrix([lam[j] for j in perm]) and pp==S.Matrix([p[j] for j in perm])
print('nonregular lambda:',list(lam),'permutation/rotation PASS')
# Lower-rank same differences, same relative purities but one translated hull.
plane=[S.Matrix([R(1,2),0,0]),S.Matrix([-R(1,2),0,0]),
       S.Matrix([0,R(1,2),0]),S.Matrix([0,-R(1,2),0])]
shift=[x+r[0]/2 for x in plane]
ell0,p0,G0,q0=scalar_data(plane); ell1,p1,G1,q1=scalar_data(shift)
assert ell0==ell1 and H*p0==H*p1 and G0==G1 and G0.rank()==2
assert sum(plane,zero)==zero and all(x[2]==R(1,2) for x in shift)
assert all(sq(x)<=1 for x in shift)
# s=0: identity of relative purities despite collapsed noncentered family.
assert H*scalar_data([zero]*4)[1]==H*scalar_data([r[0]/2]*4)[1]==S.zeros(4,1)
print('rank-2 and rank-0 counterexamples PASS')
# Check the complete physical channels by Kraus operators and their joint isometries.
pauli=[S.Matrix([[0,1],[1,0]]),S.Matrix([[0,-I],[I,0]]),S.diag(1,-1)]
def rho(x): return simp((S.eye(2)+sum((x[j]*pauli[j] for j in range(3)),S.zeros(2)))/2)
def kraus(s,tz):
    if s==1:return [S.eye(2)]
    w=[(1+tz/(1-s))/2,(1-tz/(1-s))/2]
    K=[rt(s)*S.eye(2)]
    for i in range(2):
        for j in range(2):
            E=S.zeros(2); E[i,j]=rt((1-s)*w[i])
            K.append(E)
    return K
def channel(s,tz):
    K=kraus(s,tz)
    assert simp(sum((k.H*k for k in K),S.zeros(2)))==S.eye(2)
    V=S.Matrix.vstack(*K)
    assert simp(V.H*V)==S.eye(2)
    env=[]
    for x in r:
        z=rho(x)
        assert simp(sum((k*z*k.H for k in K),S.zeros(2)))==rho(s*x+tz*r[0])
        env.append(simp(S.Matrix(len(K),len(K),lambda a,b:S.trace(K[a]*z*K[b].H))))
    # Check global trace-distance preservation via the exact isometry identity;
    # B distinction from its squared HS norm; not a trace-distance sharpness claim.
    diffs=[simp(S.trace((env[i]-env[j])**2)) for i,j in combinations(range(4),2)]
    assert all(d>=0 for d in diffs)
    return diffs
a=channel(R(1,2),0); b=channel(R(1,2),R(1,2)); idle=channel(S.Integer(1),0)
assert all(d>0 for d in b) and all(d==0 for d in idle)
print('matched isometric channels: complementary HS squared',a,b,'identity',idle)
# Exact symbolic threshold and sharpness algebra for positive epsilon.
s=S.symbols('s', positive=True)
assert S.simplify(1-s-s/3-(1-4*s/3))==0
assert S.solve(1-4*s/3,s)==[R(3,4)]
assert S.solve(1-4*s/3-R(1,3),s)==[R(1,2)]
print('thresholds 3/4 strict exclusion; 1/2 at ceiling 1/3; all exact checks PASS')
