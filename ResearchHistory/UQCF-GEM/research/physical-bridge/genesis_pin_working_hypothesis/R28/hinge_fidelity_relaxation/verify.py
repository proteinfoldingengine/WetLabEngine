"""Uniform interval margins and independent sampled Gram replay for ref305."""
from itertools import combinations
import mpmath as mp
from mpmath import iv
import sympy as sy


def constants(m):
    one = m.mpf(1)
    l, k = one/3, m.sqrt(8)/3
    p, q = one/12+2*m.sqrt(2)/9, one/4
    s, t = m.sqrt(1-p*p), m.sqrt(1-q*q)
    c, d, r, R = l*p/(k*s), l*q/(k*t), q/(k*s), p/(k*t)
    j = c*c+d*d
    f = (j+r*r-R*R)/(2*j)
    g = m.sqrt(r*r/j-f*f)
    alpha = m.mpc(-c+f*c+g*d, f*d-g*c)
    beta = m.mpc(-alpha.imag,alpha.real)
    return l,k,p,q,s,t,alpha,beta


def interval_certificate():
    iv.dps = 75
    l,k,p,q,s,t,alpha,beta = constants(iv)
    ya,yb = p*l+s*k*alpha,p*l+s*k*beta
    za,zb = q*l+t*k*alpha,q*l+t*k*beta
    B = l*l+iv.mpc(yb.real,-yb.imag)*ya+iv.mpc(zb.real,-zb.imag)*za
    br,bi = B.real,B.imag
    x = abs(alpha)**2
    A = p-q*s/t
    L = 2*p+q*(p*q+s*t)+l*(ya.real+yb.real)
    radius = iv.sqrt(iv.mpf(65))
    E = (iv.mpf(2)/3)*(bi+8*br)**2/(radius*abs(B)+br-8*bi)
    D_z_upper = 1-iv.mpf(65)/81-abs(za)**2-abs(zb)**2+2*radius*abs(zb)*abs(za)/9
    rho_min = 1-8*x*br/(-bi)
    ratio = lambda n,d: iv.mpf(n)/d
    assert A > ratio(16,100)
    assert rho_min > ratio(29,100)
    assert L > ratio(114,100)
    assert E < ratio(15,100)
    assert br+bi/8 < ratio(119,1000)
    assert D_z_upper < ratio(17,100)
    assert 2*ratio(119,1000)/(9*(ratio(114,100)+ratio(109,100))) < ratio(12,1000)
    assert 2*ratio(16,100)*ratio(15,16)*ratio(64,81)*ratio(29,100)/(32*ratio(17,100)) > ratio(12,1000)
    eta = E/(3*(L+iv.sqrt(L*L-2*E/3)))
    drop = eta*(2*p-eta)
    assert ratio(17179003,10**9) < drop < ratio(17179004,10**9)
    v,w,h = sy.symbols("sigma coefficient eta",real=True)
    assert sy.expand(sy.Matrix([[v,w*v-h],[w*v-h,w*w*v]]).det()-h*(2*w*v-h))==0
    print("PASS uniform factored margin and 0.017179003 < peak < 0.017179004")


def direct_replay():
    mp.mp.dps=70
    l,k,p,q,s,t,alpha,beta = constants(mp)
    x=abs(alpha)**2
    def gram(u):
        zeta=(u-(1+8*mp.j*x))/(8*(1-x))
        V=mp.matrix([[1,p,q,l,l],[0,s,t,k*alpha,k*beta],
                     [0,0,0,k*mp.sqrt(1-x),k*mp.sqrt(1-x)*zeta],
                     [0,0,0,0,k*mp.sqrt(1-x)*mp.sqrt(max(0,1-abs(zeta)**2))]])
        return V.H*V
    def tr3(G):
        cube=G**3
        return mp.re(sum(cube[i,i] for i in range(5)))
    def close(a,b):
        assert abs(a-b)<mp.mpf("1e-60")
    def mins(G):
        return mp.eighe(G,eigvals_only=True)
    u0=1+8*mp.j
    start=gram(u0)
    B=sum(start[4,j]*start[j,3] for j in range(3))
    K0,K1=mp.mpf(1)/8,B.real/(-B.imag)
    for j in range(17):
        K=K0+(K1-K0)*j/16
        u=u0+(16*K-2)/(1+K*K)*(1-mp.j*K)
        G=gram(u)
        E=tr3(G)-tr3(start)
        Q=mp.re(sum(G[1,j]*G[j,0] for j in (2,3,4)))
        eta=E/(3*(2*p+Q+mp.sqrt((2*p+Q)**2-2*E/3)))
        G[0,1]=G[1,0]=p-eta
        rank=sum(z>mp.mpf("1e-55") for z in mins(G))
        assert rank==(3 if j==0 else 4 if j==16 else 5)
        close(tr3(G),tr3(start))
        for a,b in combinations(range(5),2):
            if (a,b)!=(0,1):
                close(abs(G[a,b])**2,abs(start[a,b])**2)
        if 0<j<16:
            wrong=gram(u)
            wrong[0,2]=wrong[2,0]=q-eta
            assert mins(wrong)[0]<0
    print("PASS direct Gram ranks 3→5→4, cubic, all nine fidelities, and wrong-edge rejection")


if __name__=="__main__":
    interval_certificate()
    direct_replay()
