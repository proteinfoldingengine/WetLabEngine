"""Independent full-matrix control and norm-premise removal."""
from fractions import Fraction
from mpmath import iv, mp
from calibration import fixture, conj, determinant, trace

def gram(ctx, B, g):
    return ctx.matrix([[B[i,j] if i<4 and j<4 else g[i] if i<4 else
                        conj(ctx,g[j]) if j<4 else 1 for j in range(5)] for i in range(5)])

def fixture_gram(ctx, v):
    p,q,z,_,ell,ya,yb,za,zb,u,*_ = fixture(ctx,v)
    B=ctx.matrix([[1,q,ell,ell],[q,1,za,zb],[ell,conj(ctx,za),1,u],
                   [ell,conj(ctx,zb),conj(ctx,u),1]])
    return B,ctx.matrix([p,z,conj(ctx,ya),conj(ctx,yb)])

def check_no_norm():
    iv.dps=55
    B,g=fixture_gram(iv,iv.mpf(7)/8)
    B0,g0=fixture_gram(iv,iv.mpf(0))
    G0=gram(iv,B0,g0)
    residuals=[]
    for coords in [(-1342,-1653,-1611,1155),(7846,6955,3021,1323)]:
        a,b,c,d=coords
        h=iv.matrix([iv.mpc(a,c)/10000,iv.mpc(b,d)/10000,(iv.mpc(3,-4)/5)*g[2],g[3]])
        G=gram(iv,B,h)
        assert all(determinant(iv,G[:k,:k]).real>0 for k in range(1,6))
        residuals.append(trace(G**3)-trace(G0**3))
    assert residuals[0] < -5 and residuals[1] > iv.mpf(4)/5
    print("PASS dropping quadratic retention: two exact PD controls straddle the target cubic at the forbidden phase")

def check_full():
    import json
    from pathlib import Path
    mp.dps=60
    v=mp.mpf(7)/8
    B,g=fixture_gram(mp,v)
    B0,g0=fixture_gram(mp,mp.mpf(0))
    G0=gram(mp,B0,g0)
    original=json.loads(Path(__file__).with_name('wide_coeff.json').read_text())[-1][1]
    alt=[-915240,-1157440,-750050,-241990]
    for i,row in enumerate((original,alt)):
        A,C,D,H=[mp.mpf(c)/1000000 for c in row]
        x=g[:2,0]
        u=mp.matrix([-A*x[1]+mp.j*C,A*x[0]+mp.j*D])
        scale=mp.sqrt((u.H*u)[0].real/(x.H*x)[0].real)
        def matrix(r):
            t=v*(1-v)*r
            angle=2*mp.atan(t*scale)
            site=mp.cos(angle)*x+mp.sin(angle)*u/scale
            return gram(mp,B,mp.matrix([*site,g[2]*mp.exp(2*mp.j*mp.atan(H*t)),g[3]]))
        rt=mp.findroot(lambda r: trace(matrix(r)**3)-trace(G0**3),(mp.mpf('.98'),mp.mpf('1.02')))
        G=matrix(rt); tol=mp.mpf("1e-50")
        for power in (2,3):
            assert abs(trace(G**power)-trace(G0**power))<tol
        assert mp.eighe(G,eigvals_only=True)[0]>0
        phase=G[2,4]/g[2]
        assert phase.imag<0
        assert (phase.real<mp.mpf(3)/5) if i==0 else (phase.real>mp.mpf(3)/5)
        order=[4,1,2,0,3]
        D=mp.diag([mp.j,-1,1,-mp.j,1])
        P=mp.matrix([[G[k,l] for l in order] for k in order])
        U=D*P*D.H
        assert abs(trace(U**3)-trace(G0**3))<tol
        assert abs(U[2,0]/(D[2,2]*g[2]/D[0,0])-phase)<tol
    print("PASS full-Gram trace, eigenvalue, permutation and rephase controls for both sides of the phase cut")

if __name__=='__main__':
    check_full()
    check_no_norm()
