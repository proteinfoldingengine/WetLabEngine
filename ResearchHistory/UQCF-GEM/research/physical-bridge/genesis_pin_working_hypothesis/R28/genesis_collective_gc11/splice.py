"""GC11 exploratory exact test. Python 3 and SymPy."""
from sympy import Matrix, eye, zeros, sqrt, ones
from itertools import combinations
# Cycle a b d c in a half-turn with four 45-degree steps.
s=sqrt(2)/2
u=Matrix([[1,0,0]])
v=Matrix([[s,s,0]])
w=Matrix([[0,1,0]])
z=Matrix([[-s,s,0]])
e=Matrix([[0,0,1]])
def side(a,b):
    # endpoint weights 1,1 and equal positive remaining weights
    return Matrix.vstack(a,b,-(a+b)/2+e,-(a+b)/2-e)
Y=side(u,v).col_join(side(w,z))
h=[sqrt(Y.row(i).dot(Y.row(i))) for i in range(8)]
H=Matrix.diag(*h)
X=H.inv()*Y
P=Matrix.diag(ones(4),ones(4))
Q=Matrix([[sqrt(2),-1,0,1],[-1,sqrt(2),-1,0],[0,-1,sqrt(2),-1],[1,0,-1,sqrt(2)]])
assert Q**2==2*sqrt(2)*Q
R=eye(8).extract([0,1,4,5],range(8))
S=H*(P+R.T*Q*R)*H
assert (S*X).applyfunc(lambda y:y.simplify())==zeros(8,3)
E=[(i,j) for i,j in combinations(range(8),2) if S[i,j]!=0]
assert len(E)==12 and (0,1) not in E and (4,5) not in E
assert all(abs(X.row(i).dot(X.row(j)))<1 for i,j in combinations(range(8),2))
for i in range(8):
    N=[j for j in range(8) if S[i,j]!=0]
    assert len(N)==4 and Y.extract(N,range(3)).rank()==3
# unnormalized Jacobian has the same rank by invertible scalings
def row(i,j):
    M=zeros(8,3)
    M[i,:]=Y[j,:]
    M[j,:]=Y[i,:]
    return M.reshape(1,24)
J=Matrix.vstack(*(row(i,i) for i in range(8)),*(row(*e) for e in E))
assert J.rank()==19
assert all(J.extract([j for j in range(20) if j!=i],range(24)).rank()==19 for i in range(8,20))
print(E)
print("edge rank 11, all 12 deletions regular")
