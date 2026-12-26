from sympy import Matrix, Rational as R, I, eye, zeros
M=Matrix([[1,R(3,5),0],[R(3,5),1,R(4,5)],[0,R(4,5),1]])
V=Matrix([[1,0],[R(3,5),R(4,5)],[0,1]])
assert V*V.T==M and M.is_positive_semidefinite
assert Matrix([[1,1,0],[1,1,1],[0,1,1]]).det()==-1
assert Matrix([[1,R(4,5),0],[R(4,5),1,R(4,5)],[0,R(4,5),1]]).det()==-R(7,25)
# Complex-output Schur map with exactly the same real-edge factors is CP.
Ks=[Matrix.diag(*V[:,i]) for i in range(2)]
assert sum((K.H*K for K in Ks),zeros(3))==eye(3)
H=Matrix([[0,I,0],[-I,0,0],[0,0,0]])
assert sum((K*H*K.H for K in Ks),zeros(3))==R(3,5)*H
# Re(A) on this block makes the real-output extension fail CP if it retains that edge.
C=Matrix([[0,R(3,10)],[R(3,10),0]])
assert C.det()==-R(9,100)
print("PASS rejecting all-ones/principal minor controls, and real-versus-complex CP distinction")
