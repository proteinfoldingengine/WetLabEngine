"""Run python3 verify.py without -O. Requires SymPy."""
from itertools import combinations
from sympy import Matrix, eye, ones, diag, Rational as Q, symbols, factor

for a,b,c in [(Q(1,3),)*3,(Q(1,2),)*3,(Q(1,5),Q(1,3),Q(2,5)),
              (Q(1,2),Q(3,5),Q(7,10)),(Q(9,10),Q(4,5),Q(1,10))]:
    m=1-a*a-b*b-c*c
    w=2*a*b*c
    print(a,b,c,m-w,m+w,'impossible' if m+w<0 else 2 if m-w<=0 else 3)

I=eye(3)
A=(3*I+4*ones(3))/7
d=Q(9,7)
O=(2*ones(3)/3-I)*diag(-1,1,1)
t=symbols('t')
pairs=list(combinations(range(6),2))
for name,B,C in [('prism',A,d*I),('K33',I,O)]:
    # Schur complement zero. Kernel [I; -C^-1 B].
    S=B.row_join(C).col_join(C.T.row_join(C.T*B.inv()*C))
    X=I.col_join(-C.inv()*B)
    D=X*X.T
    assert B.is_positive_definite and S.rank()==3 and S*X==Matrix.zeros(6,3)
    assert D.diagonal()==ones(1,6) and all(abs(D[i,j])<1 for i,j in pairs)
    E=[(i,j) for i,j in pairs if S[i,j]]
    assert E==[(i,j) for i,j in pairs if
               ((i//3==j//3 or j==i+3) if name=='prism' else i<3<=j)]
    def row(i,j):
        R=Matrix.zeros(6,3)
        R[i,:]=X[j,:]
        R[j,:]=X[i,:]
        return R.reshape(1,18)
    # six normal constraints plus edge differentials
    J=Matrix.vstack(*(row(i,i) for i in range(6)),*(row(*e) for e in E))
    assert J.rank()==14
    for k in range(9):
        assert J.extract([r for r in range(15) if r!=k+6],range(18)).rank()==14
    L=D.copy()
    for j in range(1,6):
        L[0,j]=L[j,0]=D[0,j]-t*(1+D[0,j])
    cost=factor((S*L).trace())
    assert cost==(-Q(20,7) if name=='prism' else -Q(4,3))*t
    weights=2*sum(abs(S[i,j]) for i,j in E)
    print(name,'edge rank',J.rank()-6,'deletions 9/9','cost',cost,
          'dot radius',factor(-cost/weights))
    if name=='K33':
        # Without sign choice row sum off diagonal is 1
        assert (2*ones(3)/3-I)*ones(3,1)==ones(3,1)
print('PASS')

