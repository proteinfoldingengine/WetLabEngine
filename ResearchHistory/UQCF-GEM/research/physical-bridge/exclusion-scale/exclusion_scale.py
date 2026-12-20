"""Exact six-projector and pure triple controls. Python 3, SymPy, assertions on."""
from sympy import Matrix, I, Rational as Q, diag, eye, trace, simplify, sqrt, zeros
from itertools import combinations,product
def clean(M): return M.applyfunc(simplify)
def proj(v): return clean(v*v.H/(v.H*v)[0])
def d2(A,B): return simplify(1-trace(A*B)) # pure states
vectors=[Matrix([1,a,b]) for a,b in product([1,I,(3+4*I)/5],[I,-I])]
base=[proj(v) for v in vectors]
pairs=list(combinations(range(6),2))
def columns(rows): return Matrix.hstack(*(r.reshape(9,1) for r in rows))
for t in [Q(1,10),Q(1,100),Q(1,1000)]:
    A=diag(1,t,t)
    rows=[proj(A*v) for v in vectors]
    assert all(clean((1+2*t*t)*r-3*A*p*A)==zeros(3) for r,p in zip(rows,base))
    assert columns(rows).nullspace()==columns(base).nullspace()
    ds=[d2(rows[i],rows[j]) for i,j in pairs]
    assert all(0<x<d2(base[i],base[j])<1 for x,(i,j) in zip(ds,pairs))
    # Base has C=1 by PR 418. H=P-rI is a feasible common lower bound.
    P=diag(1,0,0)
    r2=2*t*t/(1+2*t*t)
    assert all(d2(p,P)==r2 for p in rows)
    assert 9*r2<1
    print('t',t,'max D^2',max(ds),'upper bound C^2',9*r2)
# Pure trine latitude. Optimal primal and dual values agree exactly.
w=(-1+I*sqrt(3))/2
for t in [Q(1),Q(1,3),Q(1,99)]:
    c=2*t/(1+t*t)
    H=diag(1,t*t)/(1+t*t)-c*eye(2)/2
    R=[proj(Matrix([1,t*w**k])) for k in range(3)]
    E=[clean(2*proj(Matrix([1,-w**k]))/3) for k in range(3)]
    assert clean(sum(E,zeros(2)))==eye(2)
    assert all(clean(r-H).det().simplify()==0 and simplify(trace(r-H))==c for r in R)
    assert simplify(sum(trace(e*r) for e,r in zip(E,R)))==trace(H)==1-c
    assert all(d2(a,b)==3*c*c/4 for a,b in combinations(R,2))
    print('pure triple t',t,'C',c,'D^2',3*c*c/4)
print('PASS')
