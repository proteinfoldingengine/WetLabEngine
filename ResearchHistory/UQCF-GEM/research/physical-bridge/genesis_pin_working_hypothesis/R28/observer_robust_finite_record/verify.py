from fractions import Fraction as R
from itertools import product
import sympy as S
n=0
def check(x):
    global n
    assert x
    n+=1
p=R(119,144); eps=R(1,2000); alpha=3*eps
root=R(39,1000); beta=R(38,100); delta=R(2,25)
check(root**2>alpha); check(beta**2>p*(1-p))
loss=(eps+(1-p)*alpha+2*beta*root)/p
check(max(alpha,loss)+root<delta)
I=S.eye(3); Z=S.zeros(3); u=I[:,2]
for c,s in [(R(1),R(0)),(R(0),R(1)),(R(3,5),R(4,5)),(R(4,5),R(3,5)),(R(5,13),R(12,13))]:
    check(c*c+s*s==1)
    v=S.Matrix([S.Rational(s),0,S.Rational(c)])
    P=u*u.T; Q=v*v.T
    C=P*Q-Q*P
    check(S.trace(C.T*C)==2*S.Rational(c*s)**2)
    if c in (0,1):
        G=[P*Q,P*(I-Q),(I-P)*Q,(I-P)*(I-Q)]
        check(sum(G,Z)==I); check(G[0]+G[1]==P); check(G[0]+G[2]==Q)
        for g in G: check(g==g.T and g*g==g)
    else: check(c*s>4*delta)
    check(I*P*I==P and I*Q*I==Q)
    a=S.Matrix([1,S.I,0])/S.sqrt(2); b=a.conjugate()
    check((a.H*b)[0]==0)
    for E in (P,Q): check(S.simplify((a.H*E*a-b.H*E*b)[0])==0)
    # Dropping the site requirement permits the trivial joint record.
    G=[Z,Z,Z,I]; check(sum(G,Z)==I and G[0]+G[1]==Z and G[0]+G[2]==Z)
    print(f'c={c}; commutator_norm={c*s}; excluded_at_1/2000={c not in (0,1)}')
# Bound tends to zero with eps, rational upper bounds scale quadratically.
for k in (1,2,4,8,16):
    ek=eps/k**2; ak=3*ek; rk=root/k
    check(rk*rk>ak)
    dk=max(ak,(ek+(1-p)*ak+2*beta*rk)/p)+rk
    check(dk<delta/k)
print(f'delta_upper={delta}; certified_error={eps}; assertions={n}; failures=0')
