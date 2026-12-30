from sympy import Matrix, Rational as F, eye, zeros, sqrt
I=eye(3)
D0=Matrix.diag(1,0,0); D1=Matrix.diag(0,1,0)
X=Matrix([[0,3,0],[3,0,4],[0,4,0]])
S=Matrix([[0,1,0],[1,0,0],[0,0,0]])
P=(D0+D1+S)/2
assert P**2==P and (I-D0-P)[:2,:2].det()==-F(1,2)
assert (D0*P-P*D0)[0,1]==F(1,2)
L=(5*I-X)/10;R=I-L
E=F(4,5)*L+F(1,5)*R;F1=F(1,3)*L+F(2,3)*R
J=F(4,15)*L+F(2,15)*R
atoms=[J,E-J,F1-J,I-E-F1+J]
assert all(a.is_positive_semidefinite and a[0,2]==0 for a in atoms)
assert sum(atoms,zeros(3))==I
assert (R*(I/4+R/2))[0,2]==F(3,50)
assert (I-X**2/25)[0,2]==-F(12,25)
a=Matrix([F(4,5),0]);b=Matrix([0,F(4,5)])
assert (a+b).dot(a+b)==(a-b).dot(a-b)==F(32,25)
assert 8*sqrt(2)/5 > 2
atoms=[(I+(a*S+b*(D0-D1))/2)/4 for a in (-1,1) for b in (-1,1)]
assert all(j.is_positive_semidefinite and j[0,2]==0 for j in atoms)
assert sum(atoms,zeros(3))==I and atoms[2]+atoms[3]==(I+S/2)/2 and atoms[1]+atoms[3]==(I+(D0-D1)/2)/2
assert (I-3*I/2)[0,0]==-F(1,2)
assert I*X*I==X
print("PASS Observer44 exact reviewer controls: decreasing pair, missing projector, sharp obstruction, unsharp reject and refinement, contraction bound and stasis")
