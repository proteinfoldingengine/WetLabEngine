"""Exact source-specific access-cut tests, Python 3.12 / SymPy 1.14; no draws."""
from itertools import product, permutations
from collections import Counter
import sympy as s
from sympy import Matrix, eye, zeros, I, Rational as Q, sqrt, kronecker_product as kron
assert __debug__
def simp(a): return a.applyfunc(s.simplify)
def eq(a,b):
    assert simp(a-b)==zeros(*a.shape), (a,b)
def p(v): return v*v.H/(v.H*v)[0]
def gram(v): return simp(v.H*v)
z,x,u=[eye(3)[:,i] for i in range(3)]
P0,P1,P2=[eye(3)-p(v) for v in (z,z+x,z+x+u)]
K=[eye(3)-P0,(eye(3)-P1)*P0,(eye(3)-P2)*P1*P0,
   (eye(3)-P0)*P2*P1*P0,P0*P2*P1*P0]
eq(sum((k.H*k for k in K),zeros(3)),eye(3))
eq(K[0],p(z))
for k in K[1:]: eq(k*z,zeros(3,1))
L=[k[:,1:] for k in K[1:]]
R=[l[0,:] for l in L]
eq(Matrix.vstack(*R),Matrix([[Q(1,2),0],[0,Q(1,3)],[-Q(1,2),-Q(1,3)],[0,0]]))
assert [l.rank() for l in L]==[1,1,1,2]
assert L[3][1:,:].det()==Q(1,3)
for j in range(3):
    assert L[j].nullspace()==R[j].nullspace()
for i in range(3):
    for j in range(i+1,3): assert Matrix.vstack(R[i],R[j]).rank()==2
def matrices(c):
    w=[s.simplify(a*s.conjugate(a)) for a in c]
    return tuple(simp(sum((t*gram(v) for t,v in zip(w,A)),zeros(2))) for A in (R,L))
# Direct construction: independently build output from physical unit vectors.
# Environment coordinates 0..4; basis order F,C,E.
def dilation(c,ks=K):
    e=eye(5)
    es=[e[:,0]]+[a*e[:,0]+sqrt(1-a*s.conjugate(a))*e[:,j+1] for j,a in enumerate(c)]
    for a in es: eq(gram(a),eye(1))
    V=Matrix.vstack(*(kron(k,a) for k,a in zip(ks,es)))
    eq(gram(V),eye(3))
    return V
def partial(A,keep):
    dims=(5,3,5); ks=[i for i in range(3) if i in keep]; ds=[i for i in range(3) if i not in keep]
    kept=list(product(*(range(dims[i]) for i in ks)))
    dropped=list(product(*(range(dims[i]) for i in ds)))
    def idx(k,d):
        j=[0,0,0]
        for i,v in zip(ks,k): j[i]=v
        for i,v in zip(ds,d): j[i]=v
        return 15*j[0]+5*j[1]+j[2]
    return Matrix(len(kept),len(kept),lambda a,b:s.simplify(sum(A[idx(kept[a],d),idx(kept[b],d)] for d in dropped)))
def d2(A):
    # For a Hermitian traceless rank<=2 contrast, half trace norm squared=Tr(A^2)/2.
    eq(A,A.H); assert s.simplify(s.trace(A))==0 and A.rank(iszerofunc=lambda t:s.simplify(t)==0)<=2
    return s.simplify(s.trace(A*A)/2)
def eqnum(a,b): assert s.simplify(a-b)==0,(a,b)
directions=[Matrix([1,0])/4,Matrix([I,0])/4,Matrix([0,1])/4,Matrix([0,I])/4,Matrix([1+I,2-I])/10]
def check(c,allcuts=False):
    V=dilation(c); GF,GFC=matrices(c)
    for beta in directions:
        b=Matrix([0,*beta]); B=b*z.H+z*b.H
        # Distinct normalized positive states, not a formal unphysical contrast.
        rho=eye(3)/3+B/2; sigma=eye(3)/3-B/2
        assert all(t.is_positive for t in rho.eigenvals()) and all(t.is_positive for t in sigma.eigenvals())
        A=simp(V*rho*V.H-V*sigma*V.H)
        eqnum(d2(A),gram(beta)[0])
        FC=partial(A,(0,1)); F=partial(A,(0,))
        eqnum(d2(F), (beta.H*GF*beta)[0])
        eqnum(d2(FC),(beta.H*GFC*beta)[0])
        # Completely insensitive separate old and environment, also CE jointly.
        eq(partial(A,(1,)),zeros(3))
        eq(partial(A,(2,)),zeros(5))
        if allcuts:
            eq(partial(A,(1,2)),zeros(15))
            FE=partial(A,(0,2))
            eqnum(d2(FE),(beta.H*matrices([1]*4)[0]*beta)[0])
    return GF,GFC
counts=Counter()
for c in product((0,1),repeat=4):
    g,h=check(c,allcuts=c in [(0,0,0,0),(0,0,0,1),(1,1,1,1)])
    m=sum(c[:3]); expectedF=min(2,m); expectedFC=2 if c[3] else expectedF
    assert (g.rank(),h.rank())==(expectedF,expectedFC)
    counts[(g.rank(),h.rank())]+=1
assert counts==Counter({(2,2):8,(1,1):3,(1,2):3,(0,0):1,(0,2):1})
g,h=check((Q(1,2),I*Q(2,3),-Q(3,5),I*Q(4,5)),allcuts=True)
assert h.rank()==g.rank()==2
for c in product((0,1),repeat=4):
    g,h=matrices(c)
    # Transporting the named active legs and their overlaps changes no metric.
    for pi in permutations(range(4)):
        w=[c[j] for j in pi]
        gp=sum((w_i*gram(R[j]) for w_i,j in zip(w,pi)),zeros(2))
        hp=sum((w_i*gram(L[j]) for w_i,j in zip(w,pi)),zeros(2))
        eq(g,gp);eq(h,hp)
g,h=matrices((0,0,0,1))
eq(g,zeros(2))
assert h.eigenvals()=={(29-sqrt(265))/72:1,(29+sqrt(265))/72:1}
g,h=matrices([1]*4); eq(h,eye(2))
assert g.eigenvals()=={(13-sqrt(61))/36:1,(13+sqrt(61))/36:1}
# Independent active-coordinate unitary, including imaginary phase.
U=eye(2)[:,[1,0]]*s.diag(I,1)
for c in [(1,0,0,1),(1,1,0,0),(Q(1,2),I*Q(2,3),0,1)]:
    g,h=matrices(c); weights=[a*s.conjugate(a) for a in c]
    for A,G in ((R,g),(L,h)):
        eq(sum((w*gram(a*U) for w,a in zip(weights,A)),zeros(2)),U.H*G*U)
# Malformed provenance: remove closure contribution / substitute a distinct leg.
# Both invalidate completeness, rather than allowing a false rank certificate.
assert sum((k.H*k for k in K[:-1]),zeros(3))!=eye(3)
ks=K[:];ks[4]=ks[1]
assert sum((k.H*k for k in ks),zeros(3))!=eye(3)
# Direct check that a phase change affects cross entries but not norm:
V=dilation((0,0,0,I)); W=dilation((0,0,0,1))
B=(x*z.H+z*x.H)/4
a=partial(simp(V*B*V.H),(0,1));b=partial(simp(W*B*W.H),(0,1))
assert a!=b;eqnum(d2(a),d2(b))
# Stationary identity, fixed auxiliary: complement always zero.
J=kron(eye(1),eye(3));eq(J*B*J.H,B);eqnum(s.trace(B),0)
print("PR365 partial-flag access: 16 binary coherence subsets; exact cuts and valid state pairs")
print("joint (flag only, flag+carrier) complex ranks:", sorted(counts.items()))
print("single anchor-to-survival coherence: flag=0, joint min/max squared =", (29-sqrt(265))/72, (29+sqrt(265))/72)
print("full coherence: joint fraction=1; record squared bounds =", (13-sqrt(61))/36,(13+sqrt(61))/36)
print("complex fractional overlaps, all 24 leg permutations, coordinate covariance, malformed leg controls PASS")
print("carrier and further record silent; copied-flag, FE, CE, identity and phase-sign controls PASS")
