"""Occupied-center tests and face enumeration. Python 3 + SymPy."""
from itertools import combinations, permutations, product
import sympy as sp
if not __debug__:raise RuntimeError("Enable assertions")
R, I, ket, root = sp.Rational,sp.eye,lambda n,j:sp.eye(n)[:,j],sp.sqrt
def red(x):return sp.simplify(sp.expand_complex(x))
def mat(A):return A.applyfunc(red)
def tr(A):return red(sp.trace(A))
def check(x,y=0):
    z=x-y
    if isinstance(z,sp.MatrixBase):assert all(red(q)==0 for q in z),z
    else:assert red(z)==0,z
def pure(v):return mat(v*v.H)
def gram(S):return sp.Matrix([[tr(a*b) for b in S] for a in S])
def mix(S,w):return mat(sum((a*t for a,t in zip(S,w)),sp.zeros(*S[0].shape)))
def choose(H):
    # Only the Gram matrix is available. Enumerate affinely independent subsets.
    n=H.rows
    candidates=[]
    for k in range(1,n+1):
        for J in combinations(range(n),k):
            F=H.extract(J,J)
            ones=sp.ones(k,1)
            K=F.row_join(-ones).col_join(ones.T.row_join(sp.zeros(1)))
            if red(K.det())==0:continue
            u=mat(K.inv()*ket(k+1,k))
            if any(a<0 for a in u[:k]):continue
            w=sp.zeros(n,1)
            for i,a in zip(J,u[:k]):w[i]=a
            if all(red(t-u[k])>=0 for t in H*w):candidates.append((w,u[k]))
    assert candidates
    return candidates
def test(S,p,v,d):
    for state in S:
        check(state,state.H);check(tr(state),1)
        assert all(red(x)>=0 for x in state.eigenvals())
    H=gram(S)
    fits=choose(H)
    w,P=fits[0]
    M=mix(S,w)
    for f,g in fits:check(g,P);check(mix(S,f),M)
    check(P,p);check(tr(M*M),P)
    cube=sum(w[i]*w[j]*w[k]*sp.re(tr(S[i]*S[j]*S[k]))
             for i,j,k in product(range(len(S)),repeat=3))
    V=red(cube-P**2)
    check(cube,tr(M**3));check(V,v)
    check(tr(M*(M-P*I(M.rows))**2),v)
    # Check on the actual support, unavailable to choose().
    total=sum(S,sp.zeros(*M.shape))
    assert total.rank()==d
    Q=mat(total*total.pinv())
    check(tr((M-Q/d)**2),P-1/R(d))
    assert (V==0)==(M==Q/d)
    if all(tr(a*a)==1 for a in S):
        C=[mat(M*a-a*M) for a in S]
        check(sum(t*tr(c.H*c) for t,c in zip(w,C))/2,v)
    return H,M,w
a,b,c=[ket(3,j) for j in range(3)]
minus=[a,(-a+root(3)*b)/2,(-a-root(3)*b)/2]
plus=[(b+c)/root(2),(a+c)/root(2),(a+b)/root(2)]
L,H=[list(map(pure,S)) for S in (minus,plus)]
for i,j in combinations(range(3),2):
    check(minus[i].dot(minus[j]),-R(1,2));check(plus[i].dot(plus[j]),R(1,2))
    for S in (L,H):
        check(tr(S[i]*S[j]),R(1,4))
        assert (S[i]-S[j]).eigenvals()=={0:1,-root(3)/2:1,root(3)/2:1}
for S,d,loop,v in [(L,2,-R(1,8),0),(H,3,R(1,8),R(1,18))]:
    G,M,w=test(S,R(1,2),v,d)
    check(G,(3*I(3)+sp.ones(3))/4);check(w,sp.ones(3,1)/3)
    check(tr(S[0]*S[1]*S[2]),loop)
    for J in permutations(range(3)):
        U=[S[i] for i in J]
        check(gram(U),G);check(tr(U[0]*U[1]*U[2]),loop)
    print('Triple: real loop',loop,'P = 1/2, V =',v,'occupied dimension',d)
top=(a+b+c)/root(3)
check(M,I(3)/6+pure(top)/2)
for s in H:
    check(tr(s*pure(top)),R(2,3))
    q=M*s-s*M
    check(tr(q.H*q),R(1,9))
check(sum(abs(t)*m for t,m in (M-I(3)/3).eigenvals().items())/2,R(1,3))
print('Positive loop: all three commutator norms 1/3. Minimum trace distance to center 1/3.')
test(H+[H[0]],R(1,2),R(1,18),3)
test([sp.diag(s,0) for s in H],R(1,2),R(1,18),3)
D=sp.diag(1,sp.I,-1)
test([D*s*D.H for s in H],R(1,2),R(1,18),3)
S=[sp.diag(R(2,3),R(1,3),0),sp.diag(R(9,10),0,R(1,10))]
_,m,w=test(S,R(5,9),R(2,81),3)
check(w,ket(2,0));assert m.rank()==2
check(S[0]*S[1],S[1]*S[0])
print('Duplicates, padding, complex rotation and singular optimum with an inactive state pass.')
x,y=[ket(2,j) for j in range(2)]
phase=(-1+root(3)*sp.I)/2
T=[pure(x)]+[pure((x+root(2)*phase**j*y)/root(3)) for j in range(3)]
test(T,R(1,2),0,2)
for face in combinations(T,3):test(face,R(5,9),R(2,81),2)
test([pure(x)]*4,1,0,1)
assert pure(x)!=I(2)/2
print('Tetrahedron: V = 0. Each face has V = 2/81. Identical pure outputs center only on their line.')
aux=sp.diag(R(3,4),R(1,4))
def append(S,t):return [sp.kronecker_product(s,t) for s in S]
def partial(z,d,k):
    return (sp.Matrix(d,d,lambda i,j:tr(z[k*i:k*i+k,k*j:k*j+k])),
            sum((z[k*i:k*i+k,k*i:k*i+k] for i in range(d)),sp.zeros(k)))
out=append(L,aux)
test(out,R(5,16),R(3,256),4)
for A,Z in zip(L,out):
    u,v=partial(Z,3,2)
    check(u,A);check(v,aux)
for i,j in combinations(range(3),2):
    for U in [L,out]:
        check(sum(abs(t)*m for t,m in (U[i]-U[j]).eigenvals().items())/2,root(3)/2)
test(append(L,I(2)/2),R(1,4),0,4)
test(append(H,I(2)/2),R(1,4),R(1,72),6)
print('Silent spectator changes V from 0 to 3/256 and preserves each trace distance.')
print('Uniform spectator: mixed triples have V = 0 and 1/72. Exact checks passed.')
