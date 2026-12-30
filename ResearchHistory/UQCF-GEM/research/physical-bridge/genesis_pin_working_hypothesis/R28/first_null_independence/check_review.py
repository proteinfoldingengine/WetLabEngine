"""Coordinator corroboration of Grok review 8028406252. Frozen original verifier remains unchanged."""
from verify_first_null import *
# Compare exact six-by-six rank; use column stacking (pointer by logical index).
assert sp.Matrix.vstack(*[r.reshape(1,6) for r in rows]).rank()==5
print("Compensated row rank: 5")
def exact_comparisons(rr):
    rr=tuple(r*Wi for r in rr)
    failures=[]
    for ri,E in enumerate(effects):
        M=pull(E,rr)-pull(E,base)
        for bi,B in enumerate(priors):
            val=tr(B*M)
            if val!=0: failures.append((ri,bi,val))
    return failures
# Reviewer Check 5: previous pure anchor, exact stock/full Gram but four real ray failures.
old=(rt(a)*x*ex,*identity[1:])
eq(24*pull(gram,old),24*D)
assert len(exact_comparisons(old))==4
assert {r for r,b,val in exact_comparisons(old)}=={3,4}
print("Earlier Check7: 26/30, ray indices 3,4 (real z+x/z-x)")
# Reviewer Check 6: sign flip in A0, uncompensated A3; loss of imaginary-prior agreement.
bad=x*sp.Matrix([[p,I*t]])+u*sp.Matrix([[I*k*t,-k*p]])
badrows=(bad,*identity[1:])
_,R,U,B3,V,S=badrows
Nb=((3*R/2+eta*S).H*bad).applyfunc(sp.simplify)
eq(tr(Nb));eq(tr(X*Nb),243*rt(729210)*I/410543)
eq(((R+eta*S).H*U+V.H*(S+eta*R)),target);eq((3*S/2+eta*R).H*B3,sp.zeros(2))
for B in priors:eq(J(badrows,B,z))
d=sp.simplify((D-bad.H*bad).det());eq(d,-q(118345001967000,11658127483350481));assert d<0
fail=exact_comparisons(badrows);assert len(fail)==4 and {r for r,b,val in fail}=={5,6}
print("Sign flip: 26/30, ray indices 5,6 (imaginary z+ix/z-ix), trace XN =",tr(X*Nb),"; residual determinant =",d)
