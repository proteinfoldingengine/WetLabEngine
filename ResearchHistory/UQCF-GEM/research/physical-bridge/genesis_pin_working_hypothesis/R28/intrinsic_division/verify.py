"""Exact finite checks for the symmetry criterion. Python 3 with SymPy."""
from itertools import combinations, permutations, product
from sympy import (Matrix, Rational as Q, I, expand, eye, diag, sqrt, zeros,
                   kronecker_product as kron, trace)

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def clean(x):
    return x.applyfunc(expand) if hasattr(x, 'rows') else expand(x)


def eq(x,y):
    z = clean(x-y)
    assert z == (zeros(*z.shape) if hasattr(z,'rows') else 0), z


def pr(v):
    return clean(v*v.H)


def marginal(A,side):
    def term(i,j,k):
        return A[2*i+k,2*j+k] if side==0 else A[2*k+i,2*k+j]
    return clean(Matrix(2,2,lambda i,j:sum(term(i,j,k) for k in (0,1))))


def gap2(T):
    # Squared half trace norm of a traceless Hermitian 2 by 2 matrix.
    eq(T,T.H)
    eq(trace(T),0)
    return clean(trace(T*T)/2)


def center(rays,expected_p,expected_v):
    states = [pr(v) for v in rays]
    M = clean(sum(states,zeros(4))/len(states))
    eq(M.rank(),4)
    eq(trace(M*M),expected_p)
    eq(trace(M**3)-expected_p**2,expected_v)
    for P in states:
        eq(trace(P),1)
        eq(trace(P*M),expected_p)  # first variation certifies the minimum
    return states,M


def respects(U,states):
    eq(U.H*U,eye(4))
    keys = {tuple(P) for P in states}
    assert len(keys)==len(states)
    return {tuple(clean(U*P*U.H)) for P in states} == keys


w = (-1+I*sqrt(3))/2
R = diag(1,w)
H = Matrix([[1,sqrt(2)],[sqrt(2),-1]])/sqrt(3)
frames = [eye(2)]+[clean(R**i*H) for i in range(3)]
S = clean(H*R*H.H)


def generator_check():
    for U in (R,S):
        eq(U**3,eye(2))
        eq(U.H*U,eye(2))
        eq(trace(U),1+w)
        eq(U.det(),w)
    eq(Matrix.hstack(*[A.reshape(4,1) for A in (eye(2),R,S,clean(R*S))]).rank(),4)
    for a,b in product(range(3),repeat=2):
        values = {0,a,b,(a+b)%3}
        assert (len(values)==2) == ((a==0) != (b==0))
    for a,b in combinations(frames,2):
        eq(trace(pr(a[:,0])*pr(b[:,0])),Q(1,3))
    print("Two order-three generators span M2 with I and their product. All nine ratio cases passed.")


def twelve(paired):
    c,d = sqrt(3)/2,Q(1,2)
    q0,q1 = eye(2)[:,0],eye(2)[:,1]
    rays,partners = [],[]
    for V in frames:
        A = kron(V[:,0],q0)
        B = kron(V[:,int(paired)],q1)
        for k in range(3):
            rays.append(clean(c*A+d*w**k*B))
            partners.append(clean(d*A-c*w**k*B))
    states,M = center(rays,Q(5,16),Q(3,256))
    eq(M,kron(eye(2),diag(Q(3,8),Q(1,8))))
    for U in (kron(R,eye(2)),kron(S,eye(2)),kron(eye(2),R)):
        assert respects(U,states)
    labels = [set(),set()]
    C = 8*(M-eye(4)/4)
    eq(C,kron(eye(2),diag(1,-1)))
    for v,t,P in zip(rays,partners,states):
        delta = clean((M-Q(5,16)*eye(4))*v)
        eq(delta,sqrt(3)*t/16)
        eq((v.H*t)[0],0)
        eq(trace(pr(t)),1)
        X = clean(pr((v+t)/sqrt(2))-pr((v-t)/sqrt(2)))
        eq(P*M+M*P-2*P*M*P,sqrt(3)*X/16)
        eq(trace(C*X)/2,sqrt(3)/2)
        for side in (0,1):
            labels[side].add(tuple(marginal(P,side)))
            target = Q(3,4) if paired else side
            eq(gap2(marginal(X,side)),target)
    counts = tuple(map(len,labels))
    assert counts == ((4,1) if paired else (4,3))
    # Contrast with a different coordinate cut, preserving the Gram matrix.
    CZ = diag(1,1,1,-1)
    old = Matrix.hstack(*rays)
    eq((CZ*old).H*(CZ*old),old.H*old)
    # Conjugating an A generator leaves the local algebra sum.
    W = CZ*kron(S,eye(2))*CZ
    joint = clean(W-kron(eye(2),marginal(W,1))/2
                  -kron(marginal(W,0),eye(2))/2+trace(W)*eye(4)/4)
    assert joint != zeros(4)
    print(("Orthogonal partners" if paired else "Equal partners")+
          ": p=5/16, V=3/256. Distinct original marginals",counts,
          "X distances",("(sqrt(3)/2,sqrt(3)/2)" if paired else "(0,1)"))


def obstruction():
    e = [eye(4)[:,j] for j in range(4)]
    rays = [clean((e[0]+w**i*e[1])/sqrt(2)) for i in range(3)]
    rays += [(e[0]+e[i])/sqrt(2) for i in (2,3)]
    states,M = center(rays,Q(2,5),Q(3,100))
    for a,b in combinations(states,2):
        eq(trace(a*b),Q(1,4))
    for P,v in zip(states,[Q(1,50)]*3+[Q(9,200)]*2):
        eq(trace(P*M*M)-Q(2,5)**2,v)
    U = diag(1,w,1,1)
    assert respects(U,states)
    eq(U**3,eye(4))
    eq((U-eye(4)).rank(),1)
    print("Five rays: ten pair overlaps 1/4, V=3/100, all v_i positive. Multiplicities 3+1.")


def ambiguity():
    G = eye(4)
    for k,(i,j) in enumerate(combinations(range(4),2),1):
        G[i,j]=G[j,i]=Q(k,20)
    for i in range(4):
        assert sum(G[i,j] for j in range(4) if i!=j)<1
    sym = [p for p in permutations(range(4)) if G.extract(p,p)==G]
    assert sym==[(0,1,2,3)]
    print("Four rays: strictly positive Gram, only identity of 24 permutations preserves it.")


if __name__=='__main__':
    generator_check()
    twelve(False)
    twelve(True)
    obstruction()
    ambiguity()
    print("All exact checks passed.")
