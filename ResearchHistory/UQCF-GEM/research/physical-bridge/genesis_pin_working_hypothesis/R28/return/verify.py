"""Exact finite checks, Python 3 and SymPy. See README for the channel proof."""
from itertools import product, combinations, permutations
from collections import Counter
from sympy import Matrix, I, diag, sqrt, eye
X = diag(8,sqrt(3),sqrt(5))*Matrix([[1]*4,[1,1,I,I],[I,-I,I,-I]])/sqrt(72)
G = (X.H*X).expand()
J = tuple(range(4))
assert all(X[:,p].det().expand()!=0 for p in combinations(J,3))
assert X*Matrix([1,-1,-1,1])==Matrix.zeros(3,1)
assert all(G[i,j]!=0 for i,j in product(J,repeat=2))
def pair(p):
    return all((abs(G[i,j])**2-abs(G[p[i],p[j]])**2).expand()==0 for i,j in combinations(J,2))
def tri(p):
    def t(i,j,k): return (G[i,j]*G[j,k]*G[k,i]).expand()
    return all(t(i,j,k)==t(p[i],p[j],p[k]) for i,j,k in combinations(J,3))
P = [p for p in permutations(J) if pair(p)]
U = [p for p in P if tri(p)]
S = diag(1,1,-1)
assert U==[J,(1,0,3,2)] and len(P)==4
assert S*X==X[:,U[1]]
counts=Counter()
for p in product(J,repeat=4):
    r=len(set(p))
    if r in (2,3):
        assert X[:,sorted(set(p))].rank()==r
        assert all(X[:,[i for i in J if p[i]==v]].rank()==p.count(v) for v in set(p))
        counts['partial collapse excluded']+=1
    elif r==1:
        assert S*X[:,p[0]]!=X[:,p[0]] and U[1][p[0]]!=p[0]
        counts['reset']+=1
    elif p in U: counts['unitary']+=1
    else: counts['other permutations excluded']+=1
assert sorted(counts.values())==[2,4,22,228]
assert all(S*X[:,i]==X[:,U[1][i]] for i in J)
Z=diag(1,-1,1)
assert all(abs((X[:,j].H*Z*X[:,i])[0])**2!=1 for i,j in product(J,repeat=2))
assert (Z*X).H*(Z*X)==X.H*X
print("Pair tests:",P)
print("Pair and triangle tests:",U)
print("256 assignments:",dict(counts))
print("Symmetry-respecting exact returns: identity and sign flip")
print("Control: Gram preserved, all four rays outside the set")
