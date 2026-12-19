"""Commutator closure, reproduction of PR 405 and exact controls. Python 3 + SymPy."""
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
def comm(a,b):return a*b-b*a
def witness(states):
    cs=[comm(a,b) for a,b in combinations(states,2)]
    return sum((c.H*c for c in cs),zeros(states[0].rows))
W=witness(rs)
print('full witness',W,'restricted',witness(ss))
print('norms',trace(W),trace(witness(ss)))
print('witness algebra',len(algebra(ds+[W])))
print('scores', [trace(a*W) for a in rs])
for a in rs:
    v=a.nullspace()[0]
    print([trace(r*v*v.H)/v.dot(v) for r in rs])
assert trace(W)==Q(3719,36450) and trace(witness(ss))==Q(3143,72900)
assert trace(W-witness(ss))==Q(859,14580)
assert len(algebra(ds+[W]))==9
assert len(algebra(ds+[witness(ss)]))==5
def hs(y):return trace(y.H*y)
def gap(fs,gs):
    return sum(hs(comm(a,b)) for a,b in combinations(fs,2))-sum(hs(comm(a,b)) for a,b in combinations(gs,2))
C=rs[0]-ss[0]
assert gap(rs,ss)==sum(hs(comm(a-b,C)) for a,b in combinations(rs,2))
v=rs[0].nullspace()[0]
F=v*v.H/v.dot(v)
assert [trace(F*r) for r in rs]==[0,Q(1,15),Q(10,27)]
print('Kernel scores after restriction', [trace(F*s) for s in ss])
assert all(trace(F*s)>0 for s in ss)
# Everything in the omitted off-block component is detected by the scalar gap.
from sympy import symbols, factor
s=symbols('s',real=True)
assert factor(gap([a+s*C for a in ss],ss)-s**2*gap(rs,ss))==0
# Nonzero common support permits an invisible commuting residual.
classical=[diag(Q(1,2),Q(3,10),Q(1,5)),diag(Q(2,5),Q(1,5),Q(2,5))]
reduced=[diag((a[0,0]+a[1,1])/2,(a[0,0]+a[1,1])/2,a[2,2]) for a in classical]
assert len(algebra([classical[0]-classical[1]]))==2
assert common(classical)==3 and classical!=reduced and gap(classical,reduced)==0
assert classical[0]-classical[1]==reduced[0]-reduced[1]
print('Full-support control gap zero despite nonzero residual.')
print('PASS')
