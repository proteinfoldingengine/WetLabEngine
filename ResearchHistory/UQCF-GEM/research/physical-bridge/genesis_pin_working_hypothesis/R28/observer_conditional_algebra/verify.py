import sympy as s
from itertools import permutations
I=s.eye(3); X=s.diag(1,-1,0); Y=s.Matrix([[0,1,0],[1,0,1],[0,1,0]])
e=s.Rational(1,12)
blocks=[I/3+e*X,I/3+e*Y,I/3-e*(X+Y)]
assert sum(blocks,s.zeros(3))==I
for B in blocks:
    assert B==B.H and s.trace(B)==1
    assert all(B[i,i]>sum(abs(B[i,j]) for j in range(3) if j!=i) for i in range(3))
vec=lambda M:s.Matrix(list(M))
assert s.Matrix.hstack(*map(vec,blocks)).rank()==3
rho=s.diag(*blocks)/3
assert s.trace(rho)==1
assert s.Matrix(3,3,lambda i,j:sum(rho[3*i+k,3*j+k] for k in range(3)))==I/3
assert sum([rho[3*i:3*i+3,3*i:3*i+3] for i in range(3)],s.zeros(3))==I/3
# Conditional operators generated on A by B matrix units, and vice versa.
A=[s.Matrix(3,3,lambda i,j:rho[3*i+b,3*j+a]) for a in range(3) for b in range(3)]
B=[rho[3*b:3*b+3,3*a:3*a+3] for a in range(3) for b in range(3)]
assert s.Matrix.hstack(*map(vec,A)).rank()==3
assert all(M==s.diag(*M.diagonal()) for M in A)
def alg_dim(gens):
    basis=[I]; old=0
    while len(basis)>old:
        old=len(basis)
        for M in basis[:old]:
            for G in gens:
                C=M*G
                if s.Matrix.hstack(*map(vec,basis+[C])).rank()>len(basis): basis.append(C)
    return len(basis)
assert alg_dim(A)==3 and alg_dim(B)==9
# uniform independent state and symmetric classical correlation controls
assert alg_dim([I/3])==1
assert alg_dim([s.diag(*[int(i==j) for i in range(3)]) for j in range(3)])==3
assert s.eye(9)*rho*s.eye(9)==rho
for p in permutations(range(3)):
    b=[blocks[i] for i in p]
    assert s.Matrix.hstack(*map(vec,b)).rank()==3 and alg_dim(b)==9
print('Exact rational: both marginals I/3; 3 positive blocks; conditional spans rank 3; algebra dimensions A=3, B=9; 6 label permutations; product and symmetric controls; identity verified.')
