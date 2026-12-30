"""GC02 exact derivative and finite-ring certificate. Python 3, SymPy 1.14."""
from itertools import combinations
from sympy import Matrix, diag, eye, ones, zeros
if not __debug__:
    raise RuntimeError("Assertions must be enabled")

edges = list(combinations(range(5), 2))
B = (4*eye(5)-ones(5))/3
C = B.inv()
assert C == 3*(eye(5)-ones(5))/4
E = zeros(5)
for k,(i,j) in enumerate(edges):
    E[i,j] = E[j,i] = 2**k
X = -B*E*B
D = diag(*X.diagonal())
Y = X-(D*B+B*D)/2
slopes = [Y[i,j] for i,j in edges]
assert len(set(slopes)) == 10 and all(slopes)
print('Normalized B slopes', slopes)

P = 41
roots = [z for z in range(2,P) if pow(z,5,P)==1]
assert len(roots)==4
S = [s for s in range(P) if (15*s*(1-s)-2)%P==0]
assert len(S)==2
for s in S:
    A = [p for p in range(P) if (15*p*(s-p)-2)%P==0]
    assert len(A)==2
    for p in A:
        weights = [p,1-s,s-p]
        residues = []
        for z in roots:
            V = Matrix(3,5,lambda a,j: pow(z,int(a*j),P))
            W = Matrix(3,5,lambda a,j: (weights[a]*pow(z,-int(a*j),P))%P)
            G = W.T*V

            def term(i,j):
                # derivative of G_ij wrt V_ab with W held fixed
                return [W[a,i] if b==j else 0 for a in range(3) for b in range(5)]

            rows = [term(i,i) for i in range(5)]
            for i,j in edges:
                assert (3*G[i,j]*G[j,i]-1)%P==0
                rows.append([(a*G[j,i]+b*G[i,j])%P
                             for a,b in zip(term(i,j),term(j,i))])
            residues.append(Matrix(rows).det()%P)
        assert all(residues)
        print('s,p',s,p,'roots',roots,'determinants',residues)
print('PASS')
