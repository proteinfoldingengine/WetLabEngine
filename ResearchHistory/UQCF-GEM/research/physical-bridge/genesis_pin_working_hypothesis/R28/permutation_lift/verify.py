import itertools as it
import sympy as s
I=s.I
R=s.Rational
rt=s.sqrt
w=(-1+I*rt(3))/2
E=lambda j:s.eye(4)[:,j]
S=lambda z:s.simplify(s.expand_complex(z))
M=lambda a:a.applyfunc(S)
c=(-1+3*I)/5
N=[M((E(0)+w**j*E(1))/rt(2)) for j in range(3)]+[(E(0)+E(2))/rt(2),(E(0)+c*E(2)+rt(R(3,5))*E(3))/rt(2)]
a,b,d=rt(R(3,5)),(rt(3)+1)/(2*rt(5)),(rt(3)-1)/(2*rt(5))
eta=(-19+12*rt(6)*I)/35
P=[M(a*E(0)+b*w**j*E(1)+d*w**(-j)*E(2)) for j in range(3)]+[rt(R(5,12))*E(0)+rt(R(7,12))*E(3),rt(R(5,12))*E(0)+rt(R(7,12))*eta*E(3)]
def gram(X):
    return M(s.Matrix([[(x.H*y)[0] for y in X] for x in X]))
def tri(G,i,j,k):
    return S(G[i,j]*G[j,k]*G[k,i])
def groups(G):
    T={t:tri(G,*t) for t in it.permutations(range(5),3)}
    return [p for p in it.permutations(range(5)) if all(T[t]==T[tuple(p[i] for i in t)] for t in T)]
C3=[(j,(j+1)%3,(j+2)%3,3,4) for j in range(3)]
for X in (N,P):
    G=gram(X)
    assert all(S(G[i,j]*s.conjugate(G[i,j]))==(1 if i==j else R(1,4)) for i in range(5) for j in range(5))
    assert S(gram([X[i] for i in (0,1,3,4)]).det())>0
    assert groups(G)==C3
    # Relabeling and independent ray phases leave group action up to conjugation.
    perm=[3,1,4,0,2]
    X2=[M(w**i*X[j]) for i,j in enumerate(perm)]
    H=gram(X2)
    assert set(groups(H))=={tuple(perm.index(p[j]) for j in perm) for p in C3}
    Q=M(sum((x*x.H for x in X),s.zeros(4))/5)
    assert S(s.trace(Q**2))==R(2,5)
U=s.diag(1,w,1,1)
V=s.diag(1,w,w**2,1)
for X,A in [(N,U),(P,V)]:
    assert M(A.H*A)==s.eye(4)
    assert M(A**3)==s.eye(4)
    assert all(M(A*X[j]-X[(j+1)%3])==s.zeros(4,1) for j in range(3))
    assert all(M(A*X[j]-X[j])==s.zeros(4,1) for j in (3,4))
    assert all(M(s.eye(4)*x-x)==s.zeros(4,1) for x in X)
# Product exponent multiplicities possible for order 3, mod global phase.
def mult(a,b):
    return sorted([sum(x%3==r for x in (0,a,b,a+b)) for r in range(3) if any(x%3==r for x in (0,a,b,a+b))],reverse=True)
assert {tuple(mult(a,b)) for a,b in it.product(range(3),repeat=2)}=={(4,),(2,2),(2,1,1)}
assert M(s.kronecker_product(s.diag(1,w**2),s.diag(1,w)))==M(V)
print('both rank 4; all pair probability 1/4; equal-weight purity 2/5')
print('all 120 permutations: same subgroup C3 acting (012), fixing 3,4; phase/relabel controls passed')
print('order-three generator spectra: N 3+1; P 2+1+1')
print('possible product multiplicities: 4, 2+2, 2+1+1; P product-local; identity stationary')
