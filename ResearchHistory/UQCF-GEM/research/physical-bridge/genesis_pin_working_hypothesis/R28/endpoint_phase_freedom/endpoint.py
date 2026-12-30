"""Outward certificate for endpoint phase slopes, using ref320's exact block."""
from mpmath import iv
from calibration import adjoint, determinant
from certify import block, dot, g_original, c_original, inverse, p, z

iv.dps=60

def solve(M,y):
    den=determinant(iv,M).real
    assert den>0 or den<0
    out=[]
    for k in range(M.cols):
        N=iv.matrix(M)
        N[:,k]=y
        out.append(determinant(iv,N).real/den)
    return iv.matrix(out)


def tangent(a,b,c,h):
    return 2*iv.matrix([iv.mpc(-a*z,b),iv.mpc(a*p,c),iv.j*h*g_original[2],0])


def coefficients(v):
    B,P,pivot,rate,shift=block(v)
    assert pivot>0 and rate>0 and shift>0
    U=inverse(iv,P)
    ds=[tangent(*(1 if j==k else 0 for j in range(4))) for k in range(4)]
    L=[2*dot(D,B*g_original) for D in ds]
    Z=[D[0]-(B[0:1,1:4]*U*D[1:4,0])[0] for D in ds]
    A=[-2*dot(c_original,D) for D in ds]
    return L,Z,A,rate,shift


def aligned():
    L,Z,A,S,J=coefficients(iv.mpf(0))
    R=iv.matrix([L[:3],[u.real for u in Z[:3]],[u.imag for u in Z[:3]]])
    assert determinant(iv,R).real>iv.mpf(39)/100
    multipliers=solve(R.T,iv.matrix(A[:3]))
    eta,gamma1,gamma2=list(multipliers)
    chi=A[3]-eta*L[3]-gamma1*Z[3].real-gamma2*Z[3].imag
    cap0=-eta*J+S*(gamma1**2+gamma2**2)/4
    assert chi<-iv.mpf(23)/100 and cap0>iv.mpf(52)/1000
    hcrit=cap0/(-chi)
    assert iv.mpf(226)/1000<hcrit<iv.mpf(228)/1000
    for h in [-iv.mpf(1)/8,iv.mpf(0),iv.mpf(1)/8]:
        # The optimizing tangent solves all three real equations at once.
        u=solve(R,iv.matrix([-J-h*L[3], S*gamma1/2-h*Z[3].real, S*gamma2/2-h*Z[3].imag]))
        D=tangent(*list(u),h)
        B,P,_,_,_=block(iv.mpf(0))
        zR=D[0]-(B[0:1,1:4]*inverse(iv,P)*D[1:4,0])[0]
        assert -2*dot(c_original,D)-(zR.real**2+zR.imag**2)/S>iv.mpf(23)/1000
    assert cap0+chi/4 < -iv.mpf(5)/1000
    print("PASS aligned endpoint: optimal h threshold in (226/1000,228/1000); both signs and zero attach")
    print("PASS rejecting control h=1/4: even optimal first-order Schur slack is below -5/1000")


def tilted():
    L,Z,A,rate,shift=coefficients(iv.mpf(1))
    assert L[1]>iv.mpf(58)/100
    # For any finite h, take a=-1/10, c=0 and solve linearly for b.
    # The b and h basis tangents contribute exactly zero to A by real c_original.
    assert -A[0]/10>iv.mpf(87)/1000
    print("PASS tilted endpoint: every finite h attaches by linear solve, slack rate > 87/1000")


if __name__=="__main__":
    aligned()
    tilted()
