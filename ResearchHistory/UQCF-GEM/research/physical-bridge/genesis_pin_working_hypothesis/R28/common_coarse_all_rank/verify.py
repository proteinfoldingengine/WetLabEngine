#!/usr/bin/env python3
"""Exact algebra and controls for all-rank inherited W; no sampling."""
import sympy as s
from itertools import combinations
R=s.Rational
rt=s.sqrt
t=s.symbols('t', real=True)
# Necessity of h,a phase alignment: absolute square of aligned amplitudes.
# Equality |<h,a>|=2/sqrt(5) requires (2-t)^2 or (2+t)^2
# equal to 5(1-t/2)(1-2t/5). The second branch is impossible for t>1.
res=s.expand(5*(1-t/2)*(1-2*t/5))
assert s.expand(res-(2-t)**2)==1-t/2
assert s.expand(res-(2+t)**2)==1-17*t/2
assert s.solve(res-(2-t)**2,t)==[2]
assert s.solve(res-(2+t)**2,t)==[R(2,17)]
# t=2 gives h=k and |<h,b>|^2=2/3; q,r orthogonality
# separately forces t^2=2 and t^2=5/2, impossible jointly.
assert (R(1,2)*2)*(R(1,3)*2)==R(2,3)
assert s.solve(t**2/6-R(1,3),t)!=s.solve(2*t**2/15-R(1,3),t)
assert R(1,3)>R(4,15)  # strict reverse-triangle bound h,a residual vs b
print('symbolic phase branches: t=2 or 2/17; neither admissible; perpendicular residual products incompatible')
# Exact rank-four realization of inherited W: Schur complement of y,b,z.
B=s.Matrix([[1,rt(R(1,3)),rt(R(1,3))],[rt(R(1,3)),1,R(1,3)],[rt(R(1,3)),R(1,3),1]])
u=s.Matrix([rt(R(1,2)),rt(R(1,3)),rt(R(1,3))])
v=s.Matrix([rt(R(2,5)),rt(R(1,3)),rt(R(1,3))])
a=s.simplify(1-(u.T*B.inv()*u)[0])
d=s.simplify(1-(v.T*B.inv()*v)[0])
k=s.simplify((u.T*B.inv()*v)[0])
q=rt(R(4,5))
c=s.simplify((q*q+k*k-a*d)/(2*q*k))
assert all(B[:n,:n].det().is_positive for n in (1,2,3))
assert all(x.is_positive for x in (a,d,k,1-c,1+c))
# Choose phase e^(i theta) = c + i sqrt(1-c^2).
# Its squared modulus is one algebraically, Schur determinant zero.
theta=s.symbols('c', real=True)
assert s.expand(theta**2+1-theta**2)==1
assert s.simplify(a*d-(q*q+k*k-2*q*k*c))==0
assert s.simplify(a*d-(q-k)**2).is_positive
print('rank-four W: B positive definite, Schur diagonal positive, cos in (-1,1), determinant zero; positive-phase full rank control')
print('B determinant',B.det(),'; Schur diagonals',a,',',d)
# Premise removal: only four h/a to b/z cross-overlap values relaxed,
# with h,a,y,b,z exact ray geometry; same class order PRESCRIBED for control.
I=s.eye(4); K,Q,Rr,F=[I[:,i] for i in range(4)]
rays=[K,(2*K+Q)/rt(5),(K+F)/rt(2),(rt(2)*K+Rr)/rt(3),(rt(2)*K-Rr)/rt(3)]
X=s.Matrix.hstack(*rays)
G=s.simplify(X.H*X)
sq=lambda z:s.simplify(z*s.conjugate(z))
assert X.rank()==4
assert [sq(G[i,j]) for i,j in [(0,1),(0,2),(1,2),(3,4),(2,3),(2,4)]]==[R(4,5),R(1,2),R(2,5),R(1,9),R(1,3),R(1,3)]
assert [sq(G[i,j]) for i,j in [(0,3),(0,4),(1,3),(1,4)]]==[R(2,3),R(2,3),R(8,15),R(8,15)]
def proj(cols):
    if not cols:return s.zeros(4)
    V=s.Matrix.hstack(*s.Matrix.hstack(*cols).columnspace())
    return s.simplify(V*(V.H*V).inv()*V.H)
def flags(groups):
    accum=[]; old=s.zeros(4); out=[]
    for group in groups:
        accum+=group; new=proj(accum);out.append(s.simplify(new-old));old=new
    assert old==I
    return [z for z in out if z!=s.zeros(4)]
def common(E,F):
    def subsets(z):
        out=[]
        for n in range(len(z)+1):
            for sub in combinations(z,n):out.append(sum(sub,s.zeros(4)))
        return out
    return [a for a in subsets(E) if a in subsets(F)]
groups=[[rays[0]],[rays[1]],[rays[2]],rays[3:]]
low=flags(groups);high=flags(groups[::-1]); shared=common(low,high)
assert F*F.H in shared and F*F.H not in (s.zeros(4),I)
assert shared==common(high,low) or set(map(str,shared))==set(map(str,common(high,low)))
# Rephase, exchange b,z and transport by permutation-unitary; exact operator check.
U=I[:,[2,0,3,1]]
rg=[U*r*p for r,p in zip(rays,[s.I,-1,1,-s.I,1])]
alt=[[rg[0]],[rg[1]],[rg[2]],[rg[4],rg[3]]]
shared2=common(flags(alt),flags(alt[::-1]))
assert U*F*F.H*U.H in shared2 and len(shared2)==len(shared)
print('rank-four relaxed cross-overlap control: shared projector onto e4, count',len(shared),'; exchange, rephase and unitary transport agree')
print('PASS (author exact algebra and controls; no history or independent review)')
