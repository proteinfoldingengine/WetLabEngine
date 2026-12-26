"""Exact reviewer Check 8 corroboration, using the two already replayed frozen witnesses.
No new operation. Normalized v enters only through q=|v_x|^2-|v_u|^2.
"""
from fractions import Fraction as Q
a,b=Q(9,14),Q(5,14)
gminus=Q(377,42)-24*a
assert gminus==-Q(271,42)
assert Q(631,42)-24*b==-gminus
# Analytical positive lower bracket for the #555 exact algebraic root.
lo,hi=Q(2844024,10**8),Q(2844025,10**8)
poly=lambda z:31556*z*z+16191*z-486
def gram(z): return 41*z+22*Q(27,4)*z*z/(a-z)+z/(4*Q(15,49))-2*a
assert 0<lo<hi<a and poly(lo)<0<poly(hi)
assert Q(99054,10**6)<gram(lo)<gram(hi)<Q(99055,10**6)
# For q>0, gminus*q<0; q<0, gplus*q<0; q=0 both equal zero.
# This sign proof covers the entire continuous interval [-1,1], not samples.
# Exact witnesses for endpoints and equator are merely controls.
for q in [Q(1),Q(-1),Q(0),Q(1,3),Q(-1,3)]:
    assert min(gminus*q,gram(lo)*q,gram(hi)*q)<=0
print("Exact opposite Gram defects: every fixed one-direction cap has a silent counterexample.")
print("Equatorial direction equality passes both; both diagonal caps together reject these two witnesses only.")
