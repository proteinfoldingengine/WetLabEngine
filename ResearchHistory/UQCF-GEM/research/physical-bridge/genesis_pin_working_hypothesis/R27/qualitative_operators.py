"""Exact operator checks for the qualitative joint-pattern census."""
import contextlib
import io
import sympy as s
if not __debug__:
    raise RuntimeError('Enable assertions')
with contextlib.redirect_stdout(io.StringIO()):
    from joint_exclusion import P,Q,zero,rank,a,b,c,r
from qualitative_joint import W,D,H,K
def apply(row,L):
    return sum((x*L[j] for x,j in zip(row,(0,2,1,3,4,5,6))),s.zeros(3))
C=[(h+r*k)/5 for h,k in zip(H,K)]
for L in [P,Q]:
    assert zero(apply(W,L))
    assert rank([X-L[0] for X in L])==5
    assert zero(apply(C,L)-c*(L[0]+L[2])-b*L[4]-L[5]+a*(L[1]+L[3]))
assert zero(apply(C,P)-apply(C,Q))
assert zero(apply(D,P)+apply(D,Q))
assert rank([apply(C,P),apply(D,P)])==2
assert rank([X-L[0] for L in (P,Q) for X in L])==8
assert s.simplify(b+1-4*a+2*(a+c))==0 and a+c>0
print('Local ranks 5,5. Joint rank 8. Two independent shared contrasts PASS')
print('Local dependency, orientation sign, quadratic-field coefficients and tied intersection identity PASS')
