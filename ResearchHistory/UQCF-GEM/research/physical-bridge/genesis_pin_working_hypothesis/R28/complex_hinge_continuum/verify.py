"""Outward interval certificate and separate finite matrix controls.

Python 3, mpmath and SymPy. The continuum claim uses only the certificate
and analytic proof. The direct matrix controls use deterministic nodes.
"""
from itertools import combinations

import mpmath as mp
from mpmath import iv
import sympy as sy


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


def interval_certificate():
    iv.dps = 75
    ell,k,p,q,s,t,y_a,y_b,z_a,z_b,x,B,Q = chart(iv)
    frac = lambda n,d: iv.mpf(n)/d
    J = frac(5,4)
    L = 2*p + Q.real - Q.imag/2
    R = iv.sqrt(iv.mpf(65))
    emax = frac(2,3)*(B.imag+8*B.real)**2/(R*abs(B)+B.real-8*B.imag)
    disc = iv.sqrt(L*L-2*J*emax/3)
    end = B.real/(-B.imag)
    rho_min = 1-8*x*end
    A = p-q*s/t
    d_upper = 1-frac(65,81)-abs(z_a)**2-abs(z_b)**2+2*R*abs(z_a)*abs(z_b)/9
    assert B.imag < 0 and end > frac(1,8)
    assert B.real+B.imag/8 < frac(11794,100000)
    assert L > frac(121787,100000) and disc > frac(116554,100000)
    assert A > frac(16069,100000) and rho_min > frac(29864,100000)
    assert d_upper < frac(16111,100000)
    lhs = 2*J*frac(11794,100000)/(9*(frac(121787,100000)+frac(116554,100000)))
    rhs = 2*frac(16069,100000)*frac(15,16)*frac(64,81)*frac(29864,100000)/(32*frac(16111,100000))
    assert lhs < frac(13746,10**6) < frac(13789,10**6) < rhs
    eta = emax/(3*(L+disc))
    assert 0 < eta < p/J
    peak = eta*(2*p-J*eta)
    assert frac(16096321,10**9) < peak < frac(16096322,10**9)
    assert frac(16096322,10**9) < frac(17179003,10**9)
    sigma,a,e,beta = sy.symbols("sigma a eta beta", real=True)
    off = a*sigma-e+sy.I*beta*e
    block = sy.Matrix([[sigma,off],[sy.conjugate(off),a*a*sigma]])
    assert sy.expand(block.det()-e*(2*a*sigma-(1+beta*beta)*e)) == 0
    print("PASS uniform scaled Schur margin: 0.013746 < 0.013789")
    print("PASS exact peak bracket: 0.016096321 < max loss < 0.016096322")


def direct_controls():
    mp.mp.dps = 80
    ell,k,p,q,s,t,ya,yb,za,zb,x,B,Q = chart(mp)
    start = mp.mpc(1,8)
    left,right = mp.mpf(1)/8,B.real/(-B.imag)

    def gram(u):
        return mp.matrix([[1,p,q,ell,ell],
                          [p,1,p*q+s*t,ya,yb],
                          [q,p*q+s*t,1,za,zb],
                          [ell,ya.conjugate(),za.conjugate(),1,u/9],
                          [ell,yb.conjugate(),zb.conjugate(),u.conjugate()/9,1]])

    def trace_power(G, exponent):
        power = G**exponent
        return sum(power[i,i] for i in range(5)).real

    def close(a,b):
        assert abs(a-b) < mp.mpf("1e-66")

    def remaining_rank(G):
        eig = mp.eighe(G,eigvals_only=True)
        assert min(eig) > -mp.mpf("1e-62")
        return sum(v>mp.mpf("1e-62") for v in eig)

    base = gram(start)
    self_check_J = mp.mpf(5)/4
    L = 2*p+Q.real-Q.imag/2
    wrong_L = 2*p+Q.real+Q.imag/2
    real_L = 2*p+Q.real
    nodes = [left+(right-left)*j/16 for j in range(17)]
    nodes += [left+(right-left)*mp.mpf("1e-18"),right-(right-left)*mp.mpf("1e-18")]
    for j,kap in enumerate(nodes):
        chord = (16*kap-2)/(1+kap*kap)
        G0 = gram(start+chord*(1-mp.j*kap))
        E = trace_power(G0,3)-trace_power(base,3)
        eta = E/(3*(L+mp.sqrt(L*L-2*self_check_J*E/3)))
        change = -eta*(1+mp.j/2)
        G = G0.copy()
        G[0,1] += change
        G[1,0] += change.conjugate()
        assert remaining_rank(G) == (3 if j==0 else 4 if j==16 else 5)
        close(trace_power(G,3),trace_power(base,3))
        for u,v in combinations(range(5),2):
            if (u,v)!=(0,1):
                close(abs(G[u,v])**2,abs(base[u,v])**2)
        drop = p*p-abs(G[0,1])**2
        close(trace_power(base,2)-trace_power(G,2),2*drop)
        shuffled = [4,2,0,3,1]
        equiv = mp.matrix([[G[u,v].conjugate() for v in shuffled] for u in shuffled])
        assert remaining_rank(equiv)==remaining_rank(G)
        close(trace_power(equiv,3),trace_power(G,3))
        if j in (0,16):
            assert max(abs(G[u,v]-G0[u,v]) for u in range(5) for v in range(5)) < mp.mpf("1e-66")
        else:
            real_eta = E/(3*(real_L+mp.sqrt(real_L*real_L-2*E/3)))
            wrong_eta = E/(3*(wrong_L+mp.sqrt(wrong_L*wrong_L-2*self_check_J*E/3)))
            assert 0 < drop < real_eta*(2*p-real_eta)
            assert drop < wrong_eta*(2*p-self_check_J*wrong_eta)
            assert trace_power(G0,3)>trace_power(base,3)
    close(trace_power(base.copy(),3),trace_power(base,3))
    print("PASS 19 direct matrix nodes including near-endpoint controls, ranks, invariants, handedness and identity")


if __name__ == "__main__":
    interval_certificate()
    direct_controls()
