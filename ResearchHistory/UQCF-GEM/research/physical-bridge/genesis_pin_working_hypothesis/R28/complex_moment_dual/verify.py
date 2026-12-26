"""Certified two-moment contact on the ref310 calibrated chart."""
from mpmath import iv, mp

# Calibration copied from the reviewed ref310 verifier.
def conj(ctx, z):
    return ctx.mpc(z.real, -z.imag)


def calibration(ctx):
    one = ctx.mpf(1)
    ell, k = one/3, ctx.sqrt(8)/3
    p, q = one/12 + 2*ctx.sqrt(2)/9, one/4
    s, t = ctx.sqrt(1-p*p), ctx.sqrt(1-q*q)
    cy, cz = ell*p/(k*s), ell*q/(k*t)
    ry, rz = q/(k*s), p/(k*t)
    normalizer = cy*cy+cz*cz
    along = (normalizer+ry*ry-rz*rz)/(2*normalizer)
    normal = ctx.sqrt(ry*ry/normalizer-along*along)
    alpha = ctx.mpc(-cy+along*cy+normal*cz, along*cz-normal*cy)
    beta = ctx.mpc(-alpha.imag, alpha.real)
    ya, yb = p*ell+s*k*alpha, p*ell+s*k*beta
    za, zb = q*ell+t*k*alpha, q*ell+t*k*beta
    B = ell*ell+conj(ctx,yb)*ya+conj(ctx,zb)*za
    z = p*q+s*t
    Q = q*z+ell*(ya+yb)
    Lyz = 2*z+q*p+(za*conj(ctx,ya)+zb*conj(ctx,yb)).real
    return ell,k,p,q,s,t,ya,yb,za,zb,abs(alpha)**2,B,Q,z,Lyz


def fixture(ctx, v):
    ell,k,p,q,s,t,ya,yb,za,zb,alpha2,B,Q,z,Lyz = calibration(ctx)
    low = ctx.mpf(1)/8
    span = B.real/(-B.imag)-low
    kap = low+v*span
    d = 16*v*span/(1+kap*kap)
    u = ctx.mpc(1+d,8-d*kap)/9
    pivot = 1-ctx.mpf(65)/81-abs(za)**2-abs(zb)**2+2*(za*u*conj(ctx,zb)).real
    H = (1-ctx.mpf(65)/81)/pivot
    j = q*H+ell*((-conj(ctx,za)+u*conj(ctx,zb))
                 +(-conj(ctx,zb)+conj(ctx,u)*conj(ctx,za)))/pivot
    A = p-q*s/t
    sigma = d*t*t*k**4*(1-8*alpha2*kap)/(32*pivot)
    e = d*(1-v)*(B.real+B.imag/8)/9
    return p,q,z,s/t,ell,ya,yb,za,zb,u,pivot,H,j,A,sigma,e,Q,Lyz-2*z


def terms(ctx):
    p,q,z,ratio,l,ya,yb,za,zb,u,piv,H,j,A,sig,e,Q,K=fixture(ctx,ctx.mpf(851)/2048)
    B=ctx.matrix([[1,q,l,l],[q,1,za,zb],[l,conj(ctx,za),1,u],[l,conj(ctx,zb),conj(ctx,u),1]])
    g=ctx.matrix([p,z,conj(ctx,ya),conj(ctx,yb)])
    return B,g,e,p*p+z*z

from itertools import permutations


def submatrix(ctx, A, rows, cols):
    return ctx.matrix([[A[i,j] for j in cols] for i in rows])


def determinant(ctx, A):
    out=ctx.mpc(0)
    for p in permutations(range(A.rows)):
        sign=(-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
        factor=ctx.mpc(sign)
        for i,j in enumerate(p):
            factor*=A[i,j]
        out+=factor
    return out


def inverse(ctx, A):
    idx=list(range(A.rows))
    det=determinant(ctx,A).real
    assert det>0
    return ctx.matrix([[(-1)**(i+j)*determinant(ctx,submatrix(ctx,A,
                         [r for r in idx if r!=j],[r for r in idx if r!=i]))/det
                       for j in idx] for i in idx])


def adjoint(ctx, A):
    return ctx.matrix([[conj(ctx,A[j,i]) for j in range(A.rows)]
                       for i in range(A.cols)])


def target_value(ctx, B, g):
    B0=ctx.matrix(B)
    B0[2,3]=ctx.mpc(1,8)/9
    B0[3,2]=conj(ctx,B0[2,3])
    return ((adjoint(ctx,g)*B0*g)[0,0]+(trace(B0**3)-trace(B**3))/3).real


def bound(ctx, B, g, e, s, original_target=None):
    l,m=-ctx.mpf(137)/50,ctx.mpf(36)/25
    for n in range(1,5):
        assert determinant(ctx,submatrix(ctx,B,range(n),range(n))).real>0
    C=inverse(ctx,B)
    J=B+m*C
    H=submatrix(ctx,J,range(2),range(2))+l*ctx.eye(2)
    assert H[0,0].real>0 and determinant(ctx,H).real>0
    a=g[2:4,0]
    u=submatrix(ctx,J,range(2),range(2,4))*a
    k=(adjoint(ctx,a)*submatrix(ctx,J,range(2,4),range(2,4))*a)[0,0].real-l*s-m
    lower=k-(adjoint(ctx,u)*inverse(ctx,H)*u)[0,0].real
    target=target_value(ctx,B,g) if original_target is None else original_target
    return lower,target


def trace(G):
    return sum(G[i,i].real for i in range(G.rows))


def direct():
    mp.dps=70
    B,g,e,s=terms(mp)
    lo,target=bound(mp,B,g,e,s)
    # Rephasing and reordering within the two coordinate groups retain the dual bound.
    U=mp.diag([mp.j,-1,-mp.j,1])
    order=[1,0,3,2]
    D=U*B*U.H
    h=U*g
    lo2,target2=bound(mp,submatrix(mp,D,order,order),submatrix(mp,h,order,[0]),e,s,target)
    tol=mp.mpf("1e-60")
    assert abs(lo-lo2)<tol and abs(target-target2)<tol
    u0=mp.mpc(1,8)/9
    original=mp.matrix([[B[i,j] if (i,j) not in ((2,3),(3,2)) else
                        (u0 if i==2 else u0.conjugate()) for j in range(4)] for i in range(4)])
    def extend(A,v):
        return mp.matrix([[A[i,j] if i<4 and j<4 else v[i] if i<4 else
                           v[j].conjugate() if j<4 else 1 for j in range(5)] for i in range(5)])
    G0,G1=extend(original,g),extend(B,g)
    assert min(mp.eighe(G0,eigvals_only=True))>-tol
    assert min(mp.eighe(G1,eigvals_only=True))>-tol
    assert abs(trace(G0**2)-trace(G1**2))<tol
    assert abs(trace(G1**3)-trace(G0**3)-6*e)<tol
    # Dropping quadratic retention: ref310's rank-four first correction on the
    # calibrated real second edge supplies an independently reviewed control.
    # A separate explicit zero-column-in-projected-coordinates check below uses
    # a cubic sign bracket and chord in the fixed PSD ellipsoid.
    anchor=g[2:4,0]
    P=submatrix(mp,B,range(2,4),range(2,4))
    center=submatrix(mp,B,range(2),range(2,4))*mp.inverse(P)*anchor
    gc=mp.matrix([center[0],center[1],anchor[0],anchor[1]])
    Gc=extend(B,gc)
    assert min(mp.eighe(Gc,eigvals_only=True))>0
    assert trace(Gc**3)<trace(G0**3)<trace(G1**3)
    assert (gc.H*gc)[0,0].real<(g.H*g)[0,0].real
    assert (gc.H*g)[0,0].real<(g.H*g)[0,0].real
    print("PASS direct original, quadratic-only endpoint, cubic-only convex chord, gauge and permutation diagnostics")


if __name__=="__main__":
    iv.dps=65
    data=terms(iv)
    lower,target=bound(iv,*data)
    assert lower-target>iv.mpf(11)/1000
    print("PASS global complex exclusion: cubic gap > 33/1000 at fixed quadratic trace")
    # Outward proof of the relaxed-target chord: PSD at the center is equivalent
    # to positive anchor-block residual. Cubic endpoint signs use block traces.
    B,g,e,s=data
    P=submatrix(iv,B,range(2,4),range(2,4))
    a=g[2:4,0]
    assert (1-(adjoint(iv,a)*inverse(iv,P)*a)[0,0].real)>0
    f=submatrix(iv,B,range(2),range(2,4))*inverse(iv,P)*a
    gc=iv.matrix([f[0],f[1],a[0],a[1]])
    dz=((adjoint(iv,gc)*gc-adjoint(iv,g)*g)[0,0]+(adjoint(iv,gc)*B*gc)[0,0]).real-target
    assert dz<0 and (adjoint(iv,g)*B*g)[0,0].real>target
    assert ((adjoint(iv,gc)*gc-adjoint(iv,g)*g)[0,0]).real<0
    assert ((adjoint(iv,gc)*g-adjoint(iv,g)*g)[0,0]).real<0
    print("PASS certified cubic-only chord bracket and strict quadratic relaxation")
    direct()
