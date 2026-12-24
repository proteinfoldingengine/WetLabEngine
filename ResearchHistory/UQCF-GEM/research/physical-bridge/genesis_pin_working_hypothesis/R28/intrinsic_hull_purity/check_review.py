"""Coordinator exact named controls, post-review; no search or seed.
Checks a reviewer-only distance formula and CPTP status of the extra rejecting control.
Python 3 + SymPy, assertions enabled.
"""
import sympy as S
R=S.Rational
rt=S.sqrt
I=S.I
def simp(x): return x.applyfunc(S.simplify) if isinstance(x,S.MatrixBase) else S.simplify(x)
def norm2(x): return simp(x.dot(x))
# Tetrahedron with two vertices at each x-coordinate.
vs=[S.Matrix(v)/rt(3) for v in [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]]
assert all(v.dot(v)==1 for v in vs)
assert all(vs[i].dot(vs[j])==-R(1,3) for i in range(4) for j in range(i))
s=R(1,2); t=S.Matrix([R(1,2),0,0])
xs=[s*v+t for v in vs]
z=simp((xs[2]+xs[3])/2)
# All x components are at least z_x; z has zero other components.
# This support-plane bound and attainable midpoint certify the exact closest point.
assert all(S.simplify(x[0]-z[0])>=0 for x in xs)
assert z[1]==0 and z[2]==0 and z[0]>0
delta=z[0]
violation=max(simp(v.dot(t)-s/3) for v in vs)
assert simp(delta-(3-rt(3))/6)==0
assert simp(violation-(rt(3)-1)/6)==0
assert delta>violation and delta<1-s-s/3
# In the vertex direction the maximum bound remains sharp.
tv=(1-s)*vs[0]
face=simp(sum((s*v+tv for v in vs[1:]),S.zeros(3,1))/3)
assert simp(norm2(face)-(1-4*s/3)**2)==0
assert all(simp(vs[0].dot(s*v+tv)-vs[0].dot(face))>=0 for v in vs)
print('edge shift: exact hull distance',delta,'max facet violation',violation,'b',simp((1-delta)/2))
print('vertex shift: sharp maximal distance',simp(rt(norm2(face))))
# Choi control for Bloch diagonal T and z-translation. Unnormalized Choi.
def choi(a,b,c,t):
    return S.Matrix([[1+t+c,0,0,a+b],[0,1-t-c,a-b,0],
                     [0,a-b,1+t-c,0],[a+b,0,0,1-t+c]])/2
C=choi(R(1,2),R(1,2),R(1,4),R(1,4))
assert S.trace(C)==2 and C.is_positive_semidefinite
# Use tetrahedron aligned with z, without reusing the author barycentric formula.
r=[S.Matrix([0,0,1]),S.Matrix([2*rt(2)/3,0,-R(1,3)]),
   S.Matrix([-rt(2)/3,rt(6)/3,-R(1,3)]),
   S.Matrix([-rt(2)/3,-rt(6)/3,-R(1,3)])]
T=S.diag(R(1,2),R(1,2),R(1,4)); t=S.Matrix([0,0,R(1,4)])
out=[simp(T*v+t) for v in r]
assert all(norm2(x)==R(1,4) for x in out)
M=S.Matrix.vstack(S.Matrix.hstack(*out),S.ones(1,4))
lam=simp(M.inv()*S.Matrix([0,0,0,1]))
assert lam==S.Matrix([-R(1,2),R(1,2),R(1,2),R(1,2)])
assert C.is_positive_semidefinite
print('nonuniform equal-purity control: Choi eigenvalues',sorted(C.eigenvals().keys(),key=float),'lambda',list(lam))
# A reflection may be CPTP at smaller contraction; reviewer tested s=1/2.
Csmall=choi(R(1,4),R(1,4),-R(1,4),0)
Clarge=choi(R(1,2),R(1,2),-R(1,2),0)
assert Csmall.is_positive_semidefinite and not Clarge.is_positive_semidefinite
print('reflection: min Choi eigenvalue s=1/4',min(Csmall.eigenvals()),'s=1/2',min(Clarge.eigenvals()))
print('No change to author theorem, sharp maximum, or conditional classification.')
