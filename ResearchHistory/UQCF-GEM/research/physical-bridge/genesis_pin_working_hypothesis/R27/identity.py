"""R27 relational identity, independence and two Gram determinants. Run with assertions enabled."""
from itertools import combinations,permutations
from sympy import Matrix,I,diag,expand,symbols
Q=Matrix([[1]*4,[1,1,I,I],[1,-1,1,-1]])
G=Q.H*diag(64,3,5)*Q
H=Matrix(4,4,lambda i,j:expand(G[i,j]*G[j,i]))
V=range(4)
assert G.det()==0 and G.rank()==3
assert H.eigenvals()=={17288:1,2620:1,768:1,60:1}
assert H.det()==2087173324800
for T in combinations(V,3):
    assert G.extract(T,T).det().expand()==7680
    assert len({H[i,j] for i,j in combinations(T,2)})==3
    i,j,k=T
    z=expand(G[i,j]*G[j,k]*G[k,i])
    assert z.as_real_imag()[0]==252960 and abs(z.as_real_imag()[1])==1860
d=symbols('d',real=True)
for i,j in combinations(V,2):
    L=H.copy()
    L[i,j]=L[j,i]=-1
    autos=[p for p in permutations(V) if L.extract(p,p)==L]
    assert len(autos)==2
    assert sum(p[i]==i for p in autos)==1
    K=H.copy()
    K[i,j]=K[j,i]=H[i,j]+d
    slope=expand(K.det()).coeff(d,1)
    assert slope!=0
    print((i,j),autos,'operator determinant slope',slope)
