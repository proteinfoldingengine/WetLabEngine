"""Deterministic interval enclosure and direct controls for the sharp envelope."""
from itertools import combinations

import mpmath as mp
from mpmath import iv
import sympy as sy

# Calibration from ref306, proof 456ac64a6f5628cb6706429ee3d07e14cd1d03b7.
def chart(ctx):
    one = ctx.mpf(1)
    ell, k = one / 3, ctx.sqrt(8) / 3
    p, q = one / 12 + 2 * ctx.sqrt(2) / 9, one / 4
    s, t = ctx.sqrt(1 - p*p), ctx.sqrt(1 - q*q)
    c, v = ell*p/(k*s), ell*q/(k*t)
    r, radius = q/(k*s), p/(k*t)
    norm = c*c + v*v
    along = (norm+r*r-radius*radius)/(2*norm)
    normal = ctx.sqrt(r*r/norm-along*along)
    alpha = ctx.mpc(-c+along*c+normal*v, along*v-normal*c)
    beta = ctx.mpc(-alpha.imag, alpha.real)
    y_a, y_b = p*ell+s*k*alpha, p*ell+s*k*beta
    z_a, z_b = q*ell+t*k*alpha, q*ell+t*k*beta
    x = abs(alpha)**2
    cross = lambda value: ctx.mpc(value.real, -value.imag)
    B = ell*ell + cross(y_b)*y_a + cross(z_b)*z_a
    Q = q*(p*q+s*t) + ell*(y_a+y_b)
    return ell,k,p,q,s,t,y_a,y_b,z_a,z_b,x,B,Q



def envelope(ctx, constants, v, clamp=False):
    ell,k,p,q,s,t,ya,yb,za,zb,alpha2,B,Q = constants
    left = ctx.mpf(1)/8
    span = B.real/(-B.imag)-left
    kap = left+v*span
    chord = 16*v*span/(1+kap*kap)
    u = ctx.mpc(1+chord,8-chord*kap)
    zbar = ctx.mpc(zb.real,-zb.imag)
    pivot = 1-ctx.mpf(65)/81-abs(za)**2-abs(zb)**2+2*(za*u*zbar/9).real
    rho = 1-8*alpha2*kap
    ratio = (p-q*s/t)*t*t*k**4*rho/(32*pivot)
    D = chord*ratio
    b = -Q.imag
    C = 2*(p-D)+Q.real
    r = (1-v)*(B.real+B.imag/8)/(9*ratio)
    radical = 2*r*C+b*b-r*r
    if clamp:
        # Analytic ref305 feasibility gives 0 <= r < 2 C on the open arc.
        # The expression's true range is therefore at least b^2.
        radical = iv.mpf([max(radical.a,(b*b).a),radical.b])
    scaled_x = r*r/(r*C+b*b+b*ctx.sqrt(radical))
    return 2*(p-D)*D*scaled_x, D, scaled_x, u, r, C


def certified_bounds():
    iv.dps = 75
    co = chart(iv)
    ell,k,p,q,s,t,ya,yb,za,zb,alpha2,B,Q = co
    assert Q.real>0 and -Q.imag>0 and 0<2*(p-q*s/t)<p
    assert B.real/(-B.imag)>iv.mpf(1)/8 and B.imag<0
    threshold = iv.mpf(12480)/10**6
    # Dyadic partition refinement: every admitted leaf is below the same
    # rational ceiling. The witness is a fixed dyadic point.
    witness,*_ = envelope(iv,co,iv.mpf(851)/2048)
    assert witness > iv.mpf(1247922)/10**8
    stack = [(0,1)]
    leaves, deepest = 0, 0
    while stack:
        i,denominator=stack.pop()
        closed=iv.mpf([i,i+1])/denominator
        if denominator >= 1024:
            val,D,x,u,r,C=envelope(iv,co,closed,True)
            assert C>0 and D<p/2
            if val<threshold:
                leaves+=1
                deepest=max(deepest,denominator)
                continue
        assert denominator < 2**24
        stack.extend(((2*i,2*denominator),(2*i+1,2*denominator)))
    print("PASS 0.01247922 < exact minimax < 0.01248000")
    print(f"Dyadic cover: {leaves} accepted leaves, largest denominator {deepest}, witness 851/2048")

    e,c,b,D,x=sy.symbols("e c b D x",real=True)
    quadratic=(c*c+b*b)*x*x-2*(e*c+b*b*D)*x+e*e
    assert sy.expand((e-c*x)**2-b*b*(2*D*x-x*x)-quadratic)==0


def direct_checks():
    mp.mp.dps=75
    ell,k,p,q,s,t,ya,yb,za,zb,alpha2,B,Q=chart(mp)
    co=(ell,k,p,q,s,t,ya,yb,za,zb,alpha2,B,Q)

    def gram(u,w):
        return mp.matrix([[1,p+w,q,ell,ell],
                          [p+w.conjugate(),1,p*q+s*t,ya,yb],
                          [q,p*q+s*t,1,za,zb],
                          [ell,ya.conjugate(),za.conjugate(),1,u/9],
                          [ell,yb.conjugate(),zb.conjugate(),u.conjugate()/9,1]])

    def trace3(g):
        third=g**3
        return sum(third[i,i] for i in range(5)).real

    def rank(g):
        vals=mp.eighe(g,eigvals_only=True)
        assert min(vals)>-mp.mpf("1e-61")
        return sum(v>mp.mpf("1e-61") for v in vals)

    start=gram(mp.mpc(1,8),mp.mpc(0))
    for i in range(13):
        v=mp.mpf(i)/12
        loss,D,sx,u,r,C=envelope(mp,co,v)
        assert 0<=sx<2
        w=-D*mp.mpc(sx,mp.sqrt(sx*(2-sx)))
        G=gram(u,w)
        assert rank(G)==(3 if i==0 else 4)
        assert abs(trace3(G)-trace3(start))<mp.mpf("1e-61")
        for j,l in combinations(range(5),2):
            if (j,l)!=(0,1):
                assert abs(abs(G[j,l])**2-abs(start[j,l])**2)<mp.mpf("1e-61")
        assert abs(p*p-abs(G[0,1])**2-loss)<mp.mpf("1e-61")
        if i not in (0,12):
            assert loss>0
            assert trace3(gram(u,w.conjugate()))>trace3(start)
            assert trace3(gram(u,mp.mpc(0)))>trace3(start)
        order=[4,2,0,3,1]
        Gflip=mp.matrix([[G[m,n].conjugate() for n in order] for m in order])
        assert rank(Gflip)==rank(G)
        assert abs(trace3(Gflip)-trace3(G))<mp.mpf("1e-61")
    print("PASS direct matrices, 13 nodes, ranks 3 then 4, fidelity/cubic, conjugation and rejecting controls")


if __name__=="__main__":
    certified_bounds()
    direct_checks()
