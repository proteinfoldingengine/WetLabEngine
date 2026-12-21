from sympy import Matrix,eye,sqrt,I,zeros,simplify,Rational,kronecker_product as kron
# Exploratory regression. A first helper fixed five blocks even on six-block input.
# The dimension check failed. Infer the actual block count on both axes.
# Explicit output columns from separately expanded branch amplitudes
W=Matrix([[1,0,0],[0,0,0],[0,0,0],[0,3,0],[0,3,0],[0,0,0],[0,0,2],[0,0,2],[0,0,2],[0,-3,-2],[0,0,0],[0,0,0],[0,3,-2],[0,0,4]])
# insert remaining zero row of leg 3
W=W.row_insert(11,zeros(1,3))
W[:,0]=6*W[:,0]
W=W/6
assert W.H*W==eye(3)
A,B,C=[zeros(15,1) for _ in range(3)]
A[3:6,0]=Matrix([2,-2,-1])/3
B[6:9,0]=Matrix([1,0,-1])/sqrt(2)
C[12]=1
def reverse(R):
    return Matrix.vstack(*(Matrix.hstack(*(R[3*i:3*i+3,3*j:3*j+3].T for j in range(R.rows//3))) for i in range(R.rows//3)))
def pull(v):
    return (W.H*reverse(v*v.H)*W/2).applyfunc(simplify)
assert pull(A+C)==-eye(3)[:,1]*eye(3)[1,:]/6
assert pull(B+C)==-sqrt(2)*eye(3)[:,2]*eye(3)[2,:]/9
# mixed, imaginary phase, larger record
E=Matrix.vstack(eye(5),zeros(1,5))
E[0,0]=3*I/5
E[5,0]=4*I/5
E[1,1]=I
L=kron(E,eye(3))
assert L.H*L==eye(15)
v=Matrix([1,I,1+I])
Y=W*(v*v.H+eye(3))*W.H/7
assert (reverse(L*Y*L.H)-L*reverse(Y)*L.H).applyfunc(simplify)==zeros(18)
print('Two carrier-transposed witness pullbacks and nonminimal complex embedding passed')