"""Deterministic interval certificate for two-edge continuation."""
from itertools import combinations
import mpmath as mp
from mpmath import iv

# Calibration as in ref307.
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



def geometry(ctx, branch):
    ell,k,p,q,s,t,ya,yb,za,zb,x,B,Q=chart(ctx)
    conj=lambda z:ctx.mpc(z.real,-z.imag)
    J=ctx.mpf(5)/4
    c=ctx.mpf(1)/30
    z=p*q+s*t
    L12=2*z+q*p+(za*conj(ya)+zb*conj(yb)).real
    left=ctx.mpf(1)/8
    span=B.real/(-B.imag)-left
    kap=left+branch*span
    d=16*branch*span/(1+kap*kap)
    u=ctx.mpc(1+d,8-d*kap)
    K=u/9
    D=1-ctx.mpf(65)/81-abs(za)**2-abs(zb)**2+2*(za*K*conj(zb)).real
    H00=(1-ctx.mpf(65)/81)/D
    bp=(-conj(za)+K*conj(zb))/D
    cp=(-conj(zb)+conj(K)*conj(za))/D
    j=q*H00+ell*(bp+cp)
    A=p-q*s/t
    S=t*t*k**4*(1-8*x*kap)/(32*D)
    eb=ctx.mpf(2)/3*(1-branch)*(B.real+B.imag/8)
    E=d*eb
    delta=E*c
    m=1-6*c*(L12-delta)
    L=2*p+Q.real-q*delta-Q.imag/2
    rad=L*L-2*J*E*m/3
    ratio=m/(3*(L+ctx.sqrt(rad)))
    eta=E*ratio
    assert L>0 and 2*p-J*eta>0 and 2*z-delta>0
    direction=ctx.mpc(1,ctx.mpf(1)/2)
    margin=2*S*(c*s/t+A*ratio)-eb*(S*d*c*c*H00+abs(c*j-ratio*direction)**2)
    return D,S,m,rad,margin,(eta*(2*p-J*eta),delta*(2*z-delta)),u,-eta*direction,delta

def certificate():
    iv.dps=70
    N=128
    best=iv.mpf(0)
    least=iv.mpf(1)
    for i in range(N):
        b=iv.mpf([i,i+1])/N
        D,S,m,rad,margin,loss,*_=geometry(iv,b)
        assert D>0 and S>0 and m>0 and rad>0 and margin>0,(i,D,S,m,rad,margin)
        best=max(best,*(x.b for x in loss))
        least=min(least,margin.a)
    assert best < iv.mpf(10001)/10**6 and least > iv.mpf(78)/10**4
    print("PASS 128 closed cells: max two-edge loss < 0.010001; scaled Schur determinant > 0.0078")

def direct():
    mp.mp.dps=70
    ell,k,p,q,s,t,ya,yb,za,zb,x,B,Q=chart(mp)
    z=p*q+s*t
    def gram(u,w,delta):
        return mp.matrix([[1,p+w,q,ell,ell],[p+w.conjugate(),1,z-delta,ya,yb],[q,z-delta,1,za,zb],
                          [ell,ya.conjugate(),za.conjugate(),1,u/9],[ell,yb.conjugate(),zb.conjugate(),u.conjugate()/9,1]])
    def tr(G,degree):
        Q=G**degree
        return sum(Q[i,i] for i in range(5)).real
    def rank(G):
        vals=mp.eighe(G,eigvals_only=True)
        assert min(vals)>-mp.mpf("1e-60")
        return sum(v>mp.mpf("1e-60") for v in vals)
    def eq(a,b):
        assert abs(a-b)<mp.mpf("1e-59")
    start=gram(mp.mpc(1,8),mp.mpc(0),0)
    for b in [mp.mpf(i)/12 for i in range(13)]+[mp.mpf("1e-15"),1-mp.mpf("1e-15")]:
        D,S,m,rad,margin,loss,u,w,d=geometry(mp,b)
        G=gram(u,w,d)
        eq(tr(G,3),tr(start,3))
        assert rank(G)==(3 if b==0 else 4 if b==1 else 5)
        for i,j in combinations(range(5),2):
            if (i,j) not in [(0,1),(1,2)]:
                eq(abs(G[i,j])**2,abs(start[i,j])**2)
        eq(tr(start,2)-tr(G,2),2*sum(loss))
        if 0<b<1:
            assert min(loss)>0 and tr(gram(u,w,0),3)>tr(start,3)
        order=[4,2,0,3,1]
        Gc=mp.matrix([[G[i,j].conjugate() for j in order] for i in order])
        assert rank(Gc)==rank(G)
        eq(tr(Gc,3),tr(G,3))
    print("PASS 15 direct Gram matrices, ranks 3 then 5 then 4, cubic, eight other fidelities, conjugation and second-edge deletion")

if __name__=="__main__":
    certificate()
    direct()
