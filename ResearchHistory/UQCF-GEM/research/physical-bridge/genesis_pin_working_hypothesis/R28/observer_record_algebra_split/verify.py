import sympy as s
from itertools import permutations
from collections import Counter
I=s.eye(3); K=s.kronecker_product; R=s.Rational
v=[s.Matrix(x) for x in [(1,0,0),(1,1,0),(0,1,1)]]
p=[a*a.T/(a.dot(a)) for a in v]
X=s.diag(1,-1,0); Y=s.Matrix([[0,1,0],[1,0,1],[0,1,0]])
B=[I/3+X/12,I/3+Y/12,I/3-(X+Y)/12]
rho=s.diag(*B)/3
F=[K(a,I)/3 for a in p]+[K(I,a)/3 for a in p]+[rho]
def vec(m):return m.reshape(m.rows*m.cols,1)
def rank(ms):return s.Matrix.hstack(*map(vec,ms)).rank()
def alg(g):
    bs=[s.eye(g[0].rows)]; i=0
    while i<len(bs):
        for a in g:
            b=bs[i]*a
            if rank(bs+[b])>len(bs):bs.append(b)
        i+=1
    return bs
def comps(ids,edges):
    rem=set(ids); out=[]
    while rem:
        c={rem.pop()}; new=c.copy()
        while new:
            n={j for i in new for j in rem if frozenset((i,j)) in edges}; rem-=n;c|=n;new=n
        out.append(frozenset(c))
    return frozenset(out)
def recover(ms):
    n=ms[0].rows; ids=[i for i,a in enumerate(ms) if a.rank()<n]; full=[i for i in range(len(ms)) if i not in ids];edges={frozenset((i,j)) for i in ids for j in ids if i<j and ms[i]*ms[j]!=ms[j]*ms[i]}; C=comps(ids,edges)
    if len(C)!=2 or len(full)!=1:return None
    a,b=[alg([ms[i] for i in c]) for c in C]
    if len(a)!=9 or len(b)!=9 or any(x*y!=y*x for x in a for y in b) or rank([x*y for x in a for y in b])!=81:return None
    return C,ids,edges,a,b
for a in F:
    assert a==a.T and a.trace()==1 and a.is_positive_semidefinite
q=recover(F);assert q is not None
C,ids,edges,A,Ba=q; assert C==frozenset((frozenset(range(3)),frozenset(range(3,6))))
# Exact graph permutation equivariance using already computed pairwise relations.
for perm in permutations(range(7)):
    idx={v:i for i,v in enumerate(perm)}
    ce=comps([idx[i] for i in ids],{frozenset(idx[i] for i in e) for e in edges})
    assert frozenset(frozenset(perm[i] for i in c) for c in ce)==C
# Recover conditional span from HS expansion in recovered commuting algebras.
def conditional(r,a,b):
    # factor basis product, solve for coefficients; its row/column spans
    P=s.Matrix.hstack(*[vec(x*y) for x in a for y in b]); coeff=P.inv()*vec(r); M=coeff.reshape(len(a),len(b))
    def comb(bs,cs):return sum((x*c for x,c in zip(bs,cs)),s.zeros(bs[0].rows))
    ca=alg([comb(a,M[:,j]) for j in range(M.cols)]);cb=alg([comb(b,M[i,:]) for i in range(M.rows)])
    return sorted([len(ca),len(cb)])
assert conditional(rho,A,Ba)==[3,9]
assert sum(B,s.zeros(3))==I and all(b.trace()==1 for b in B)
# Entangling rational rotation of |00>, |11>; sends product |00> to Schmidt rank 2.
U=s.eye(9);U[0,0]=U[4,4]=R(3,5);U[0,4]=-R(4,5);U[4,0]=R(4,5);assert U*U.T==s.eye(9)
G=[U*a*U.T for a in F];q2=recover(G);assert q2[0]==C
assert conditional(G[-1],q2[3],q2[4])==[3,9]
assert recover([a for i,a in enumerate(F) if i!=1]) is None
assert recover([rho]) is None
assert all(s.eye(9)*a*s.eye(9)==a for a in F+G)
print('7 positive trace-one records; ranks:',[a.rank() for a in F]);print('components:',sorted(sorted(c) for c in C),'edges:',sorted(sorted(e) for e in edges));print('factor dimensions 9,9; product span 81; conditional dimensions 3,9; both marginals I/3');print('5040 graph orderings; rational entangling conjugation: PASS; delete bridge and full-rank-only: REJECT; identity: PASS')
