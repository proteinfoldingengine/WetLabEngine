"""Scope checks for the third-state review. Python + SymPy, assertions enabled.
Run next to third_state.py. That module's own checks also run on import.
"""
from third_state import (rho, t, eye, H, N, I, D, tr, K, P, Q, s, A, adj)
B = s.diag(1,1,0)
assert tr(B*D*B*D)/2==Q(4,11)
assert [tr(B*x) for x in rho]==[Q(3,4),Q(2,3),1,Q(17,22),Q(17,22)]
for y in (3,4):
    assert P(B,2)-P(B,y)==Q(4139,12100)
    assert K(B,y,1)-K(B,2,1)==-Q(4,165)
    for i,squared in ((2,Q(313,900)),(y,Q(3937,132**2))):
        a,b,c,d=(B*(rho[i]-rho[1])).charpoly().all_coeffs()
        assert a==1 and d==0 and c<0 and b**2/4-c==squared
    assert K(N,y,1)-K(N,2,1)==-Q(3,1760)
    diff = tr((N*(rho[y]-rho[1]))**2-(N*(rho[2]-rho[1]))**2)/2
    assert (diff>0 if y==3 else diff<0)
# Five possible first arguments, three rank-two second arguments.
count = 0
for B in (eye,eye-H/28,eye-H/14,eye-H/28-H.conjugate()/22,eye-t*H/14,N):
    B=B.applyfunc(s.radsimp)
    Z=adj(B)
    for i in range(5):
        for k in range(3):
            product=(B*rho[i]*B*rho[k]).applyfunc(s.expand)
            a,b,c,d=product.charpoly().all_coeffs()
            assert a==1 and s.expand(d)==0
            assert s.expand(b+product.trace())==0
            assert s.expand(c-(Z*A[i]*Z*A[k]).trace())==0
            count+=1
assert count==90
assert (rho[3]*rho[4]).det().expand()==Q(225,7086244)
print(count,'rank-restricted fidelity checks passed. Opposite Y pair excluded.')
print('Signed low-contrast control and unequal-population projection reproduced.')
