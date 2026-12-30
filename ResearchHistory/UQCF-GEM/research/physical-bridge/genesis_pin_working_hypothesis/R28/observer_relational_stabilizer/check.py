from itertools import combinations, product
from collections import Counter
import sympy as s
I=s.eye(2); X=s.Matrix([[0,1],[1,0]]); Z=s.diag(1,-1); J=s.Matrix([[0,-1],[1,0]])
K=s.kronecker_product
A=[K(u,I) for u in (I,X,Z,J)]
B=[K(I,u) for u in (I,X,Z,J)]
C=s.diag(I,X) # controlled X, not a supplied physical transformation
assert C.T*C==s.eye(4)
assert C*K(Z,I)==K(Z,I)*C
assert C*K(X,I)*C.T==K(X,X)
for factor in (A,B):
    assert s.Matrix.hstack(*(u.reshape(16,1) for u in factor),K(X,X).reshape(16,1)).rank()==5
# Independent graph enumeration via subsets, with explicit matrix equality and components by partition closure.
counts=Counter(); sign_count=0; odd_count=0
edges=list(combinations(range(4),2))
for k in range(7):
    for eset in combinations(edges,k):
        G=s.eye(4)*4
        for i,j in eset:G[i,j]=G[j,i]=1
        parts=[{i} for i in range(4)]
        for i,j in eset:
            a=next(p for p in parts if i in p); b=next(p for p in parts if j in p)
            if a!=b:parts=[p for p in parts if p!=a and p!=b]+[a|b]
        shape=tuple(sorted(map(len,parts),reverse=True)); counts[shape]+=1
        accepted=[]
        for d in product((-1,1),repeat=4):
            S=s.diag(*d)
            if S*G*S.T==G:accepted.append(S.det())
        assert len(accepted)==2**len(parts)
        assert (-1 not in accepted)==all(n%2==0 for n in shape)
        sign_count+=len(accepted);odd_count+=accepted.count(-1)
assert counts=={(1,1,1,1):1,(2,1,1):6,(2,2):3,(3,1):16,(4,):38}
assert sign_count==216 and odd_count==64
print('64 graphs; 1024 sign cases; 216 stabilizers; 64 odd witnesses; controlled-X cut ambiguity verified')
