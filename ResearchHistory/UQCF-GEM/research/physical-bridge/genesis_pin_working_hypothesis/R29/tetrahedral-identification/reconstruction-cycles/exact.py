"""Exact checks of reconstruction, calibrated controls and decision examples."""
from itertools import combinations, permutations, product
import sympy as sp

Q = sp.Rational
I, Z = sp.eye(3), sp.zeros(3)
L = range(4)
S = [sp.Matrix(t) for t in product((1,-1), repeat=3) if sp.prod(t)==1]
N = [s*s.T/3 for s in S]
P = [I-n for n in N]
E = [3*p/8 for p in P]
F = [I/2-e for e in E]
z, x = sp.symbols('z x', nonzero=True)

def M(s,u=1):
    a,b,c = s
    return sp.Matrix([[0,c*u,b/u],[c/u,0,a*u],[b*u,a/u,0]])

def G(u):
    return [I/4-M(s,u)/8 for s in S]

def comm(a,b):
    return a*b-b*a

def face(g,j,k,m):
    return comm(g[j]-g[k],g[j]-g[m])

def zero(A):
    assert all(sp.cancel(q)==0 for q in A)

def squares(g):
    oriented = [(-1)**i*face(g,*[j for j in L if j!=i]) for i in L]
    zero(sum(oriented,Z))
    return [-a*a for a in oriented]  # Hermitian input, anti-Hermitian brackets

assert G(sp.Integer(1))==E and G(sp.Integer(-1))==F and E!=F
g = G(z)
zero(sum(g,Z)-I)
for i,j,k,m in permutations(L):
    T = face(g,j,k,m)
    zero(-32*T*T-G(z**4)[i])
    assert face(F,j,k,m)==face(E,j,k,m)
    assert -32*face(F,j,k,m)**2==E[i]
zero(sum(squares(g),Z)-I/32)
for i in L:
    assert sp.cancel(g[i].det()-(2-z**3-z**-3)/512)==0
    assert sp.trace(g[i])==Q(3,4)
    assert sp.cancel((g[i].T*g[i]).trace()-Q(9,32)-3*(z-1/z)**2/64)==0
    for j in L:
        assert sp.cancel((g[i]*g[j]).trace()-(9 if i==j else 5)*Q(1,32))==0
        if i!=j:
            assert sp.cancel((x*I-g[i]+g[j]).det()-x*(x*x-Q(1,8)))==0
print("Laurent identities: 24 face orders, normalization, traces, determinants, transpose pairing, difference spectra passed")

def cycle(modulus,period):
    powers = [pow(4,t,modulus) for t in range(period)]
    assert powers[-1]*4%modulus==1 and len(set(powers))==period
    # Equality of cosines iff exponents agree up to sign.
    cls = {min(3*j%modulus,-3*j%modulus) for j in powers}
    assert 0 not in cls and len(cls)==period
    return powers

assert cycle(7,3)==[1,4,2]
for n in range(3,33):
    cycle(4**n-1,n)
assert pow(4,1,8)==4 and pow(4,2,8)==0
print("Exact phase periods: seventh root 1 -> 4 -> 2 -> 1, inequivalent full-rank cycles n=3..32, eighth-root preimage of F passed")

bad = [I/4+M(sp.diag(1,1,2)*s)/16 for s in S]
assert sum(bad,Z)==I and all(t.is_positive_definite for t in bad)
assert all(t.rank()==2 for t in squares(bad))
assert sum(squares(bad),Z)==Q(64,16**4)*sp.diag(5,5,8)
def branch(mode,i,Y):
    return 3*P[i]*Y*P[i]/8 if mode==0 else Y/8+3*N[i]*Y*N[i]/8

def phi(Y, mode=0):
    return sum((branch(mode,i,Y) for i in L),Z)
for h in range(9):
    Y=sp.zeros(3)
    Y[h]=1
    assert phi(Y)==phi(Y,1)
    Y=(Y+Y.T)/2
    if h%4:
        assert phi(Y)==5*Y/6
        assert sum((comm(p,comm(p,Y)) for p in P),Z)==8*Y/9
        assert sum((comm(n,comm(n,Y)) for n in N),Z)==8*Y/9
    else:
        assert phi(Y-I/3)==(Y-I/3)/2
a,b=sp.symbols('a b',real=True)
assert sp.expand(2*(a**4+b**4+(a+b)**4)-(a*a+b*b+(a+b)**2)**2)==0
for h in range(1,5):
    for i,j in product(L,repeat=2):
        pairs=[]
        for B in (E,F):
            Y=B[i]
            for _ in range(h-1):
                Y=phi(Y)
            pairs.append((B[j].T*Y).trace()/3)
        assert pairs[0]==pairs[1]==Q(1,16)+(Q(1,32) if i==j else -Q(1,96))*Q(5,6)**(h-1)
for mode in (0,1):
    two=0
    for w in product(L,repeat=3):
        if len(set(w))==2:
            Y=I/3
            for i in w:
                Y=branch(mode,i,Y)
            two+=Y.trace()
    assert two==[Q(131,192),Q(113,192)][mode]
    print("Exactly two labels among three, model",("E","F")[mode],two)
print("Anisotropic rejection, channel, signed contrast recovery, traceless fourth moment and all pairs at separations 1..4 passed")

def score(B,states):
    return sum(max((g*t).trace() for t in states) for g in B)/len(states)

def line(i,j):
    v=S[i].cross(S[j])
    return v*v.T/v.dot(v)

for i in L:
    others=[j for j in L if j!=i]
    T=[line(i,j) for j in others]
    assert [score(B,T) for B in (E,F)]==[Q(1,2),Q(5,12)]
    assert [score(B,[N[j] for j in others]) for B in (E,F)]==[Q(4,9),Q(5,9)]
    for t in combinations(T,2):
        assert score(E,t)==score(F,t)
# Root triples for the l1 isometry argument, taking the fourth index as base.
roots=[(i,j) for i in L for j in L if i!=j]
def root(pair):
    return sp.eye(4)[:,pair[0]]-sp.eye(4)[:,pair[1]]
vs=list(map(root,roots))
good=[t for t in permutations(roots,3) if all(root(i)-root(j) in vs for i,j in combinations(t,2))]
assert len(good)==48 and all(any(len(set(h))==1 for h in zip(*t)) for t in good)
print("Binary controls, four intersection triples, four normal triples and all 48 allowed ordered root triples passed")

# Post-scope sharpening. Check the full commutator expansion over 18 real
# indeterminates without assuming the Gram relation or the kernel condition.
A=sp.Matrix(3,3,sp.symbols('a:9', real=True))
D=sp.Matrix(3,3,sp.symbols('d:9', real=True))
def skew(v):
    a,b,c=v
    return sp.Matrix([[0,-c,b],[c,0,-a],[-b,a,0]])

def H(v):
    return M(v)+sp.diag(*(D*v))+sp.I*skew(A*v)

def rowmat(seq):
    return sp.Matrix.vstack(*seq)

u=rowmat([D.row((j+2)%3)-D.row((j+1)%3) for j in range(3)])
V=rowmat([u.row(j).cross(I.row(j)) for j in range(3)])
W=rowmat([u.row(j).cross(A.row(j)) for j in range(3)])
B=A.cofactor_matrix()
Y=A.T-A.trace()*I+W
T=[comm(H(I[:,(j+1)%3]),H(I[:,(j+2)%3])) for j in range(3)]
for j in range(3):
    diag=sp.diag(*T[j].diagonal())
    assert all(sp.expand(k)==0 for k in T[j]-diag-skew((I+V-B)[:,j])-sp.I*M(Y[:,j]))
    assert all(sp.expand(k+sp.conjugate(k))==0 for k in T[j].diagonal())
# Cross products of opposite-face contrasts equal +/-4 times the omitted sign.
for i,j,l,m in permutations(L):
    a,b=S[j]-S[l],S[j]-S[m]
    assert a.cross(b) in [4*S[i],-4*S[i]]
assert sum((v*v.T for v in S),Z)==4*I
# Common kernel set to e3 in the projected norm calculation only.
R=A.copy()
R[:,2]=sp.zeros(3,1)
Q0=sp.diag(1,1,0)
def norm2(X):
    return sum(t**2 for t in X)
assert sp.expand(norm2((R.T-R.trace()*I)*Q0)-norm2(Q0*R))==0
assert R.cofactor_matrix().trace()==R[:2,:2].det()
for sign in [-1,1]:
    a,b,c,d=list(R[:2,:2])
    assert sp.expand(norm2(Q0*R)-2*sign*R.cofactor_matrix().trace()-(a-sign*d)**2-(b+sign*c)**2)==0
print("Sharp trace result: full 18-variable cyclic expansion, face coefficients, projected norm and determinant inequalities passed")

# A physical control with the same channel and pair calibration but a strict excess.
basis=[I]+[M(I[:,j]) for j in range(3)]
R0=sp.Matrix([[16,5,5,5],[5,4,2,2],[5,2,4,2],[5,2,2,4]])
Delta=sp.zeros(4)
Delta[1:3,1:3]=sp.Matrix([[1,sp.I],[-sp.I,-1]])
def coeff(s):
    J=sp.diag(1,*s)
    return (J*R0*J+s[2]*Delta)/96
def act(s,Y):
    R=coeff(s)
    return sum((R[i,j]*basis[i]*Y*basis[j] for i,j in product(L,repeat=2)),Z).applyfunc(sp.expand)
for s in S:
    assert coeff(s).is_hermitian
    assert all(coeff(s)[:k,:k].det().expand()>0 for k in range(1,5))
for a in range(9):
    Y=sp.zeros(3)
    Y[a]=1
    assert sum((act(s,Y) for s in S),Z)==phi(Y)
T0=sp.diag(-1,1,0)+sp.I*skew(I[:,2])
G0=[act(s,I) for s in S]
assert G0==[f+s[2]*T0/96 for f,s in zip(F,S)]
assert phi(T0)==T0/2
for i,j in product(L,repeat=2):
    X=G0[i]
    for h in range(1,4):
        assert sp.expand(act(S[j],X).trace()/3)==Q(1,16)+(Q(1,32) if i==j else -Q(1,96))*Q(5,6)**(h-1)
        X=phi(X)
K0=sum(squares(G0),Z).applyfunc(sp.expand)
assert K0.trace()>Q(3,32) and K0!=I*K0.trace()/3
print("Strict physical control: positive coefficient matrices, channel and pairs passed. Total trace",K0.trace(),"excess",K0.trace()-Q(3,32))
