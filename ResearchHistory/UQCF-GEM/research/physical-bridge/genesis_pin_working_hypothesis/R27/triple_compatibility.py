"""Exact pairwise versus triple checks. Python, SymPy, assertions enabled."""
import contextlib
import io
from itertools import combinations
import sympy as s
if not __debug__:
    raise RuntimeError("Enable assertions")
with contextlib.redirect_stdout(io.StringIO()):
    from intersection_branches import V,B,I,proj,zero
Id=s.eye(3)
roots=[s.Integer(1),(-1+I*s.sqrt(3))/2,(-1-I*s.sqrt(3))/2]
def frame(z):
    T=s.diag(1,1,z)
    return [proj(T*V.row_join(B)[:,i]) for i in range(7)]
frames=[frame(z) for z in roots]
def op(i,j):
    return Id[:,i]*Id[:,j].H
def pair(i,j,z):
    return z*op(i,j)+s.conjugate(z)*op(j,i)
def score(A,rho):
    return tuple(s.simplify((p*rho).trace()) for p in A)
def distinct(v):
    return [(i,j) for i,j in combinations(range(7),2) if s.simplify(v[i]-v[j])==0]
def check(X):
    assert zero(X.H-X) and X.trace()==0 and s.simplify((X*X).trace())<100
    return Id/3+X/32
D=frames[0][0]-frames[0][2]
assert zero(D-s.sqrt(46)/24*pair(0,1,1))
for (j,A),(k,C) in combinations(enumerate(frames),2):
    assert [(a,b) for a,p in enumerate(A) for b,q in enumerate(C) if zero(p-q)]==[(0,0),(2,2),(5,5)]
for z,A in zip(roots,frames):
    assert zero(A[1]-A[3]-s.Rational(59,69)*D-s.sqrt(46)/24*16*s.sqrt(5)/69*pair(0,2,z.conjugate()))
assert zero(sum((A[1]-A[3] for A in frames),s.zeros(3))-s.Rational(59,23)*D)
print('Three common projectors per pair. Exact shared/private identity PASS')
X0=s.diag(1,0,-1)+pair(0,1,1)
base=check(X0)
for A in frames:
    assert distinct(score(A,base))==[]
    assert s.simplify(((A[1]-A[3]-s.Rational(59,69)*D)*base).trace())==0
print('All-distinct control and sharp lower bound PASS')
tables=[]
for k,z in enumerate(roots):
    i,j=[a for a in range(3) if a!=k]
    rho=check(X0+pair(0,2,s.Rational(59,8)/s.sqrt(5)*z.conjugate()))
    for h in (i,j):
        v=score(frames[h],rho)
        assert distinct(v)==[(1,3)],distinct(v)
        assert s.simplify(v[0]-v[2]-s.sqrt(46)/384)==0
    print('Qualitative pair',i,j,'sole tie 1=3, endpoint gap sqrt(46)/384 PASS')
    sigma=check(X0+pair(1,2,-2*z.conjugate()))
    for h in (i,j):
        v=score(frames[h],sigma)
        assert not distinct(v)
        tables.append(s.Matrix(v))
    assert not zero(s.Matrix(score(frames[k],sigma))-tables[0])
assert all(zero(w-tables[0]) for w in tables)
print('Identical seven-score table across all pair tests', [round(float(v),9) for v in tables[0]])
def row(P):
    return [P[0,0]-P[2,2],P[1,1]-P[2,2]]+[v for i,j in [(0,1),(0,2),(1,2)] for v in (2*s.re(P[i,j]),2*s.im(P[i,j]))]
L=[s.Matrix([row(p) for p in A]) for A in frames]
assert all(A.rank()==6 for A in L)
for a,b in combinations(L,2):
    assert a.col_join(b).rank()==8
W=L[0].col_join(L[1]).col_join(L[2])
target=tables[0]-s.ones(7,1)/3
assert W.rank()==8 and W.row_join(s.Matrix.vstack(target,target,target)).rank()==9
print('Local, pair, triple, augmented ranks 6 8 8 9 PASS')
# Residual operator Gram test: no prescribed endpoint order required.
def realrank(ops):
    return s.Matrix.hstack(*(A.reshape(A.rows**2,1) for A in ops)).rank()
def residuals(lists):
    return [A[1]-A[3]-s.Rational(59,69)*(A[0]-A[2]) for A in lists]
res=residuals(frames)
assert realrank(res)==2 and realrank([A[1]-A[3] for A in frames])==3
for i,j in combinations(range(3),2):
    assert realrank([frames[h][1]-frames[h][3] for h in (i,j)]+[D])==3
# Same shared plane, three independent external directions: all three ties possible.
J=s.eye(5)
copies=[]
for k in range(2,5):
    L=J[:,[0,1,k]]
    copies.append([L*p*L.H for p in frames[0]])
assert realrank(residuals(copies))==3
M=J[:,0]*(J[:,1]-59/(16*s.sqrt(5))*sum((J[:,k] for k in range(2,5)),s.zeros(5,1))).H
X=M+M.H
assert (X*X).trace()<25
rho=J/5+X/32
for A in copies:
    v=score(A,rho)
    assert v[1]==v[3] and v[0]!=v[2]
print('Independent residual control admits all three private ties and a shared distinction PASS')
# The m unit normals of a centered regular simplex have this Gram matrix.
# Deleting ANY vertex gives a common-state perturbation for all remaining ties.
for m in range(3,13):
    G=(m*s.eye(m)-s.ones(m))/(m-1)
    assert G.rank()==m-1 and G*s.ones(m,1)==s.zeros(m,1)
    for k in range(m):
        assert G.minor_submatrix(k,k).det()>0
        gaps=s.ones(m,1)+(m-1)*G[:,k]
        assert gaps==m*s.eye(m)[:,k]
print("Simplex controls m=3 through 12, all one-deletion witnesses PASS")
print("PASS")
