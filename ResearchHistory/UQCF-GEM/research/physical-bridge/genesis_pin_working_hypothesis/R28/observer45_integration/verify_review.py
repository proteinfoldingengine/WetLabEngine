from sympy import Matrix, Rational as Q, I, eye, zeros
Id = eye(3)
X = Matrix([[0,3,0],[3,0,4],[0,4,0]])
L=(5*Id-X)/10; R=Id-L; P0=Id-X**2/25
assert P0**2==P0 and P0.rank()==1 and P0[0,2]==-Q(12,25)
for c in (Q(1,10),Q(1,2)):
    assert (L-c*P0).is_positive_semidefinite and (R-c*P0).is_positive_semidefinite
c=Q(51,100)
assert not (L-c*P0).is_positive_semidefinite and not (R-c*P0).is_positive_semidefinite
E=R; F=Id/4+E/2; J=3*R/4; v=Matrix([-Q(4,5),0,Q(3,5)])
assert (E*F)[0,2]==Q(3,50) and J[0,2]==0
assert ((v.T*(E*F)*v)[0],(v.T*J*v)[0])==(Q(1,4),Q(3,8))
assert (E*F)[1,1]==J[1,1]==Q(3,8)
assert (L+R)/6==Id/6
Z=Matrix([[0,1,0],[1,0,0],[0,0,0]])
assert ((Id+Z/2)*(Id+Z/3)/4).is_positive_semidefinite
D0=Matrix.diag(1,0,0); D1=Matrix.diag(0,1,0)
assert (Id-D0-(D0+D1+Z)/2).det()==-Q(1,2)
a,b=Matrix([1,0,I]),Matrix([1,0,-I])
basis=[Matrix.diag(1,0,0),Matrix.diag(0,1,0),Matrix.diag(0,0,1),Z,Matrix([[0,0,0],[0,0,1],[0,1,0]])]
assert a.conjugate().dot(b)==0 and all((a.conjugate().T*T*a)[0]==(b.conjugate().T*T*b)[0] for T in basis+[J])
assert min(Q(1,2),Q(1,2))!=Q(1,2)**2
assert Id*J*Id==J
print("PASS exact support, scalar gluing, block and incompatible cases, witness, phase blindness, threshold and identity")
