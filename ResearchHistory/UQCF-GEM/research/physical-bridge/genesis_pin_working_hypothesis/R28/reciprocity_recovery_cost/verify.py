from fractions import Fraction as F
from itertools import combinations, product
import sympy as s

counts = dict(kernel=0, simplex=0, witness=0, recovery=0, relabel=0)
def kernel(l):
    return s.Matrix([[s.Rational(2*x*y,x*x+y*y) if x or y else 1 for y in l] for x in l])
def optimum(G):
    n=G.rows
    for k in range(1,n+1):
        for S in combinations(range(n),k):
            M=G.extract(S,S)
            if M.det()==0: continue
            v=M.inv()*s.ones(k,1)
            q=s.zeros(n,1)
            for j,i in enumerate(S): q[i]=v[j]/sum(v)
            c=(q.T*G*q)[0]
            if min(q)>=0 and min(G*q)>=c:
                assert sum(q)==1 and all(q[i]*((G*q)[i]-c)==0 for i in range(n))
                return q,c
    raise AssertionError('no KKT certificate')
for l in combinations(range(7),3):
    G=kernel(l); n=3
    assert all(G[i,i]==1 for i in range(n)) and min(G)>=0
    assert all(G.extract(S,S).det()>=0 for k in range(1,n+1) for S in combinations(range(n),k))
    counts['kernel']+=1
    q,c=optimum(G); H=s.ones(n)-G
    assert (q.T*H*q)[0]==1-c
    assert all(q[i]*((H*q)[i]-(1-c))==0 for i in range(n))
    counts['witness']+=1
    for i in range(9):
        for j in range(9-i):
            p=s.Matrix([s.Rational(i,8),s.Rational(j,8),s.Rational(8-i-j,8)])
            assert (p.T*G*p)[0]>=c
            counts['simplex']+=1
    for order in [(2,0,1),(1,0,2)]:
        assert optimum(G.extract(order,order))[1]==c
        counts['relabel']+=1
    # Recovery Kraus controls: identity, permutation, phase, reset, amplitude transfer.
    I=s.eye(n); P=I[:,[1,2,0]]; Z=s.diag(1,-1,s.I)
    reset=[I[:,0]*I[:,i].T for i in range(n)]
    K=s.diag(1,s.Rational(3,5),1); L=s.zeros(n); L[0,1]=s.Rational(4,5)
    for Ks in [[I],[P],[Z],reset,[K,L]]:
        assert sum((M.H*M for M in Ks),s.zeros(n))==I
        fidelity=s.expand(sum(q[i]*q[j]*G[i,j]*sum(M[i,i]*s.conjugate(M[j,j]) for M in Ks) for i,j in product(range(n),repeat=2)))
        assert fidelity.is_real and 0<=fidelity<=c
        counts['recovery']+=1
for l in [(1,1),(0,1),(1,3),(1,2,4),(1,4,16),(0,0,1),(1,1,3),(0,1,3)]:
    q,c=optimum(kernel(l))
    print('spectrum',l,'q',list(q),'error',1-c)
assert optimum(kernel((1,3)))[1]==s.Rational(4,5)
assert optimum(s.eye(3))[1]==s.Rational(1,3)
assert optimum(s.ones(3))[1]==1
print('PASS',counts,'plus 8 spectrum certificates and 3 endpoints')
