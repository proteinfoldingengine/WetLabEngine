"""Exact finite checks for the reciprocal comparison loop. Run with assertions enabled."""
import itertools as it
import sympy as s

assert __debug__
I = s.I
Q = s.Rational
kron = s.kronecker_product
X = s.Matrix([[0, 1], [1, 0]])
Y = s.Matrix([[0, -I], [I, 0]])
Z = s.diag(1, -1)
F = s.eye(4)
A = [X, Y, Z, -(2*X + 3*Y + 6*Z)/7]
D = kron(s.eye(2), Z)
sector = [(F + D)/2, (F - D)/2]
T = s.diag(1, 1, 1, -1)*kron(s.eye(2), (X + Z)/s.sqrt(2))
def eq(a, b):
    return all(s.simplify(x) == 0 for x in a-b)
def unit_between(u, p, q):
    return eq(u.H*u, q) and eq(u*u.H, p)
def score(u):
    return s.simplify(s.trace(u)*s.conjugate(s.trace(u)))
def gapcheck(u, p):
    return unit_between(u, p, p) and score(u) == 2
assert eq(T.H*T, F) and not eq(T*D, D*T)
for p,q in [(Q(3,4),Q(1,4)), (Q(1,2),Q(1,2))]:
    B = [kron(a,s.diag(p,-q)) for a in A]
    rho = [(F+b)/4 for b in B]
    S = [b*kron(s.eye(2),s.diag(1/p,1/q)) for b in B]
    P = [(F+x)/2 for x in S]
    for a in range(4):
        assert S[a] == kron(A[a],Z)
        assert P[a].rank() == 2 and P[a]**2 == P[a] == P[a].H
        assert set(rho[a].eigenvals()) == {(1+t)/4 for t in (p,-p,q,-q)}
    gram = {(a,b):s.simplify(s.trace(B[a]*B[b])/s.trace(B[a]**2))
            for a,b in it.product(range(4), repeat=2)}
    orders = list(it.permutations(range(4)))
    for order in orders:
        hubs = [a for a in order if all(gram[a,b] != 0 for b in order)]
        assert hubs == [3]
        assert sorted(gram[3,b] for b in order if b != 3) == [-Q(6,7),-Q(3,7),-Q(2,7)]
    V = {(a,b):P[a]*P[b]/s.sqrt((1+gram[a,b])/2) for a,b in gram}
    G = {(a,b):V[a,3]*V[3,b] for a,b in gram}
    for a,b in gram:
        assert unit_between(V[a,b], P[a], P[b]) and eq(V[a,b].H, V[b,a])
        assert unit_between(G[a,b], P[a], P[b]) and eq(G[a,b].H, G[b,a])
        left = (T*P[a]*T.H)*(T*P[b]*T.H)/s.sqrt((1+gram[a,b])/2)
        assert eq(left, T*V[a,b]*T.H)
        if a != b:
            n = A[a]+A[b]
            swap = kron(n,s.eye(2))/s.sqrt(2*(1+gram[a,b]))
            assert eq(swap*B[a]*swap.H, B[b]) and eq(swap*B[b]*swap.H, B[a])
            assert eq(swap*V[a,b]*swap.H, V[b,a])
    for a,b,c in it.permutations(range(4),3):
        assert eq(G[a,b]*G[b,c]*G[c,a], P[a])
    signs = list(it.product((1,-1),repeat=2)) if p>q else [(1,1),(-1,-1)]
    count = 0
    for a,b,c in it.permutations(range(3)):
        L = V[a,b]*V[b,c]*V[c,a]
        C = S[a]*S[b]*S[c]
        U = (F+C)/s.sqrt(2)
        assert eq(C.H,-C) and eq(C*C,-F) and eq(U.H*U,F)
        assert eq(L,P[a]*U) and gapcheck(L,P[a])
        assert eq(L+L.H,s.sqrt(2)*P[a]) and eq(L**2,C*P[a])
        assert score(U) == 8 and all(eq(U*r*U.H,r) and eq(F*r*F,r) for r in rho)
        assert eq(T*L*T.H,(T*V[a,b]*T.H)*(T*V[b,c]*T.H)*(T*V[c,a]*T.H))
        assert not gapcheck(P[a],P[a]) and not unit_between(2*V[a,b],P[a],P[b])
        for si,sj in signs:
            J = si*sector[0]+sj*sector[1]
            assert eq((J*V[a,b]).H,J*V[b,a])
            loop = (J*V[a,b])*(J*V[b,c])*(J*V[c,a])
            assert gapcheck(loop,P[a]) and eq(loop**2,L**2)
            count += 1
    if p>q:
        # Nonreciprocal phase cancels the indicated orientation only.
        z = (s.sqrt(6)+s.sqrt(2)-I*(s.sqrt(6)-s.sqrt(2)))/4
        K = z*sector[0]+s.conjugate(z)*sector[1]
        assert eq(K.H*K,F) and not eq((K*V[0,1]).H,K*V[1,0])
        assert eq(K**3*V[0,1]*V[1,2]*V[2,0],P[0])
        assert not eq(K**3*V[0,2]*V[2,1]*V[1,0],P[0])
    print('p,q',p,q,'orders',len(orders),'distinct directed edges',12,
          'leaf loops x allowed sign pairs',count,'flat hub triples',24)
print('PASS all exact identities, conjugation, stationarity and rejecting controls')
