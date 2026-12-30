"""Corroboration of Grok's §4.38 graph and singular-control observations.
Independent of author verifier imports. Exact algebra on the pinned R27 rays."""
from itertools import combinations
from sympy import Matrix, I, Rational as R, diag, eye, zeros, re, im, sqrt, simplify
p=list(combinations(range(4),2))
X=[Matrix([sqrt(R(8,9)), a*sqrt(R(1,24)), b*sqrt(R(5,72))]) for a,b in ((1,I),(1,-I),(I,I),(I,-I))]
D={ij:X[ij[0]]*X[ij[0]].H-X[ij[1]]*X[ij[1]].H for ij in p}
B=[diag(1,0,0), diag(0,1,0),diag(0,0,1)]
for i,j in combinations(range(3),2):
 a=zeros(3);a[i,j]=a[j,i]=1;B.append(a)
 a=zeros(3);a[i,j]=I;a[j,i]=-I;B.append(a)
C={}; O={}
for k,d in D.items():
 s=simplify(d*d)
 mats=[simplify(s*(b*d-d*b)*s) for b in B]
 C[k]=Matrix([[simplify(f(m[i,j])) for m in mats] for i in range(3) for j in range(3) for f in (re,im)])
 O[k]=Matrix([[simplify((b*d).trace()) for b in B]])
targets={
 ((0,1),(0,2),(1,3),(2,3)):Matrix([-sqrt(15)/144,-sqrt(15)/144,0,0,sqrt(15)/144,sqrt(15)/144]),
 ((0,1),(0,3),(1,2),(2,3)):Matrix([-2*sqrt(5)/27,0,-2*sqrt(5)/27,2*sqrt(5)/27,0,-2*sqrt(5)/27]),
 ((0,2),(0,3),(1,2),(1,3)):Matrix([0,2*sqrt(3)/27,2*sqrt(3)/27,2*sqrt(3)/27,2*sqrt(3)/27,0])}
assert len(targets)==3
allO=Matrix.vstack(*[O[k] for k in p]);n=0
for ks in combinations(p,4):
 c=Matrix.vstack(*[C[k] for k in ks])
 cyc=all(sum(i in k for k in ks)==2 for i in range(4))
 assert c.rank()==(7 if cyc else 8)
 if not cyc: continue
 n+=1
 # Solve for an effect reproducing each reported gap vector, imposing Tr(E)=3/2.
 eq=Matrix.vstack(c,allO,Matrix([[1,1,1,0,0,0,0,0,0]]))
 rhs=Matrix.vstack(zeros(c.rows,1),targets[ks],Matrix([R(3,2)]))
 z=eq.gauss_jordan_solve(rhs)[0]
 E=simplify(sum((zi*bi for zi,bi in zip(z,B)),zeros(3)))
 assert simplify(allO*z-targets[ks])==zeros(6,1)
 assert simplify(c*z)==zeros(c.rows,1)
 for M in (E,eye(3)-E):
  for q in range(1,4): assert simplify(M[:q,:q].det()).is_positive
 assert any(targets[ks][p.index(k)]!=0 for k in ks)
 print('4-cycle:',ks,'rank',c.rank(),'reported gap vector reproduced; both effects strictly positive')
assert n==3
D0=diag(1,-1,0);E0=eye(3)/2;E0[0,2]=E0[2,0]=R(1,4)
assert E0[0,1]==0 and E0*D0-D0*E0!=zeros(3)
T=zeros(3);T[0,2]=T[2,0]=1
assert (E0*T).trace()==R(1,2)
for M in (E0,eye(3)-E0):
 assert all(M[:q,:q].det()>0 for q in range(1,4))
print('Singular effect: sign cross zero, commutator nonzero, target gap 1/2; positivity certified')
print('PASS: 12 triangle-pendant ranks, 3 four-cycle ranks, all three review gap vectors and singular example')
