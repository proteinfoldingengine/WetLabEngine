"""Record versus contrast. Exact checks from PR 407. Python 3 + SymPy."""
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
from sympy import I, symbols, expand, simplify, factor, sqrt
def norm2(a):return trace(a.H*a).expand()
def contrast(a,b):return trace((a-b)*comm(comm(a,b),a)).expand()
pairs=list(combinations(range(3),2))
# Noncommuting upper blocks with one positive eigenline apiece.
for i,j in pairs:
    d=rs[i]-rs[j]
    assert d[2,2]<0 and d[:2,:2].det()<0
assert comm(ds[0][:2,:2],ds[1][:2,:2])!=zeros(2)
print('Two noncommuting upper blocks, each has one positive and one negative eigenvalue.')
a,b=symbols('a b',real=True)
z=a+I*b
d2=1-a*a-b*b
def out(r):
    return P*r*P+Q3*r*Q3+z*P*r*Q3+z.conjugate()*Q3*r*P
os=[out(r) for r in rs]
assert all((os[i]-os[j]).expand()==rs[i]-rs[j] for i,j in pairs)
for o,s in zip(os,ss):
    assert factor(o.det()-s.det()*d2)==0
# Pointer rays e=(1,0), f=(conj(z),u). Impose u^2=d2.
u=symbols('u',real=True)
e=Matrix([1,0])
f=Matrix([z.conjugate(),u])
assert (f.H*e)[0]==z
diff=e*e.H-f*f.H
assert (diff**2-d2*eye(2)).applyfunc(lambda w:expand(w).subs(u**4,d2**2).subs(u**3,u*d2).subs(u**2,d2).expand())==zeros(2)
gap=0
for i,j in pairs:
    old=contrast(rs[i],rs[j])
    g=old-contrast(ss[i],ss[j])
    assert old==norm2(comm(rs[i],rs[j])) and g>0
    assert expand(old-contrast(os[i],os[j])-g*d2)==0
    q=abs(rs[i][2,2]-rs[j][2,2])
    print('pair',i+1,j+1,'sector weight difference',q,'contrast at identity',old,'loss factor',g)
    gap+=g
assert gap==Q(859,14580)
print('total loss factor',gap)
assert all(out(r).subs({a:1,b:0})==r for r in rs)
assert all(out(r).subs({a:0,b:1})!=r for r in rs)
assert all(out(r).subs({a:0,b:0})==s for r,s in zip(rs,ss))
print('Identity, phase-only and complete sector record controls passed.')
print('PASS')
