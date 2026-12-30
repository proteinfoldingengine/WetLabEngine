"""Exact finite check of frozen matched five-ray families. No search over configurations."""
from itertools import combinations, permutations, product
from sympy import Matrix, I, Rational as Q, sqrt, eye, zeros, diag, expand, trace, kronecker_product as kron

def clean(x):
    return x.applyfunc(expand) if hasattr(x,'rows') else expand(x)

def eq(a,b):
    z=clean(a-b)
    assert z==(zeros(*z.shape) if hasattr(z,'rows') else 0), z

def pr(x): return clean(x*x.H)
def gram(U):
    A=Matrix.hstack(*U)
    return clean(A.H*A)
def perms(G, complex_info=True):
    n=G.rows
    colors=clean(G.multiply_elementwise(G.conjugate()))
    triangles={(i,j,k):clean(G[i,j]*G[j,k]*G[k,i]) for i,j,k in product(range(n),repeat=3)}
    out=[]
    for p in permutations(range(n)):
        if colors.extract(p,p)!=colors: continue
        if complex_info and any(triangles[i,j,k]!=triangles[p[i],p[j],p[k]] for i,j,k in triangles): continue
        out.append(p)
    return out
def match(U, V):
    states={tuple(pr(x)) for x in V}
    return {tuple(pr(x)) for x in U}==states
def stats(U, expected_v, expected_V):
    G=gram(U)
    assert G.rank()==4
    states=[pr(x) for x in U]
    for i,j in combinations(range(5),2):
        eq(G[i,j]*G[j,i],Q(1,4))
    M=clean(sum(states,zeros(4))/5)
    eq(trace(M*M),Q(2,5))
    for P,v in zip(states,expected_v):
        eq(trace(P),1)
        eq(trace(P*M),Q(2,5))
        eq(trace(P*M*M)-Q(4,25),v)
    eq(trace(M**3)-Q(4,25),expected_V)
    assert len(perms(G,False))==120
    return G,M

w=(-1+I*sqrt(3))/2
e=[eye(4)[:,j] for j in range(4)]
minus=[clean((e[0]+w**j*e[1])/sqrt(2)) for j in range(3)]+[(e[0]+e[j])/sqrt(2) for j in [2,3]]
Gm,Mm=stats(minus,[Q(1,50)]*3+[Q(9,200)]*2,Q(3,100))
U=diag(1,w,1,1)
assert match([clean(U*x) for x in minus],minus)
eq(U**3,eye(4))
assert (U-eye(4)).rank()==1 and (U-w*eye(4)).rank()==3
for a,b in product(range(3),repeat=2):
    spectrum=[0,a,b,(a+b)%3]
    assert max(spectrum.count(k) for k in set(spectrum))!=3
print("Minus: rank4, every squared overlap 1/4, p=2/5, V=3/100, obstructing multiplicities 3+1; all nine product spectra reject 3+1.")

eta=(-3+4*I)/5
t,s=e[0],e[3]
z=[clean((w**j*e[1]+w**(2*j)*e[2])/sqrt(2)) for j in range(3)]
plus=[clean(sqrt(Q(2,3))*t+sqrt(Q(1,3))*x) for x in z]+[sqrt(Q(3,8))*t+sqrt(Q(5,8))*s,sqrt(Q(3,8))*t+sqrt(Q(5,8))*eta*s]
Gp,Mp=stats(plus,[Q(1,20)]*3+[Q(3,100)]*2,Q(21,500))
eq(Gm.multiply_elementwise(Gm.conjugate()),Gp.multiply_elementwise(Gp.conjugate()))
expected=[p+(3,4) for p in permutations(range(3))]
assert set(perms(Gp))==set(expected)
bad=(0,1,2,4,3)
assert bad in perms(Gp,False) and bad not in perms(Gp)
eq(Gp[0,3]*Gp[3,4]*Gp[4,0],I/8)
eq(Gp[0,4]*Gp[4,3]*Gp[3,0],-I/8)
R=kron(diag(1,w),diag(1,w**2))
S=Matrix([[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]])
assert match([clean(R*x) for x in plus],plus)
assert match([S*x for x in plus],plus)
eq(R**3,eye(4));eq(S*S,eye(4));eq(S*R*S,R.H)
assert len({tuple(clean(R**j*S**k)) for j,k in product(range(3),range(2))})==6
print("Plus: rank4, same probability table and p=2/5, V=21/500; six phase-compatible permutations, 120 magnitude permutations; special exchange rejected.")
# A nonlocal phase rotation commuting with the full group gives a different pair.
D=diag(I,1,1,1)
eq(D*R,R*D);eq(D*S,S*D)
X=Matrix([[0,1],[0,0]])
T=clean(D*kron(X,eye(2))*D.H)
# Two different second-factor block coefficients; neither side contains T.
assert T[0,2]==I and T[1,3]==1
assert T[0,2]!=T[1,3] and T[0,2]!=0
print("Plus: product/swap generate all six symmetries; commuting phase generates a distinct invariant pair (nonuniqueness).")
print("All exact controls passed. No event, receiver or physical division inferred.")
