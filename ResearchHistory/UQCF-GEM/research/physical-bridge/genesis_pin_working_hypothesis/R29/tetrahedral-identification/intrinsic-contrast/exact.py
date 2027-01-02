"""Python 3.11+, SymPy. Exact static identities and controls. Keep assertions on."""
import sympy as s
from itertools import permutations, product, combinations
from hashlib import sha256

R=s.Rational
L=range(4)
I=s.eye(3)
Z=s.zeros(3)
V=[s.Matrix(x) for x in ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))]
N=[v*v.T/3 for v in V]
P=[I-n for n in N]
k=R(3,8)
a,b,c,d=s.symbols('a b c d',real=True)

def exp(X):
    return X.applyfunc(s.expand)

def bracket(X,Y):
    return X*Y-Y*X

def area(p,j,l,m):
    return bracket(p[j]-p[l],p[j]-p[m])

def subspace(p,i):
    return [p[j] for j in L if j!=i]

def native(X):
    return k*sum((p*X*p for p in P),Z)

# The off-diagonal contrast space is exactly the 5/6 eigenspace.
units=[]
for j in range(9):
    E=s.zeros(3)
    E[j]=1
    units.append(E)
basis=[(e+e.T) for e in units if sum(e[j,l] for j,l in ((0,1),(1,2),(0,2)))]
assert len(basis)==3 and all(native(e)==5*e/6 for e in basis)
Phi=s.Matrix.hstack(*(native(e).reshape(9,1) for e in units))
assert Phi.eigenvals()=={1:1,R(5,6):3,R(1,2):5}
assert s.Matrix.hstack(*[(p-P[0]).reshape(9,1) for p in P[1:]]).rank()==3
axes={tuple(v*v.T/3) for v in (s.Matrix(w) for w in product([-1,1],repeat=3))}
assert axes=={tuple(n) for n in N}
print('channel multiplicities 1,3,5; four repeated-eigenvalue axes')

count=0
Cs=[]
for i in L:
    H=P[i]
    n=N[i]
    j,l,m=[r for r in L if r!=i]
    C=area(P,j,l,m)
    Cs.append(C)
    assert C.T*C==R(16,27)*H and C*n==n*C==Z and C.rank()==2
    for frames in (P,N):
        for order in permutations((j,l,m)):
            J=area(frames,*order)
            assert J==C or J==-C
            assert J.T*J==R(16,27)*H
            count+=1
    A=P[j]-P[l]
    B=P[j]-P[m]
    X=a*A+b*B
    Y=c*A+d*B
    assert exp(bracket(X,Y)-(a*d-b*c)*C)==Z
    assert exp(bracket(X,(a+b)*X))==Z
    h=s.expand(s.trace(X*X))
    assert s.expand(h-R(16,9)*(a*a+a*b+b*b))==0
    assert s.expand(s.trace(X*n))==0
    assert exp(n*X*n)==Z
    D=H*X*H
    assert s.expand(s.trace(D))==0 and exp(D*D-h*H/3)==Z
    assert exp(n*X*X*n-h*n/6)==Z
    cross=H*X*n*X*H
    assert s.expand(s.trace(cross)-h/6)==0
    assert exp(cross*cross-h*cross/6)==Z
    assert exp(H*X*X*H-h*H/3-cross)==Z
    assert s.Matrix.hstack(*[ (H*p*H).reshape(9,1) for p in (A,B) ]).rank()==2
    W=sum(((u-v)**2 for u,v in combinations(subspace(P,i),2)),Z)
    assert W==R(20,9)*H+R(8,9)*n
    # Reject a universal all-contrasts claim. This is the radial contrast.
    radial=H/2-n
    assert n*radial**2*n==n and H*radial**2*H==H/4
print(count,'order/complement cases; four symbolic tangent spaces, area law and radial reversal')
assert sum((C.T*C for C in Cs),Z)==R(128,81)*I
E=[R(81,128)*C.T*C for C in Cs]
assert sum(E,Z)==I and all(E[i]==k*P[i] for i in L)
# Space transforming under the sign of permutations of the other three.
A=s.Matrix(3,3,s.symbols('x:9'))
constraints=[]
for pi in permutations(range(3)):
    Q=I[list(pi),:]
    constraints.extend(Q*A*Q.T-Q.det()*A)
mat,_=s.linear_eq_to_matrix(constraints,list(A))
assert mat.rank()==8 and mat*Cs[0].reshape(9,1)==s.zeros(54,1)
print('normalized effects equal 3P_i/8; sign-changing operator space dimension 1')

def branch(mode,i,X):
    p,n,C=P[i],N[i],Cs[i]
    if mode==0:
        return k*p*X*p
    if mode==1:
        return X/8+k*n*X*n
    if mode==2:
        return R(81,128)*C*X*C.T
    raise ValueError(mode)

def total(mode,X):
    return sum((branch(mode,i,X) for i in L),Z)

for X in units:
    assert total(0,X)==total(1,X)==native(X)
    assert total(2,X)==(s.trace(X)*I-X.T)/2
assert total(2,basis[0])!=native(basis[0])
F=[[branch(mode,i,I) for i in L] for mode in range(3)]
for i in L:
    assert F[0][i]==F[2][i]==E[i]
    assert F[1][i]==I/2-E[i]
    assert F[1][i].is_positive_definite
    assert [s.trace(F[r][i]*P[i]/2) for r in range(3)]==[k,R(1,8),k]
    assert [s.trace(F[r][i]*N[i]) for r in range(3)]==[0,R(1,2),0]
    for j in L:
        assert s.trace(F[0][i]*F[0][j])==s.trace(F[1][i]*F[1][j])
        assert s.trace((F[0][i]-I/4)*(P[j]/2-N[j]))==(k if i==j else -R(1,8))
        assert s.trace((F[1][i]-I/4)*(P[j]/2-N[j]))==(-k if i==j else R(1,8))
# Sign of every operator-space response difference reverses.
X=s.Matrix(3,3,s.symbols('y:9'))
X=X-s.trace(X)*I/3
assert all(s.expand(s.trace(F[0][i]*X)+s.trace(F[1][i]*X))==0 for i in L)
print('all nine operator units, all response signs, and anonymous response tables verified')

def word(mode,w):
    X=I/3
    for i in w:
        X=branch(mode,i,X)
    return s.trace(X)

weights={}
for n in range(4):
    W=list(product(L,repeat=n))
    for w in W:
        weights[w]=tuple(word(mode,w) for mode in range(3))
    for mode in range(3):
        assert sum(weights[w][mode] for w in W)==1
for i in L:
    for j in L:
        assert len(set(weights[i,j]))==1
        assert sum(weights[i,l,j][0] for l in L)==sum(weights[i,l,j][1] for l in L)
for mode in range(3):
    W=list(product(L,repeat=3))
    q=sum(weights[w][mode] for w in W if len(set(w))==2)
    same=sum(weights[w][mode] for w in W if w[0]==w[2])
    assert q==[R(131,192),R(113,192),R(33,64)][mode]
    assert same==[R(17,48),R(17,48),R(3,16)][mode]
    print('model',mode,'exactly two equal',q,'agreement at separation two',same)
rows=''.join(''.join(map(str,w))+'|'+'|'.join(map(str,row))+'\n' for w,row in weights.items())
print('85 words for all three models',sha256(rows.encode()).hexdigest())

# Exploratory extension. Reconstruct all contrast modes from any one plane.
for i in L:
    p=P[i]
    assert s.Matrix.hstack(*[(p*x*p).reshape(9,1) for x in basis]).rank()==3
    assert s.Matrix.hstack(*[(N[i]*x*N[i]).reshape(9,1) for x in basis]).rank()==1
    for j,l in combinations([v for v in L if v!=i],2):
        X=R(9,10)*p*P[j]*p
        Y=R(9,10)*p*P[l]*p
        assert X.trace()==Y.trace()==1
        assert (X-Y)**2==R(12,25)*p
        assert R(25,32)*(X-Y)**2==E[i]
        assert sorted(s.trace(e*(X-Y)) for e in E)==[-R(1,5),0,0,R(1,5)]
print('four compression ranks 3 vs 1; all 12 archived-type state differences recover the effects')

# Anonymous cubic criterion and support-rank obstruction.
for mode in L[:2]:
    assert sum(s.trace(f**2) for f in F[mode])==R(9,8)
    assert sum(s.trace(f**3) for f in F[mode])==[R(27,64),R(33,64)][mode]
    assert sum(s.trace(f*(f-k*I)**2) for f in F[mode])==[0,R(3,32)][mode]
    assert sum(s.trace(f.T*f) for f in F[mode])==R(9,8)
assert sorted({tuple(sorted(v)) for v in product(L,repeat=4) if sum(v)==8})==[
    (0,2,3,3),(1,1,3,3),(1,2,2,3),(2,2,2,2)]
# Centered pair tables permit both signs under a permutation. Sharp cases.
for mode in [0,1]:
    response=s.Matrix(4,4,lambda i,j:s.trace((P[i]/2-N[i])*F[mode][j]))
    for sign in [1,-1]:
        score=max(min(sign*response[i,pi[i]] for i in L) for pi in permutations(L))
        assert score== (k if sign==1-2*mode else R(1,8))
print('second moments 9/8 both; cubic moments 27/64 vs 33/64; signed matching bounds attained')
