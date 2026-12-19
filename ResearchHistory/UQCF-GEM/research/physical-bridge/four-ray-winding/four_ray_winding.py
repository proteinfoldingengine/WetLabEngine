"""Exact checks with Python 3 and SymPy. Run with assertions enabled."""
from itertools import combinations, product
from sympy import I, Rational as Q, eye
edges=list(combinations(range(4),2))
faces=[(0,1,2),(0,2,3),(0,3,1),(1,3,2)]
def gram(vals,twist):
    G=eye(4)
    for (i,j),v in zip(edges,vals):
        z=v*(I if (i,j)!=(1,3) else -I) if twist else v
        G[i,j]=z
        G[j,i]=z.conjugate()
    return G
def check(vals,mu):
    for twist in [False,True]:
        G=gram(vals,twist)
        assert G.is_hermitian
        for i,j,k in faces:
            z=G[i,j]*G[j,k]*G[k,i]
            assert z==(I if twist else 1)*abs(z)
        H=G-mu*eye(4)
        assert all(H[:k,:k].det()>0 for k in range(1,5))
for upper,mu in [(Q(56,100),Q(17,1000)),(Q(517,1000),Q(1,10))]:
    for vals in product([Q(1,2),upper],repeat=6):
        check(vals,mu)
    print('64 corners x 2 verified, upper',upper,'minimum eigenvalue >',mu)
v=[Q(x,1000) for x in (502,505,508,511,514,517)]
check(v,Q(1,10))
for twist in (False,True):
    G=gram(v,twist)
    print('W',int(twist), 'eigenvalues',sorted(float(x) for x in G.charpoly().as_poly().nroots()))
    if twist:
        S=gram([Q(1)]*6,True)-eye(4)
        assert S*S==3*eye(4)
# Asymmetric example below 0.5 on one edge, with every triangle protected
u=[Q(x,1000) for x in (421,542,545,548,551,480)]
for i,j,k in faces:
    M=gram(u,False)
    a,b,c=M[i,j],M[j,k],M[k,i]
    assert a*a+b*b+c*c+2*a*b*c>1
check(u,Q(1,100))
print('PASS')
