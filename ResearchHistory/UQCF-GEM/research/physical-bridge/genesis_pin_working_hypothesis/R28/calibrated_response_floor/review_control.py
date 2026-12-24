"""Coordinator corroboration of Grok review 8026904492 Check 7.
The changed first null also changes actual prior ray probabilities; explicit audit.
"""
from verify_controls import *
A0,R,U,A3,V,S=identity
rows=(rt(a)*x*ex,R,U,A3,V,S)
A0,R,U,A3,V,S=rows
for M,v in [(A0.H*A0,a),(R.H*R,a),(A3.H*A3,b),(S.H*S,b),
            (R.H*S+S.H*R,0),(U.H*U+V.H*V,1),(U.H*V+V.H*U,0)]:
    eq(tr(M),v);eq(tr(X*M))
eq((3*R/2+eta*S).H*A0,sp.diag(q(27,28),0))
eq((3*S/2+eta*R).H*A3,sp.zeros(2))
eq((R+eta*S).H*U+V.H*(S+eta*R),target)
eq(24*pull(gram,rows),24*D)
eq(suff_leak(rows,z))
for B in priors:eq(J(rows,B,z))
rr=tuple(r*Wi for r in rows)
failed=[];passed=0
for i,E in enumerate(effects):
    for j,B in enumerate(priors):
        diff=tr(B*(pull(E,rr)-pull(E,base)))
        if diff==0:passed+=1
        else:failed.append((i,j,diff))
print("Grok Check 7: seven stock matrices / exact Gram / K / second null / silence confirmed")
print("Full actual prior ray comparisons:",passed,"/ 30; changed:",failed)
assert failed
print("First-null removal control does not retain all 30 actual probabilities; not independence within full remaining domain.")
