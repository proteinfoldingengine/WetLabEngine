"""Exact completion test. Python 3.12, SymPy 1.14."""
from sympy import Rational as Q, I, Matrix, expand, simplify, sqrt, N
from itertools import permutations
u,v,w=Q(8,9),Q(1,24),Q(5,72)
a,b,r=u+w+I*v,u-w+I*v,1-2*w
G=Matrix([[1,r,a,b],[r,1,b,a],[a.conjugate(),b.conjugate(),1,r],[b.conjugate(),a.conjugate(),r,1]])
def norm(z):return expand(z*z.conjugate())
def test(ids,flip):
    g=G.extract(ids,ids)
    d,x,y,t=map(abs,[g[0,1],g[0,2],g[0,3],g[2,3]])
    B,C=[expand(g[0,1]*g[1,k]*g[k,0]) for k in (2,3)]
    if flip:C=C.conjugate()
    H=Matrix([[1,d],[d,1]]).inv()
    X,Y=Matrix([x,B/(d*x)]),Matrix([y,C/(d*y)])
    m=expand((X.H*H*Y)[0])
    e,f=[expand(1-(Z.H*H*Z)[0]) for Z in (X,Y)]
    assert e==f and e>0 and t>e
    lo,hi=expand(norm(m)-(t-e)**2),expand((t+e)**2-norm(m))
    return lo,hi,e,t,norm(m),B,C
seen=set()
for ids in permutations(range(4)):
    for flip in [False,True]:
        lo,hi,e,t,M,B,C=test(ids,flip)
        feasible=bool(min(lo,hi)>=0)
        edge=abs(G[ids[0],ids[1]])
        assert feasible==(not flip or edge!=abs(a))
        if edge==abs(a):assert (B==C)==(not flip)
        if (edge,flip) not in seen:
            seen.add((edge,flip))
            print(ids,flip,feasible,'B,C',B,C,'R,t,M2',e,t,M,'slack',lo,hi,'min,max',N(sqrt(M)-e,12),N(sqrt(M)+e,12))
assert len(seen)==6
# Alternate full completion. Reverse only the 13 phase in a positive star gauge.
from itertools import combinations
D=Matrix.diag(*[G[0,k].conjugate()/abs(G[0,k]) for k in range(4)])
K=(D.H*G*D).applyfunc(expand)
L=K.copy()
L[1,3],L[3,1]=K[3,1],K[1,3]
def tri(T,i,j,k):return expand(T[i,j]*T[j,k]*T[k,i])
for n in (1,2,3):
    for ids in combinations(range(4),n):
        assert simplify(L.extract(ids,ids).det()-K.extract(ids,ids).det())==0
        if n==3:assert tri(L,*ids).as_real_imag()[0]==tri(K,*ids).as_real_imag()[0]
assert K.rank()==3 and simplify(L.det())>0
print('alternate determinant',simplify(L.det()))
for i,j,k,l in permutations(range(4)):
    def sign(T):return tri(T,i,j,k).as_real_imag()[1]*tri(T,i,j,l).as_real_imag()[1]>0
    assert (sign(K)==sign(L))==(abs(G[i,j])==abs(a))

# With neither cyclic real part fixed, the entrywise modulus is a real witness.
W=G.applyfunc(abs)
for row in [[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]]:
    vec=Matrix(row)
    lam=(W*vec)[0]
    assert W*vec==lam*vec and lam>0
    print('real witness eigenvalue',lam,N(lam))
