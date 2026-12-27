"""Direct Gram and independent three-cycle check for the phase-only certificate."""
from mpmath import mp,iv
from calibration import fixture, terms, determinant, bound
from certify import table,wide
mp.dps=55
iv.dps=55
B0,g0,_,_=terms(mp)
B0[2,3],B0[3,2]=mp.mpc(1,8)/9,mp.mpc(1,-8)/9

def gram(B,g):
    return mp.matrix([[B[i,j] if i<4 and j<4 else g[i] if i<4 else
                       g[j].conjugate() if j<4 else 1 for j in range(5)] for i in range(5)])

def tr(M):
    return sum(M[i,i].real for i in range(5))

def chol(M):
    return mp.cholesky(M)

def shape(v, knots):
    for (i,a),(j,b) in zip(knots,knots[1:]):
        if i<=1024*v<=j:
            t=(1024*v-i)/(j-i)
            return [(x+t*(y-x))/1000000 for x,y in zip(a,b)]
    raise ValueError(v)

def direct(reversed_chart,v):
    p,q,z,ratio,l,ya,yb,za,zb,u,*_=fixture(mp,v)
    B=mp.matrix([[1,q,l,l],[q,1,za,zb],[l,za.conjugate(),1,u],[l,zb.conjugate(),u.conjugate(),1]])
    x=mp.matrix([p,z])
    r=mp.matrix(g0)
    knots=wide if reversed_chart else [(64*i,row) for i,row in enumerate(table) if i>=4]
    a,b,c,h=shape(v,knots)
    direction=mp.matrix([mp.mpc(-a*z,b),mp.mpc(a*p,c)])
    norm=(x.H*x)[0].real
    def lifted(s):
        T=v*(1-v)*s
        # Real orthogonal great-circle formula, independent of the rational implementation.
        d=mp.sqrt((direction.H*direction)[0].real/norm)
        angle=2*mp.atan(d*T)
        y=mp.cos(angle)*x+mp.sin(angle)*direction/d
        r[0],r[1]=y[0],y[1]
        r[2]=g0[2]*mp.exp(2j*mp.atan(h*T))
        return gram(B,r)
    target=tr(gram(B0,g0)**3)
    def g(s):return tr(lifted(s)**3)-target
    a,b=mp.mpf('.98'),mp.mpf('1.02')
    assert g(a)>0>g(b)
    for _ in range(170):
        mid=(a+b)/2
        if g(mid)>0:a=mid
        else:b=mid
    G=lifted((a+b)/2)
    assert abs(g((a+b)/2))<mp.mpf('1e-48')
    assert abs(tr(G**2)-tr(gram(B0,g0)**2))<mp.mpf('1e-48')
    chol(G)
    order=[4,0,2,1,3]
    unit=[mp.j,1,-1,-mp.j,1]
    U=mp.matrix([[unit[i]*G[order[i],order[j]]/unit[j] for j in range(5)] for i in range(5)])
    chol(U)
    assert abs(tr(U**3)-target)<mp.mpf('1e-48')
    assert (G[2,4]/g0[2]).imag<0 if reversed_chart else (G[2,4]/g0[2]).imag>0
    assert abs(abs(G[2,4])-abs(g0[2]))<mp.mpf('1e-48')
    return G

def antipode():
    B,g,e,s=terms(iv)
    u=B[2,3]
    a,b=g[2],g[3]
    # Principal minor on a,b,y. D(phase)=const+2 Re(u b conj(phase*a)).
    base=1-abs(u)**2-abs(a)**2-abs(b)**2
    cycle=(u*b*iv.mpc(a.real,-a.imag)).real
    assert base-2*cycle < -iv.mpf(1)/5
    flipped=iv.matrix([[1,u,-a],[iv.mpc(u.real,-u.imag),1,b],[-iv.mpc(a.real,-a.imag),iv.mpc(b.real,-b.imag),1]])
    assert determinant(iv,flipped).real < -iv.mpf(1)/5
    lo,target=bound(iv,B,g,e,s)
    assert lo-target>iv.mpf(11)/1000

if __name__=="__main__":
    v=mp.mpf(851)/2048
    direct(True,v)
    direct(False,v)
    antipode()
    print("PASS full-Gram reconstruction and gauge controls on opposite phase branches at v=851/2048")
    print("PASS benchmark unshifted phase excludes by dual; antipode excludes by principal minor < -1/5")
