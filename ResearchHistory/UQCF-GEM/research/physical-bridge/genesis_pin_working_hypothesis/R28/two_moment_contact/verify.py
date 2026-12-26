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


def geometry(data, r):
    p,q,z,ratio,ell,ya,yb,za,zb,u,pivot,H,j,A,sigma,e,Q,K = data
    a,b = Q.real-q*r,-Q.imag
    nn = a*a+b*b
    dist = e-K*r-a*p
    rad = p*p+2*z*r-r*r
    discr = nn*rad-dist*dist
    return a,b,nn,dist,discr


def point(ctx, data, r, side):
    p,q,z,ratio,ell,ya,yb,za,zb,u,pivot,H,j,A,sigma,e,Q,K = data
    a,b,nn,dist,disc = geometry(data,r)
    beta = ctx.sqrt(disc)
    x = p+(dist*a-side*beta*b)/nn
    y = (dist*b+side*beta*a)/nn
    determinant = (2*sigma*r*ratio+2*A*sigma*x-sigma*r*r*H
                   -abs(ctx.mpc(-x,-y)+r*j)**2)
    return x,y,determinant


def gram(data, x, y, r, other=None):
    p,q,z,ratio,ell,ya,yb,za,zb,u,*_ = data
    if other is not None:
        u = other
    hy = mp.mpc(p-x,-y)
    yz = z-r
    return mp.matrix([[1,hy,q,ell,ell],[hy.conjugate(),1,yz,ya,yb],
                      [q,yz,1,za,zb],[ell,ya.conjugate(),za.conjugate(),1,u],
                      [ell,yb.conjugate(),zb.conjugate(),u.conjugate(),1]])


def exclusion():
    iv.dps = 70
    data = fixture(iv,iv.mpf(851)/2048)
    z,pivot,sigma = data[2],data[10],data[14]
    assert pivot > 0 and sigma > 0 and -data[16].imag > 0
    left,right = -iv.mpf(1)/80,iv.mpf(2)
    assert left < z-1 and right > z+1
    excluded_by_circle = excluded_by_psd = 0
    pending = [(0,1)]
    while pending:
        i,n = pending.pop()
        cell = left+(right-left)*iv.mpf([i,i+1])/n
        a,b,nn,dist,disc = geometry(data,cell)
        if disc < 0:
            excluded_by_circle += 1
            continue
        if nn > 0:
            p,q,z,ratio,ell,ya,yb,za,zb,u,pivot,H,j,A,sigma,e,Q,K = data
            spread = iv.sqrt(iv.mpf([max(disc.a,iv.mpf(0)),disc.b]))
            dets = []
            for side in (-1,1):
                x = p+(dist*a-side*spread*b)/nn
                y = (dist*b+side*spread*a)/nn
                dets.append(2*sigma*cell*ratio+2*A*sigma*x-sigma*cell*cell*H
                            -abs(iv.mpc(-x,-y)+cell*j)**2)
            if all(det < -iv.mpf(1)/100 for det in dets):
                excluded_by_psd += 1
                continue
        assert n < 16384, (i,n)
        pending.extend(((2*i,2*n),(2*i+1,2*n)))
    print(f"PASS full real interval: {excluded_by_circle} no-circle leaves,"
          f" {excluded_by_psd} leaves with both conditional Schur det < -1/100")


def direct():
    mp.dps = 70
    data = fixture(mp,mp.mpf(851)/2048)
    origin = gram(data,0,0,0,mp.mpc(1,8)/9)
    baseline = gram(data,0,0,0)
    def tr(G,k):
        H = G**k
        return sum(H[i,i].real for i in range(5))
    tol = mp.mpf("1e-60")
    assert abs(tr(origin,2)-tr(baseline,2)) < tol
    assert abs(tr(baseline,3)-tr(origin,3)-6*data[15]) < tol
    assert min(mp.eighe(baseline,eigvals_only=True)) >= -tol
    for r in (0, mp.mpf(1)/100, -mp.mpf(1)/100):
        for side in (-1,1):
            x,y,det = point(mp,data,r,side)
            G = gram(data,x,y,r)
            assert abs(tr(G,2)-tr(origin,2)) < tol
            assert abs(tr(G,3)-tr(origin,3)) < tol
            assert min(mp.eighe(G,eigvals_only=True)) < 0
            assert abs(mp.det(G).real-data[10]*det) < tol
            perm = [4,2,0,3,1]
            H = mp.matrix([[G[i,j].conjugate() for j in perm] for i in perm])
            assert abs(tr(G,3)-tr(H,3)) < tol
            assert abs(tr(G,2)-tr(H,2)) < tol
    assert abs(tr(origin,2)-tr(gram(data,0,0,0,mp.mpc(1,8)/9),2)) < tol
    print("PASS six direct controls: both moments, negative eigenvalue, determinant factor,"
          " relabeling/conjugation and uncorrected baseline/identity")


if __name__ == "__main__":
    exclusion()
    direct()
