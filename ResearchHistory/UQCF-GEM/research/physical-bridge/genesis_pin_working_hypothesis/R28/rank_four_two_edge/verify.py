"""Replay the two-edge rank-four certificate. Requires mpmath."""
from itertools import combinations

from mpmath import iv, mp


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


def contact(ctx, co, v, c, side=1):
    ell,k,p,q,s,t,ya,yb,za,zb,alpha2,B,Q,z,Lyz = co
    left = ctx.mpf(1)/8
    span = B.real/(-B.imag)-left
    kap = left+v*span
    d = 16*v*span/(1+kap*kap)
    u = ctx.mpc(1+d,8-d*kap)
    ab = u/9
    pivot = 1-ctx.mpf(65)/81-abs(za)**2-abs(zb)**2+2*(za*ab*conj(ctx,zb)).real
    assert pivot > 0
    h00 = (1-ctx.mpf(65)/81)/pivot
    h10 = (-conj(ctx,za)+ab*conj(ctx,zb))/pivot
    h20 = (-conj(ctx,zb)+conj(ctx,ab)*conj(ctx,za))/pivot
    j = q*h00+ell*(h10+h20)
    A = p-q*s/t
    S = t*t*k**4*(1-8*alpha2*kap)/(32*pivot)
    ebar = ctx.mpf(2)/3*(1-v)*(B.real+B.imag/8)
    g = c*ebar
    delta = d*g
    m = 1-6*c*(Lyz-delta)

    # Rank-one Schur block amounts to a circle in the scaled coordinates.
    cx, cy = A*S+g*j.real, g*j.imag
    rr = S*(A*A*S+2*g*(A*j.real+s/t)-d*g*g*h00)
    L, b = 2*p+Q.real-q*delta, -Q.imag
    nx, ny = L-2*d*cx, b-2*d*cy
    nn = nx*nx+ny*ny
    projection = ebar*m/6-L*cx-b*cy+d*(cx*cx+cy*cy+rr)
    determinant = rr*nn-projection*projection
    assert S > 0 and rr > 0 and ny > 0 and m > 0
    if not determinant > 0:
        return None
    spread = ctx.sqrt(determinant)
    x = cx+(projection*nx-side*spread*ny)/nn
    y = cy+(projection*ny+side*spread*nx)/nn
    w = -d*ctx.mpc(x,y)
    h_loss = d*(2*p*x-d*(x*x+y*y))
    return u,w,delta,h_loss,delta*(2*z-delta),determinant


def certify():
    iv.dps = 72
    co = calibration(iv)
    assert co[11].imag < 0 and co[11].real/(-co[11].imag) > iv.mpf(1)/8
    configs = [
        (30, 99, 1142, 1130),
        (60, 71, 1185, 1176),
    ]
    for denominator, peak_bound, aggregate_bound, witness_floor in configs:
        c = iv.mpf(1)/denominator
        peak = iv.mpf(peak_bound)/10000
        total = iv.mpf(aggregate_bound)/100000
        pending = [(0, 1)]
        accepted = 0
        while pending:
            n, N = pending.pop()
            v = iv.mpf([n,n+1])/N
            if N >= 128:
                try:
                    enclosure = contact(iv,co,v,c)
                except AssertionError:
                    enclosure = None
                if enclosure is not None:
                    _,_,_,loss_h,loss_z,_ = enclosure
                    if loss_h < peak and loss_z < peak and loss_h+loss_z < total:
                        accepted += 1
                        continue
            assert N < 16384, (denominator,n,N)
            pending.extend(((2*n,2*N),(2*n+1,2*N)))
        witness = contact(iv,co,iv.mpf(851)/2048,c)
        h,z = witness[3:5]
        assert h+z > iv.mpf(witness_floor)/100000
        assert total < iv.mpf(1247922)/10**8
        if denominator == 30:
            assert z > iv.mpf(976)/100000
        print(f"PASS c=1/{denominator}, {accepted} dyadic cells: each loss < {peak_bound}/10000,"
              f" aggregate < {aggregate_bound}/100000 and witness > {witness_floor}/100000")


def direct():
    # Independent full-matrix identities, without using the Schur determinant to infer rank.
    mp.dps = 75
    co = calibration(mp)
    ell,k,p,q,s,t,ya,yb,za,zb,alpha2,B,Q,z,Lyz = co
    tol = mp.mpf("1e-62")

    def gram(u,w,delta):
        return mp.matrix([[1,p+w,q,ell,ell],
                          [p+w.conjugate(),1,z-delta,ya,yb],
                          [q,z-delta,1,za,zb],
                          [ell,ya.conjugate(),za.conjugate(),1,u/9],
                          [ell,yb.conjugate(),zb.conjugate(),u.conjugate()/9,1]])

    def trace(G, power):
        product = G**power
        return sum(product[k,k].real for k in range(5))

    origin = gram(mp.mpc(1,8),mp.mpc(0),mp.mpf(0))
    nodes = [mp.mpf(i)/12 for i in range(13)] + [mp.mpf(851)/2048]
    for c in [mp.mpf(1)/30,mp.mpf(1)/60]:
        for v in nodes:
            u,w,delta,loss_h,loss_z,_ = contact(mp,co,v,c)
            G = gram(u,w,delta)
            eig = mp.eighe(G,eigvals_only=True)
            assert min(eig) >= -tol
            assert sum(value > tol for value in eig) == (3 if v == 0 else 4)
            assert abs(trace(G,3)-trace(origin,3)) < tol
            assert abs(trace(origin,2)-trace(G,2)-2*(loss_h+loss_z)) < tol
            for j,l in combinations(range(5),2):
                if (j,l) not in {(0,1),(1,2)}:
                    assert abs(abs(G[j,l])**2-abs(origin[j,l])**2) < tol
            if 0 < v < 1:
                assert trace(gram(u,0,0),3) > trace(origin,3)+tol
                assert abs(trace(gram(u,w,0),3)-trace(origin,3)) > tol
                other = contact(mp,co,v,c,-1)
                assert other[1].real < w.real
                assert abs(trace(gram(*other[:3]),3)-trace(origin,3)) < tol
            order = [4,2,0,3,1]
            flipped = mp.matrix([[G[i,j].conjugate() for j in order] for i in order])
            assert abs(trace(flipped,3)-trace(G,3)) < tol
            assert max(abs(a-b) for a,b in zip(eig,mp.eighe(flipped,eigvals_only=True))) < tol

    v = mp.mpf(851)/2048
    u,w,_,loss,_,_ = contact(mp,co,v,mp.mpf(0))
    assert mp.mpf("0.01247922") < loss < mp.mpf("0.01248000")
    assert abs(trace(gram(u,w,0),3)-trace(origin,3)) < tol
    print("PASS 28 direct matrices: ranks 3 then 4, cubic and quadratic identities, eight fidelities,")
    print("     alternate intersection, omitted correction, permutation/conjugation and c=0 control")


if __name__ == "__main__":
    certify()
    direct()
