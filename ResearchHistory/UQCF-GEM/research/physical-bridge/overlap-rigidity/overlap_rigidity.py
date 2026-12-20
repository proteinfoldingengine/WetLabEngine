"""Exact overlap rigidity census based on PR 417. Python 3 + SymPy."""
from sympy import Matrix, I, eye, zeros, Rational as Q, trace, simplify, symbols, factor, sqrt
from itertools import product,combinations
def projector(v):return (v*v.H/(v.H*v)[0]).applyfunc(simplify)
def comm(a,b):return a*b-b*a
vs=[Matrix([1,a,b]) for a,b in product([1,I,(3+4*I)/5],[I,-I])]
rs={j+1:projector(v).applyfunc(simplify) for j,v in enumerate(vs)}
pairs=list(combinations(rs,2))
p={(i,j):simplify(trace(rs[i]*rs[j])) for i,j in pairs}
assert all(0<x<1 for x in p.values())
print('All 15 individual edges admit nonzero common shifts.')
rigid=[]
for t in combinations(rs,3):
    x,y,z=[p[e] for e in combinations(t,2)]
    gap=1-x-y-z
    if gap>0 and gap**2>4*x*y*z:
        rigid.append(t)
        assert sorted([x,y,z])==[Q(1,9),Q(1,9),Q(5,9)]
        # Independently construct a positive Gram split on the three pairs.
        V=Matrix.hstack(*(vs[i-1] for i in t))/sqrt(3)
        assert V.det()!=0
        G=(V.H*V).applyfunc(simplify)
        K=Matrix(3,3,lambda i,j:1 if i==j else -sqrt(simplify(G[i,j]*G[j,i])))
        w=(K.inv()*Matrix.ones(3,1)).applyfunc(simplify)
        assert all(v>0 for v in w)
        parts=[]
        for i,j in combinations(range(3),2):
            M=zeros(3)
            M[i,j],M[j,i]=G[i,j],G[j,i]
            for k,l in [(i,j),(j,i)]:
                M[k,k]=simplify(-K[k,l]*w[l]/w[k]+1/(2*w[k]))
                assert M[k,k]>0
            assert simplify(M[i,i]*M[j,j]-M[i,j]*M[j,i])>0
            parts.append(M)
        assert (sum(parts,zeros(3))-G).applyfunc(simplify)==zeros(3)
    else:
        assert gap<0
print('Rigid triples',rigid)
assert len(rigid)==6
print('Two-edge overlaps: unique',3*len(rigid),'flexible',3*(20-len(rigid)))
def comps(edges):
    sets=[{i} for i in rs]
    for i,j in edges:
        a=next(s for s in sets if i in s)
        b=next(s for s in sets if j in s)
        if a!=b:
            a.update(b)
            sets.remove(b)
    return sorted(tuple(sorted(s)) for s in sets)
minimal=[]
for k in range(5):
    for edges in combinations(pairs,k):
        c=comps(edges)
        assert min(map(len,c))<=3
        if min(map(len,c))==3 and all(t in rigid for t in c):minimal.append(edges)
assert len(minimal)==9 and all(len(m)==4 for m in minimal)
print('Minimum fixing edges',len(minimal[0]),'minimal-size sets',len(minimal))
print('Unique partition',set(tuple(comps(m)) for m in minimal))
# Distinctness alone permits uniform contraction, preserving all zero/nonzero contrast tests.
alt={i:(r+eye(3)/3)/2 for i,r in rs.items()}
assert all(alt[i]!=rs[i] for i in rs)
assert all((alt[i]-alt[j]-(rs[i]-rs[j])/2).applyfunc(simplify)==zeros(3) for i,j in pairs)
print('PASS')
