"""Batch 53. Independent formula replay, Python 3 with SymPy, assertions enabled."""
from sympy.polys.matrices import DomainMatrix
from sympy import eye, ones, zeros, Rational as Q, Matrix
from math import sin, cos, pi

pairs = 0
for L in (5,6,7,8):
    n = L*L
    I = eye(n)
    U = ones(n)/n
    P = I-U
    def shift(a,b):
        r = zeros(n)
        for i in range(n):
            r[i, ((i//L+a)%L)*L+(i+b)%L] = 1
        return r
    X,Y = shift(1,0),shift(0,1)
    A = X+X.T+Y+Y.T
    D = 4*I-A
    C = (I+X)*(I+Y)*D/8
    assert C == ((I+X)*(I-Y)*(Y-Y.T)+(I+Y)*(I-X)*(X-X.T))/8
    assert DomainMatrix.from_Matrix(C).rank() == n-(1 if L%2 else 2*L)
    G = (D+U).inv()-U
    T = G+(I+A)*P/2048
    assert C*(T-G) == (I+X)*(I+Y)*D*(I+A)/16384
    assert (C*(T-G))[0,0] == Q(1,4096)
    def W(B):
        return Matrix(n,n,lambda i,j:B[i,i]+B[j,j]-B[i,j]-B[j,i])
    assert W(T)-W(G) == (ones(n)-I-A)/1024
    assert -P*W(T)*P/2 == T
    print(L,'rank',DomainMatrix.from_Matrix(C).rank(),'face shift',(C*(T-G))[0,0])
    if L%2 == 0:
        z = Matrix([(-1)**(i//L) for i in range(n)])
        B = G+z*z.T/n
        assert C*B == C*G and W(B)!=W(G)
        continue
    vals = [abs(cos(pi*i/L)*cos(pi*j/L))*2*(sin(pi*i/L)**2+sin(pi*j/L)**2)
            for i in range(L) for j in range(L) if i+j]
    print('condition',round(max(vals)/min(vals),6))
    def balance(a,b):
        return (4*I-a-a.T-b-b.T+U).inv()-U
    for B in [P,A*P,balance(X*Y,X*Y.T),balance(X*X,Y*Y)]:
        for k in [1,Q(7,3)]:
            for M in [I,C]:
                a,b = k*M*G,k*M*B
                for j in range(n):
                    assert sum(a[:,j])==sum(b[:,j])==0
                    assert any(a[i,j]*b[j,j]!=b[i,j]*a[j,j] for i in range(n))
            pairs += n
assert pairs==592
print(pairs,'paired comparisons passed')
