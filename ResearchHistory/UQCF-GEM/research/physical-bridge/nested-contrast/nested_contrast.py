"""Exact nested contrasts, qutrit and qubit controls. Python 3 + SymPy."""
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
from sympy import I, symbols, factor, simplify
def project(v):return P*v*P+Q3*v*Q3
def hs(v):return trace(v.H*v)
def score(d,v):return trace(d*v)
def tests(states):
    linear=[]
    for a,b in combinations(states,2):
        for f in states:
            linear.append(simplify(trace(I*comm(a,b)*f)))
    return linear
assert all(v==0 for v in tests(rs))
print('First commutator expectations, qutrit:',tests(rs))
s,t=symbols('s t',real=True)
total=0
for i,j in combinations(range(3),2):
    a,b=rs[i],rs[j]
    d=a-b
    c=comm(a,b)
    h=c-project(c)
    assert h==c-comm(ss[i],ss[j]) and hs(h)>0
    m=t*a+(1-t)*b
    assert simplify(score(d,comm(c,m))-hs(c))==0
    assert simplify(score(d,comm(h,m))-hs(h))==0
    assert all(score(d,comm(h,g))==0 for g in A)
    def nested(x,y):return comm(comm(x,y),x)
    x,y=ss[i]+s*(a-ss[i]),ss[j]+s*(b-ss[j])
    diff=project(nested(x,y))-nested(ss[i],ss[j])
    assert factor(score(d,diff)-s*s*hs(h))==0
    assert project(comm(h,a))==project(comm(h,b))
    print('pair',i+1,j+1,'full',hs(c),'restricted',hs(project(c)),'omitted',hs(h))
    total+=hs(h)
assert total==Q(859,14580)
print('total omitted',total)
# Three states individually real, with pair commutator square a scalar.
x=Matrix([[0,1],[1,0]])
z=diag(1,-1)
y=Matrix([[0,-I],[I,0]])
real=[(eye(2)+g)/2 for g in [x,z,Q(3,5)*x+Q(4,5)*z]]
assert all(v==0 for v in tests(real))
for a,b in combinations(real,2):
    c=comm(a,b)
    assert hs(c)>0 and c.H*c==hs(c)*eye(2)/2
    assert score(a-b,comm(c,b))==hs(c)
complex_states=real[:2]+[(eye(2)+y)/2]
assert tests(complex_states)[2]==Q(1,2)
print('Complex control third-state expectation',tests(complex_states)[2])
# Label-covariant family. No pair or endpoint is singled out.
balances=[zeros(3) for _ in rs]
for i,j in combinations(range(3),2):
    a,b=rs[i],rs[j]
    h=comm(a,b)-project(comm(a,b))
    g=project(comm(h,(a+b)/2))
    balances[i]+=g
    balances[j]-=g
assert sum(balances,zeros(3))==zeros(3)
assert sum(trace(a*g) for a,g in zip(rs,balances))==total
assert sum(trace((rs[i]-rs[j])*(balances[i]-balances[j]))
           for i,j in combinations(range(3),2))==len(rs)*total
print('Aggregate projected contrast',total)
print('PASS')
