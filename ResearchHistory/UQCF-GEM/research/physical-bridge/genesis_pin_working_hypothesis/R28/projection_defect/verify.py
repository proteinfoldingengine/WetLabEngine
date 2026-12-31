from itertools import product
from fractions import Fraction as F
import sympy as S
I=S.eye(2); O=S.zeros(2); rho=S.diag(3,3,1,1)/8
ranks=list(product(range(3),repeat=2)); ts=list(map(S.Rational,['0','1/4','1/2','3/4','1']))

def p(r): return S.diag(*([1]*r+[0]*(2-r)))
def q(r,t,phase=1):
    if r==0:return O
    if r==2:return I
    h=phase*S.sqrt(t*(1-t))
    return S.Matrix([[t,h],[S.conjugate(h),1-t]])
def diag(a,b):return S.diag(a,b)
def tr(a):return S.simplify(S.trace(a))
def defects(P,Q,R=rho):
    return (tr(R*P*(S.eye(4)-Q)*P),tr(R*Q*(S.eye(4)-P)*Q))
def expected(r,s,t):
    o=[t[k] if r[k]==s[k]==1 else min(r[k],s[k]) for k in range(2)]
    return tuple(sum(S.Rational(w,8)*(x[k]-o[k]) for k,w in enumerate([3,1])) for x in (r,s))
count=0; swap=0; equal=0; strict=0; nontrivial=0; phasecount=0; nonnest=0
for r,s in product(ranks,repeat=2):
    P=diag(*map(p,r)); results=set()
    for t in product(*(ts if r[k]==s[k]==1 else [S.Rational(1)] for k in range(2))):
        Q=diag(*(q(s[k],t[k]) for k in range(2)))
        assert P*P==P and (Q*Q-Q).applyfunc(S.simplify)==S.zeros(4)
        d=defects(P,Q); assert d==expected(r,s,t)
        assert d[0]-d[1]==tr(rho*(P-Q))
        assert (d[0]==0)==((P-Q*P).applyfunc(S.simplify)==S.zeros(4))
        assert (d[1]==0)==((Q-P*Q).applyfunc(S.simplify)==S.zeros(4))
        if d[0]==0: assert (P*Q-Q*P).applyfunc(S.simplify)==S.zeros(4)
        if r==s: assert d[0]==d[1]; equal+=1
        if d[0]>0 and d[1]>0:nonnest+=1
        results.add(d); count+=1
        W=S.eye(4)[[2,3,0,1],:]; assert defects(W*P*W.T,W*Q*W.T,W*rho*W.T)==d; swap+=1
        Qphase=diag(*(q(s[k],t[k],S.I) for k in range(2))); assert defects(P,Qphase)==d; phasecount+=1
    lo=tuple(sum(S.Rational(w,8)*max(x[k]-y[k],0) for k,w in enumerate([3,1])) for x,y in [(r,s),(s,r)])
    hi=tuple(sum(S.Rational(w,8)*min(x[k],2-y[k]) for k,w in enumerate([3,1])) for x,y in [(r,s),(s,r)])
    assert min(x[0] for x in results)==lo[0] and max(x[0] for x in results)==hi[0]
    assert min(x[1] for x in results)==lo[1] and max(x[1] for x in results)==hi[1]
    has_strict=any(x==0 and y>0 for x,y in results)
    assert has_strict==(all(a<=b for a,b in zip(r,s)) and r!=s)
    if has_strict:
        strict+=1
        if r!=(0,0) and s!=(2,2):nontrivial+=1
assert strict==27 and nontrivial==12
Q=S.diag(1,0,1,0); P=S.diag(1,0,0,0); R=S.diag(0,0,1,0)
assert defects(P,Q)==(0,S.Rational(1,8)); assert defects(R,Q)==(0,S.Rational(3,8))
assert defects(P,Q)[1]/tr(rho*Q)==S.Rational(1,4)
assert defects(R,Q)[1]/tr(rho*Q)==S.Rational(3,4)
# Paired noncommuting null: one block rotates, other agrees; no direction despite distinct operators.
B=diag(q(1,S.Rational(1,2)),p(1)); assert defects(Q,B)==(S.Rational(3,16),S.Rational(3,16)); assert Q*B!=B*Q
# A relabeled zero-defect relationship reverses when complemented, not when roles are merely renamed.
assert defects(S.eye(4)-Q,S.eye(4)-P)==defects(P,Q)
# Identity on all 16 matrix units (not merely on rho or its spectrum).
for a,b in product(range(4),repeat=2):
    E=S.zeros(4); E[a,b]=1; assert S.eye(4)*E*S.eye(4)==E
print('rank-signature pairs=81; exact matrix samples=%d; sector-swap controls=%d; phase controls=%d'%(count,swap,phasecount))
print('equal-rank samples=%d; both-defects-positive samples=%d'%(equal,nonnest))
print('strict inclusion feasible rank pairs=%d; nonzero/nonidentity strict rank pairs=%d'%(strict,nontrivial))
print('refinement reverse conditional defects=1/4,3/4; paired noncommuting defect=3/16 both ways; identity matrix units=16')
