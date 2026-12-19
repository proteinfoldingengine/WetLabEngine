"""Static support restriction. Exact arithmetic, Python 3 + SymPy."""
from sympy import Matrix, diag, eye, zeros, Rational as Q, trace
from itertools import combinations

def algebra(gens):
    n=gens[0].rows
    basis=[eye(n)]
    for b in basis:
        for g in gens:
            c=b*g
            if Matrix.hstack(*(t.reshape(n*n,1) for t in basis+[c])).rank()>len(basis):
                basis.append(c)
    return basis
def common(rs):
    n=rs[0].rows
    ks=[v for r in rs for v in r.nullspace()]
    return n-Matrix.hstack(*ks).rank() if ks else n
def patterns(rs):
    n=rs[0].rows
    rank=lambda S:sum((rs[j] for j in S),zeros(n)).rank()
    labels=set(range(len(rs)))
    return sorted(tuple(i+1 for i in sorted(labels-set(S))) for k in range(len(rs))
                  for S in combinations(labels,k) if all(rank((*S,i))>rank(S) for i in labels-set(S)))
def rho(t,c):
    v=Matrix([1,t,0])
    u=Matrix([1,0,c])
    return (u*u.T/c+(6-c-1/c)*v*v.T/(1+t*t))/6
rs=[rho(Q(t),Q(c)) for t,c in [(1,1),(2,2),(-1,3)]]
assert all(r.is_positive_semidefinite and r.rank()==2 and trace(r)==1 for r in rs)
ds=[r-rs[0] for r in rs[1:]]
assert ds[0]*ds[1]!=ds[1]*ds[0]
A=algebra(ds)
assert len(A)==5 and len(algebra(rs))==9
P=diag(1,1,0)
Q3=eye(3)-P
assert all(P*a==a*P for a in A)
ss=[P*r*P+Q3*r*Q3 for r in rs]
assert all(s.is_positive_definite and s.trace()==1 for s in ss)
assert all(trace((r-s)*a)==0 for r,s in zip(rs,ss) for a in A)
assert all(rs[i]-rs[j]==ss[i]-ss[j] for i,j in combinations(range(3),2))
assert common(rs)==0 and common(ss)==3
assert patterns(rs)==[(1,2),(1,2,3),(1,3),(2,3)] and patterns(ss)==[(1,2,3)]
print('Algebra dimensions: differences',len(A),'states',len(algebra(rs)))
print('Common support dimensions:',common(rs),common(ss))
print('Patterns:',patterns(rs),patterns(ss))
print('Omitted operator:',rs[0]-ss[0])
print('Restricted determinants:',[s.det() for s in ss])
# Same partial coherence coefficient for all labels. Determinant identity.
from sympy import symbols, factor
u=symbols('u',real=True)
for r,s in zip(rs,ss):
    assert factor((s+u*(r-s)).det()-(1-u*u)*s.det())==0
# A change of one cross-block element through a sign reversal on one state
# removes the restriction while preserving positivity and rank of each state.
J=P-Q3
control=[J*rs[0]*J,rs[1],rs[2]]
assert len(algebra([r-control[0] for r in control[1:]]))==9
assert common(control)==0
print('Determinant identity verified. Control difference algebra dimension 9.')
print('PASS')
