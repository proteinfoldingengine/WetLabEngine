"""Exact controls for the static and conversion theorems. Python 3.11+, SymPy."""
import sympy as S
from itertools import permutations,combinations,product
from collections import Counter

Q=S.Rational
i=S.I
I=S.eye(3)
Z=S.zeros(3)
s=[S.Matrix(v) for v in ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))]
N=[v*v.T/3 for v in s]
P=[I-n for n in N]
R=range(4)
k=Q(3,8)
E=[k*p for p in P]
F=[I/2-e for e in E]

def comm(X,Y):
    return X*Y-Y*X

def area(M,b,c,d):
    return comm(M[b]-M[c],M[b]-M[d])

def clean(A):
    return A.applyfunc(S.expand)

def fixed(M,scale=32):
    return all(clean(M[a]-scale*(area(M,b,c,d).H*area(M,b,c,d)))==Z
               for a,b,c,d in permutations(R))

def state(a,t):
    return I/3+t*(N[a]-I/3)

assert sum(E,Z)==sum(F,Z)==I
assert fixed(E) and not fixed(F) and not fixed([I/4]*4)
for a,b,c,d in permutations(R):
    J=area(E,b,c,d)
    assert J==area(F,b,c,d)
    assert 32*J.H*J==E[a]
    assert 32*J.H*J+F[a]==I/2
    assert E[a]*N[a]==Z
    assert (I-8*F[a]/3)*N[a]==-N[a]/3
    assert (I-8*E[a]/3)==N[a]
    assert 4*E[a]/3==state(a,-Q(1,2))
    assert 4*F[a]/3==state(a,Q(1,2))
    assert (E[a]-E[b])*(s[c]-s[d])==S.zeros(3,1)
    assert (F[a]-F[b])*(s[c]-s[d])==S.zeros(3,1)
# A partial flip is a diagnostic outside the normalized family.
assert area([F[0],*E[1:]],0,1,2)!=area(E,0,1,2)
assert not fixed(E,31)
assert not fixed([k*N[j] for j in R])
print('24 orders and both signs: same reconstruction, one direct fixed point; wrong scale and partial flip rejected')

# All six preserved zero directions. X(a) = sum_r s[a,r] H_r, with three free
# traceless Hermitian coefficient matrices (8 real coordinates each).
def herm(v):
    a,b,c,d,e,f,g,h=v
    return S.Matrix([[a,c+i*d,e+i*f],[c-i*d,b,g+i*h],[e-i*f,g-i*h,-a-b]])
v=S.symbols('v0:24',real=True)
H=[herm(v[8*j:8*j+8]) for j in range(3)]
A=[sum((q[j]*H[j] for j in range(3)),Z) for q in s]
edges=list(combinations(R,2))
rows=[]
for a,b in edges:
    c,d=sorted(set(R)-{a,b})
    value=(A[a]-A[b])*(s[c]-s[d])
    eq=[f(z) for f in (S.re,S.im) for z in value]
    rows.append(S.linear_eq_to_matrix(eq,v)[0])
stats=[]
for size in range(7):
    counts=Counter()
    for subset in combinations(range(6),size):
        B=S.Matrix.vstack(*[rows[j] for j in subset]) if size else S.zeros(0,24)
        counts[24-B.rank()]+=1
    stats.append(counts)
assert stats==[{24:1},{19:6},{14:15},{9:20},{4:15},{1:6},{1:1}]
B=S.Matrix.vstack(*rows)
w=B.nullspace()[0]
direction=[X.subs(dict(zip(v,w))) for X in A]
factor=S.simplify(direction[0][0,1]/(N[0][0,1]))
assert factor!=0 and all(direction[j]==factor*(N[j]-I/3) for j in R)
print('intersection constraints: nullity counts by subset size', [dict(sorted(c.items())) for c in stats])

# A common operator on all four physical input states.
def omega(X):
    return (S.trace(X)*I-X.T)/2
def raw(X):
    return 32*sum((C*X*C.H for C in [area(E,*sorted(set(R)-{a})) for a in R]),Z)
for j in range(9):
    M=S.zeros(3)
    M[j]=1
    assert omega(M)==raw(M)
t,u=S.symbols('t u',real=True)
for a in R:
    assert clean(omega(state(a,t))-state(a,-t/2))==Z
    assert clean((1-u)*state(a,t)+u*omega(state(a,t))-state(a,(1-3*u/2)*t))==Z
    assert S.expand(S.trace(N[a]*state(a,t))-(1+2*t)/3)==0
    for p in (Q(1,2),-Q(1,2)):
        error=omega(state(a,p))-state(a,-p)
        assert sum(abs(e)*n for e,n in error.eigenvals().items())/2==Q(1,6)
        assert S.trace((state(a,p)-state(a,-p))**2)==Q(2,3)
for a,b,c,d in permutations(R):
    T=[state(j,t) for j in R]
    J=area(T,b,c,d)
    assert clean(J-t**2*area(N,b,c,d))==Z
    assert clean(J.H*J-Q(16,27)*t**4*P[a])==Z
assert sum((omega(x) for x in N),Z)==4*I/3
print('common reversing channel: all 9 units; strength -t/2, squared-commutator factor 1/16, full reversal error 1/6')

# Four-label fixed point: derive the signed coefficients with free noncommuting
# variables rather than checking these identities only on a candidate.
A0,A1,A2=S.symbols('A0:3',commutative=False)
X0,X1,X2=S.symbols('X0:3',commutative=False)
aa=(A0,A1,A2)
xx=(X0,X1,X2)
def signed(V,q):
    return sum(q[j]*V[j] for j in range(3))
def symm(x,y):
    return x*y+y*x
g=[signed(aa,q) for q in s]
brackets=[comm(aa[(j+1)%3],aa[(j+2)%3]) for j in range(3)]
for a,b,c,d in permutations(R):
    J=comm(g[b]-g[c],g[b]-g[d])
    assert any(S.expand(J-sign*4*signed(brackets,s[a]))==0 for sign in (-1,1))
    base=sum(x*x for x in xx)
    mixed=[symm(xx[(j+1)%3],xx[(j+2)%3]) for j in range(3)]
    assert S.expand(signed(xx,s[a])**2-base-signed(mixed,s[a]))==0
assert sum(s,S.zeros(3,1))==S.zeros(3,1) and sum((v*v.T for v in s),Z)==4*I

# Symbolic products after the three kernel vectors become an orthonormal basis.
x,y,z=S.symbols('x y z')
mu,r=S.symbols('mu r',positive=True)
def block(j,x):
    M=S.zeros(3)
    u,v=(j+1)%3,(j+2)%3
    M[u,v],M[v,u]=x,S.conjugate(x)
    return M
X,Y,D=[block(j,v) for j,v in enumerate((x,y,z))]
a,b,c=[mu*symm(u,v) for u,v in [(Y,D),(D,X),(X,Y)]]
for j,(u,v,w,A,L,M) in enumerate([(x,y,z,a,b,c),(y,z,x,b,c,a),(z,x,y,c,a,b)]):
    assert A==block(j,mu*S.conjugate(v*w))
    assert i*comm(L,M)==block(j,-i*mu**2*u**2*v*w)
solutions=S.solve([8*mu*r**2-1,mu**2*r**3-1],(mu,r),dict=True)
assert solutions==[{mu:512,r:Q(1,64)}]
assert S.simplify(mu**3*(-i/mu**2)**2).subs(mu,512)==-Q(1,512)
assert 512//16==32
print('noncommutative expansion and cyclic products checked; positive solution mu=512, r=1/64, lambda=32')

# Non-real unitary conjugation and a positive, normalized, non-tetrahedral frame.
U=S.Matrix([[3,4*i,0],[4*i,3,0],[0,0,5]])/5
assert U.H*U==I
assert fixed([U*e*U.H for e in E])
assert not fixed([Q(1,2)*e+Q(1,8)*I for e in E])
for a in R:
    H=I-2*state(a,t)
    assert clean(H*N[a]-(1-4*t)*N[a]/3)==Z
    assert clean(H*P[a]-(1+2*t)*P[a]/3)==Z
    assert clean(state(a,Q(1,4))-(E[a]+3*F[a])/3)==Z
    assert I-2*state(a,Q(1,4))==P[a]/2
print('non-real frame, attenuated control, original complement and sharp half-strength example passed')
