"""Independent-form point corroboration using direct Schur minimization (author replay)."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "late_phase_cut_extension"))
from fractions import Fraction as Q
from mpmath import iv
from calibration import adjoint, determinant, conj, inverse
from certify import block,g_original,norm,dot,square
iv.dps=65
M=iv.mpf
def verify(B,g,v,shift):
    ell,mu=-M(13)/5,M(4)/3
    J=B+mu*inverse(iv,B)
    H=J[:2,:2]+ell*iv.eye(2)
    assert H[0,0].real>0 and determinant(iv,H).real>0
    a=g[2:4,0].copy()
    a[0]*=iv.mpc(3,-4)/5
    u=J[:2,2:]*a
    tau=dot(g,B*g)-v*(1-v)*shift
    val=dot(a,J[2:4,2:4]*a)-dot(u,inverse(iv,H)*u)-ell*norm-mu-tau
    assert val>M(1)/100
    # The anchor-only determinant is positive at the tested cut, so that
    # particular three-ray condition by itself cannot be the certificate.
    a0,a1=a[0],a[1]
    d=1-square(B[2,3])-square(a0)-square(a1)+2*(B[2,3]*a1*conj(iv,a0)).real
    return val,d
for v0 in [Q(23,32),Q(47,64),Q(3,4)]:
    v=M(v0.numerator)/v0.denominator
    B,_,p,r,shift=block(v)
    assert p>0 and r>0
    val,d=verify(B,g_original,v,shift)
    # Gauge preserving order of the anchor pair; relabel the site pair.
    U=iv.diag([iv.j,-1,-iv.j,1])
    order=[1,0,2,3]
    C=U*B*adjoint(iv,U)
    gg=U*g_original
    F=iv.matrix([[C[i,j] for j in order] for i in order])
    h=iv.matrix([gg[i] for i in order])
    other,d2=verify(F,h,v,shift)
    assert abs(other-val)<M(1)/10**35 and abs(d-d2)<M(1)/10**35
    assert d>0
print("PASS direct Schur dual at 3 rational meridians; gauge/site permutation; anchor-only determinant positive")
