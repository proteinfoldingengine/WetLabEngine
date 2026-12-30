"""Fixed oriented boundaries. Python 3 + SymPy. No archived imports."""
from sympy import zeros, eye, ones, Matrix
for L in range(5,9):
    n = L*L
    def shift(a,b):
        M = zeros(n)
        for i in range(n):
            M[((i//L+a)%L)*L+(i+b)%L,i] = 1
        return M
    I = eye(n)
    X,Y = shift(1,0),shift(0,1)
    B = (I-Y).col_join(X-I) # horizontal, vertical
    assert B.rank()==n-1 and B*ones(n,1)==zeros(2*n,1)
    for name,gens,q in [('all',[X,Y],1), ('rows',[Y],L),
                        ('point',[],n), ('two-step',[X*X,Y],1+int(L%2==0))]:
        M = zeros(0,n)
        for T in gens:
            M = M.col_join(B*(T-I))
        fixed = B*Matrix.hstack(*M.nullspace())
        assert fixed.rank()==q-1
        print(L,name,q,fixed.rank())
    # A nonzero invariant horizontal circulation outside im B.
    h = ones(n,1).col_join(zeros(n,1))
    assert B.T*h==zeros(n,1)
    if L%2==0:
        z=Matrix([(-1)**(i//L) for i in range(n)])
        assert B*z!=zeros(2*n,1) and X*z==-z and Y*z==z
        assert (I+X)*(I+Y)*(4*I-X-X.T-Y-Y.T)*z==zeros(n,1)
        assert B*(X*z)==-B*z
print('All dimensions and rejecting controls passed')
