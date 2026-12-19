"""Internal cross-contrasts. Exact arithmetic. Python 3 + SymPy."""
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
from sympy import symbols, factor, simplify
pairs=list(combinations(range(3),2))
def gram(ts):
    cs=[comm(ts[i],ts[j]) for i,j in pairs]
    return Matrix(3,3,lambda i,j:trace(cs[i].H*cs[j]))
G=gram(rs)
S=gram(ss)
H=G-S
from sympy import sqrt, I
def cs(states):return [comm(states[i],states[j]) for i,j in pairs]
def cycle(states):
    a,b,c=states
    ab,ac,bc=cs(states)
    assert (ab-ac+bc-comm(a-b,b-c)).applyfunc(simplify)==zeros(a.rows)
    return (ab-ac+bc).applyfunc(simplify)
def check(ts):
    assert all((ts[i]-ts[j]-rs[i]+rs[j]).applyfunc(simplify)==zeros(3) for i,j in pairs)
    assert cycle(ts)==cycle(rs)
    for i,j in pairs:
        k=3-i-j
        a,b,c=ts[i],ts[j],ts[k]
        assert simplify(trace((a-c)*comm(comm(a,b),c))-trace(comm(a,c).H*comm(a,b)))==0
check(rs)
check(ss)
print('Cross entries AB/AC, AB/BC, AC/BC:',G[0,1],G[0,2],G[1,2])
assert G.rank()==3 and S.rank()==1 and H.rank()==2
assert H.nullspace()==[Matrix([1,-1,1])]
# The complete channel class from PR 408, with u the squared sector record distance.
a,b,u=symbols('a b u',real=True)
z=a+I*b
outs=[s+z*P*r*Q3+z.conjugate()*Q3*r*P for s,r in zip(ss,rs)]
check(outs)
assert (gram(outs)-S-(a*a+b*b)*H).applyfunc(simplify)==zeros(3)
assert factor((G-u*H).det()-G.det()*(1-u)**2)==0
print('Squared sector-distance zeros:',[G[i,j]/H[i,j] for i,j in pairs])
assert [G[i,j]/H[i,j] for i,j in pairs]==[Q(16,85),Q(162,47),Q(34,49)]
assert all(H[i,i]>0 for i in range(3))
# Zero cross contrast for three incompatible pairs.
X=Matrix([[0,1],[1,0]])
Y=Matrix([[0,-I],[I,0]])
Z=diag(1,-1)
xyz=[(eye(2)+g)/2 for g in (X,Y,Z)]
assert gram(xyz)==eye(3)/2
cycle(xyz)
print('Pauli control Gram = I/2')
# Sharp 2-of-3 compensation, both with and without pattern change.
for t in [Q(1,10),(sqrt(11)-1)/3]:
    ts=[(s+t*(ss[0]-ss[1])).applyfunc(simplify) for s in ss]
    check(ts)
    for r in ts:
        assert trace(r).simplify()==1
        assert r[0,0]>0 and r[2,2]>0 and simplify(r[:2,:2].det())>=0
    delta=[(x-y).applyfunc(simplify) for x,y in zip(cs(ts),cs(ss))]
    assert delta[0]==zeros(3) and delta[1]==delta[2]!=zeros(3)
    assert patterns(ts)==([(1,2,3)] if t==Q(1,10) else [(1,2,3),(2,3)])
    print('shift',t,'AB fixed, AC and BC change equally, patterns',patterns(ts))
print('PASS')
