import sympy as s
from itertools import combinations
rt=s.sqrt
Y=s.Matrix([[135,0,-6*rt(10),-12*rt(5)],[0,0,0,0],[-6*rt(10),0,10,10*rt(2)],[-12*rt(5),0,10*rt(2),20]])
I=s.eye(2);X=s.Matrix([[0,1],[1,0]]);Z=s.diag(1,-1)
k=s.kronecker_product
L=[k(X,I),k(Z,I),k(I,X),k(I,Z)]
def read(T):return s.Matrix([s.trace(a*T) for a in L]).applyfunc(s.simplify)
def c(A,B):return (A*B-B*A).applyfunc(s.simplify)
E=s.eye(4)
basis=[E[:,i]*E[:,j].T-E[:,j]*E[:,i].T for i,j in combinations(range(4),2)]
def build(v):return sum((a*b for a,b in zip(v,basis)),s.zeros(4))
def analyze(R):
    V=s.Matrix.hstack(*[c(b,R).reshape(16,1) for b in basis])
    B=s.Matrix.hstack(*[read(c(b,R)) for b in basis])
    assert V.rank()==5 and B.rank()==4
    print('ranks',V.rank(),B.rank())
    N=build(V.nullspace()[0])
    K=next(build(w) for w in B.nullspace() if c(build(w),R)!=s.zeros(4))
    D=c(K,R)
    f=read(c(K,D));g=read(c(N,D))
    assert g[1]==0 and f[1]!=0 and s.Matrix.hstack(f,g).rank()==2
    print('K',K,'N',N,'second',f.T,g.T,'rank',s.Matrix.hstack(f,g).rank())
    return B
B=analyze(Y)
A=Y.copy()
for i in [2,3]:A[i,0]=A[0,i]=rt(3)*Y[0,i]
C=analyze(A)
print('combined',B.col_join(C).rank())
assert B.col_join(C).rank()==5
