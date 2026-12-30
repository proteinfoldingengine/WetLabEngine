"""Exact independent-coordinate checks, Python 3.12 and SymPy 1.14."""
from itertools import permutations
import sympy as sy
Q,I=sy.Rational,sy.I
E,F=sy.eye(3),sy.eye(4)
V=E.row_join(sy.Matrix([-2,-3,-6])/7)
n=sy.Matrix([2,3,6,7])
perms=list(permutations(range(4)))
X,Y,Z=sy.Matrix([[0,1],[1,0]]),sy.Matrix([[0,-I],[I,0]]),sy.diag(1,-1)
R=sy.Matrix([[3,-4,0],[4,3,0],[0,0,5]])/5
T=sy.Matrix([[13,0,0],[0,5,-12],[0,12,5]])/13
assert R.T*R==T.T*T==E and R!=T
def sig(v): return v[0]*X+v[1]*Y+v[2]*Z
def bary(M):
    augmented=M.col_join(sy.ones(1,4))
    if augmented.det()==0: return None
    return tuple(augmented.inv()*sy.Matrix([0,0,0,1]))
def order(M,idx):
    return M.extract([0,1,2],list(idx))

# Check the geometric residual by direct vector sum vs integer formula.
assert V*n==sy.zeros(3,1)
wrong={}
for idx in perms:
    k=sy.Matrix([n[i] for i in idx])-n
    u=V*k
    assert u.dot(u)==(1+k[3]/7)*k.dot(k)+2*k[3]**2
    if idx!=perms[0]: wrong[idx]=u.dot(u)
assert len(wrong)==23 and min(wrong.values())==2
assert [idx for idx,v in wrong.items() if v==2]==[(1,0,2,3)]
print("23 wrong permutations: minimum squared residual in integer units 2, unique x/y swap")

for p,q in [(Q(1,2),Q(1,2)),(Q(3,4),Q(7,10)),(Q(3,4),Q(1,4)),(Q(4,5),Q(3,5))]:
    d,s=(p-q)/2,(p+q)/2
    rho=[(F+sy.diag(p*sig(V[:,i]),-q*sig(V[:,i])))/4 for i in range(4)]
    assert sum((n[i]*rho[i] for i in range(4)),sy.zeros(4))==18*F/4
    A=R*sy.diag(d,d,d)*V
    B=T*sy.diag(s,s,d)*V
    wa=[bary(order(A,o)) for o in perms]
    wb=[bary(order(B,o)) for o in perms]
    if not d:
        assert A==sy.zeros(3,4) and all(w is None for w in wa+wb)
        assert all(order(A,o)==A for o in perms)
        print("p=q=1/2: first restrictions coincide, all 24 labeled pairings admitted")
        continue
    successes=0
    for left,a in zip(perms,wa):
        assert a==tuple(n[i]/18 for i in left)
        for right,b in zip(perms,wb):
            assert b==tuple(n[i]/18 for i in right)
            fits=[pi for pi in perms if all(a[i]==b[pi[i]] for i in range(4))]
            assert fits==[tuple(right.index(i) for i in left)]
            successes+=1
    assert successes==576
    vectors=[A*sy.Matrix([n[i]/18 for i in idx]) for idx in wrong]
    assert min(u.dot(u) for u in vectors)==d*d/162
    print("p=%s q=%s: 576 independent list orders x 24 bijections, unique true matching"%(p,q))

U=sy.Matrix([[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])/sy.sqrt(3)
assert bary(U)==(Q(1,4),)*4
assert all(bary(order(U,o))==bary(U) for o in perms)
print("Regular tetrahedron: 24 weight-preserving permutations")
