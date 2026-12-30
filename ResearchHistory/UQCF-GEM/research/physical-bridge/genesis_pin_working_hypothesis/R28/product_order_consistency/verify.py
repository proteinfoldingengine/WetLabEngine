from itertools import combinations, permutations, product
import sympy as s
I=s.I
X=s.Matrix([[0,1],[1,0]])
Y=s.Matrix([[0,-I],[I,0]])
Z=s.diag(1,-1)
E=s.eye(4)
V=[X,Y,Z,-(2*X+3*Y+6*Z)/7]
S=[s.diag(v,-v) for v in V]
K=s.kronecker_product(X,Y)
T=lambda a: K*a.T*K.H
pairs=list(combinations(range(4),2))
C=[(S[a]*S[b]-S[b]*S[a])/(2*I) for a,b in pairs]
G=s.Matrix(6,6,lambda a,b:s.trace(C[a]*C[b]))
def admissible(g):
    return [e for e in product((-1,1),repeat=g.rows) if s.diag(*e)*g*s.diag(*e)==g]
A=admissible(G)
assert A==[(-1,)*6,(1,)*6]
assert admissible(G.extract([0,1,3],[0,1,3]))==list(product((-1,1),repeat=3))
assert all(G[i,j]==0 for i,(a,b) in enumerate(pairs) for j,(c,d) in enumerate(pairs) if len({a,b,c,d})==4)
# C_xy C_yz = -i C_xz, using xz rather than zx.
assert C[0]*C[3]==-I*C[1]
assert [e for e in A if e[0]*e[3]*C[0]*C[3]==-I*e[1]*C[1]]==[(1,)*6]
print('Six commutator signs: 64 candidates, 2 Gram-compatible, 1 with native triple identity; leaf-only Gram: 8; disjoint pairs: zero.')
U=s.Matrix([[1,0,1,0],[0,1,0,1],[1,0,-1,0],[0,1,0,-1]])/s.sqrt(2)
for perm in permutations(range(4)):
    W=[U*S[j]*U.H for j in perm]
    R=[(W[a]*W[b]-W[b]*W[a])/(2*I) for a,b in pairs]
    g=s.Matrix(6,6,lambda a,b:s.trace(R[a]*R[b]))
    assert admissible(g)==A
print('24 relabelings plus non-sector-preserving unitary: same two Gram assignments.')
def word(m,w):
    a=E
    for j in w:a=(a*m[j]).applyfunc(s.expand)
    return a
for p,q in [(s.Rational(1,2),s.Rational(1,2)),(s.Rational(3,4),s.Rational(1,4))]:
    B=[s.diag(p*v,-q*v) for v in V]
    n=[0]*5
    for k in range(1,5):
        for w in product(range(4),repeat=k):
            a,b=word(B,w),word(B,w[::-1])
            if p==q:assert (T(a)-b).applyfunc(s.expand)==s.zeros(4)
            n[k]+=int(s.expand(s.trace(a)-s.trace(b))!=0)
    assert n[1:]==([0,0,0,0] if p==q else [0,0,24,0])
    assert s.trace(B[0]*B[1]*B[2])==2*I*(p**3-q**3)
    assert all(E*b*E==b for b in B)
    print(f'p={p},q={q}: trace-reversal mismatches by lengths 1..4 = {n[1:]}')
assert all((T(c)+c).applyfunc(s.expand)==s.zeros(4) for c in C)
assert T(C[0]*C[3])==T(C[3])*T(C[0])==-I*T(C[1])
assert T(C[0])*T(C[3])!=T(C[0]*C[3])
assert T(K)==-K and T(T(C[0]))==C[0]
print('Coherent opposite multiplication retains triple identity; fixed native multiplication rejects global sign flip. Identity fixes every input and word.')
