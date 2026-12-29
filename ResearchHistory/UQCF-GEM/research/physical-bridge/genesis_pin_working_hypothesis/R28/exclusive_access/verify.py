"""Exact controls for the exclusive access companion. Run python3 -B verify.py."""
from itertools import combinations, product
from sympy import (I, Matrix, Rational as Q, diag, eye, kronecker_product as K,
                   prod, simplify, sqrt, zeros)

if not __debug__:
    raise RuntimeError("run with assertions")


def eq(m, n):
    assert (m-n).applyfunc(simplify).is_zero_matrix, (m,n)


def plus(m):
    return sum(k*v for k,v in m.eigenvals().items() if k>0)


def psd(m):
    assert m.is_hermitian and all(k>=0 for k in m.eigenvals())


def vec(m):
    return m.reshape(m.rows*m.cols,1)


def dim(items):
    return Matrix.hstack(*map(vec,items)).rank()


def ket(n,j):
    return eye(n)[:, j]


def outer(v):
    return v*v.H


def marginal(v, keep, n):
    other = [i for i in range(n) if i not in keep]
    m = zeros(2**len(keep),2**len(other))
    def index(bits,sites):
        return sum(bits[j]*2**i for i,j in enumerate(reversed(sites)))
    for t,bits in enumerate(product([0,1],repeat=n)):
        m[index(bits,keep),index(bits,other)] = v[t]
    return m*m.H


half=Q(1,2)
id2=eye(2)
X=Matrix([[0,1],[1,0]])
Y=Matrix([[0,-I],[I,0]])
Z=diag(1,-1)
sig=[(id2+3*Z/4+s*X/2)/2 for s in (1,-1)]
rho=[K(s,id2/2) for s in sig]
for r in rho:
    assert r.trace()==1 and r.is_positive_definite
for s in sig:
    assert s.det()==Q(3,64)
diff=rho[0]-rho[1]
assert diff.det()!=0 and plus(diff)==half
priors=[Q(1,4),Q(3,4)]
L=[p*sig[0]-(1-p)*sig[1] for p in priors]
P=[(id2+(4*X+k*3*Z)/5)/2 for k in (-1,1)]
for p,l,t in zip(priors,L,P):
    eq(t*t,t)
    eq(l*t,t*l)
    psd(l*t)
    psd(-l*(id2-t))
    assert l.det()!=0 and 1-p+(l*t).trace()==1-p+plus(l)==Q(13,16)
assert dim([id2,*P,P[0]*P[1]])==4
pauli=[id2,X,Y,Z]
M=[K(t,id2) for t in pauli]
N=[K(id2,t) for t in pauli]
assert all((n*diff).trace()==0 for n in N)
# Reconstruct the joint commutant by solving linear equations on 4 by 4 matrices.
columns=[]
for i in range(4):
    for j in range(4):
        unit=ket(4,i)*ket(4,j).T
        columns.append(Matrix.vstack(*(vec(unit*K(t,id2)-K(t,id2)*unit) for t in P)))
system=Matrix.hstack(*columns)
assert system.rank()==12
for n in N:
    eq(system*vec(n), zeros(32,1))
assert dim(N)==4
print("qubit pair: P success 13/16 twice, generated dimension 4, commutant dimension 4 and blind")

a,b=diag(3,1,2)/6,diag(1,3,2)/6
q1,q2=diag(1,0,0),diag(1,0,1)
assert all(half+((a-b)*p).trace()/2==Q(2,3) for p in [q1,q2])
assert dim([eye(3),q1,q2])==3
for p,t in [(Q(1,3),q1),(Q(2,3),q2)]:
    D=p*a-(1-p)*b
    assert D.det()!=0 and (D*t).trace()==plus(D)
assert plus(a-b)==Q(1,3)
print("central control: tied balanced optima intersect only in scalars, all-prior center success 2/3")

# General joint bound: check the dual majorant and an attaining joint readout.
H,K0=X/4,id2/4+3*Z/16
eq(L[0],H-K0)
eq(L[1],H+K0)
W=H+(65*id2+33*Z)/224
G={(0,0):outer(Matrix([4,-7]))/98,(1,1):outer(Matrix([4,7]))/98,
   (0,1):diag(Q(33,49),0),(1,0):zeros(2)}
eq(sum(G.values(),zeros(2)),id2)
for (u,v),g in G.items():
    psd(g)
    slack=W-u*L[0]-v*L[1]
    psd(slack)
    eq(slack*g,zeros(2))
for i in range(2):
    answer=sum((g for key,g in G.items() if key[i]),zeros(2))
    assert 1-priors[i]+(answer*L[i]).trace()==Q(177,224)
assert half+W.trace()/2==Q(177,224)==Q(13,16)-Q(5,224)
print("joint readout: dual and primal agree, each 177/224, loss 5/224")

# Two exact algebra rotations, compared with their unrotated counterpart.
swap=eye(4)[:,[0,2,1,3]]
for c,s in [(Q(4,5),Q(3,5)),(Q(99,101),Q(20,101))]:
    U=c*eye(4)+I*s*swap
    eq(U.H*U,eye(4))
    alt=[U*m*U.H for m in M]
    assert dim(M+alt)==7
    for r,z in zip(rho,sig):
        rotated=U.H*r*U
        compress=Matrix(2,2,lambda i,j:sum(rotated[2*i+k,2*j+k] for k in range(2)))
        eq(compress,c**2*z+s**2*id2/2)
print("partial swaps: both intersections scalar, marginal contraction exact")

# Same code isometry for all write angles, with different actions off code.
for m in [2,3]:
    n=2**m
    ghz=[(ket(n,0)+s*ket(n,n-1))/sqrt(2) for s in (1,-1)]
    eq(Matrix.hstack(*ghz).H*Matrix.hstack(*ghz),id2)
    for k in range(m):
        for keep in combinations(range(m),k):
            eq(marginal(ghz[0],keep,m),marginal(ghz[1],keep,m))
    J=K(Z,eye(n),Y)
    T=K(id2,*([X]*m),Y)
    enc=Matrix.hstack(*(K(ket(2,x),ghz[x],ket(2,0)) for x in (0,1)))
    eq(enc.H*enc,id2)
    for F in (J,T):
        eq(F,F.H)
        eq(F*F,eye(4*n))
    eq(J*enc,T*enc)
    out=(eye(4*n)-I*J)*enc/sqrt(2)
    for x in (0,1):
        eq(out[:,x],K(ket(2,x),ghz[x],Matrix([1,(-1)**x])/sqrt(2)))
    v=K(ket(2,0),ghz[1],ket(2,0))
    assert simplify((v.H*(eye(4*n)+I*J)*(eye(4*n)-I*T)*v)[0]/2)==0
    print("group",m,":",2**m-1,"proper subsets blind, same code action, orthogonal off-code outputs")

# Quantitative bypass check for two noisy correlated bits.
for e in [Q(1,10),Q(1,4),half]:
    x,y=diag(1-e,e,0,0),diag(0,0,e,1-e)
    assert plus(x-y)==1
    B0,B1=diag(1-e,e),diag(e,1-e)
    assert plus(B0-B1)==1-2*e
    assert plus(B0-diag(1,0))==plus(B1-diag(0,1))==e
print("bypass error: (1-D_B)/2 tight at 1/10, 1/4 and 1/2")

# Extra spectral control. Exhaust distinct diagonal qubit arrangements.
from itertools import permutations
for data,expected in [((3,2,-1,-4),Q(1,10)),((4,1,-1,-4),0)]:
    xs=[Q(j,10) for j in data]
    L0=sum(xs[:2])
    R0=sum(abs(xs[i]+xs[-1-i]) for i in range(2))/2
    assert R0==expected and sum(xs)==0 and L0<=1
    scores=[(abs(i+j),(abs(i+k)+abs(j+l))/2) for i,j,k,l in permutations(xs)]
    assert (L0,R0) in scores and max(d-b for d,b in scores)==L0-R0
print("qubit placements: 48 diagonal arrangements, residuals 1/10 and 0")
print("PASS. Exact finite controls only. No transmission or earlier cut inferred.")
