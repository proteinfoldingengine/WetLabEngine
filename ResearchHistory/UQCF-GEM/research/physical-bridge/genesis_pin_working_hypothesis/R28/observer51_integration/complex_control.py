from sympy import I, Matrix, Rational, eye, kronecker_product as tensor, sqrt, trace
from itertools import permutations

Y=Matrix([[0,-I],[I,0]])
W=tensor(Y,Y)
basis=[Matrix(v)/sqrt(2) for v in [[1,0,0,1],[1,0,0,-1],[0,1,1,0],[0,1,-1,0]]]
unitary=tensor(Matrix.diag(1,I),eye(2))
for weights in permutations([6,3,2,1]):
    rho=sum((Rational(w,12)*v*v.H for w,v in zip(weights,basis)), Matrix.zeros(4))
    if trace(rho*W)==-Rational(1,6):
        new=unitary*rho*unitary.H
        assert new!=new.conjugate() and trace(new*W)==0
        assert new.charpoly().as_expr()==rho.charpoly().as_expr()
        for i in range(2):
            for j in range(2):
                assert sum(new[2*i+k,2*j+k] for k in range(2))==eye(2)[i,j]/2
                assert sum(new[2*k+i,2*k+j] for k in range(2))==eye(2)[i,j]/2
        print("PASS complex identification produces zero outside the exact real parity set")
        break
else:
    raise AssertionError("missing generic negative parity example")
