"""Outward upper-semicircle exclusion on the audited early slab."""
from fractions import Fraction as Q
from mpmath import iv
from calibration import conj, determinant, inverse
from certify import block, g_original, norm, dot, square
iv.dps=45
M=iv.mpf

def enc(x):
    return M(x.numerator)/x.denominator

def interval(a,b):
    return M([enc(a).a,enc(b).b])

def phase_bound(c,z,t):
    # zeta=(1-t+i*t)/(1-t-i*t). Multiply the sinusoid gap by its positive denominator.
    x,y=1-t,t
    return c*(x*x+y*y)+z.real*(1-2*t)+2*z.imag*x*y

def upper_cover(records, max_depth=12):
    w=[(Q(0),Q(1),0)]
    leaves=[]
    while w:
        a,b,depth=w.pop()
        t=interval(a,b)
        if any(phase_bound(c,z,t)>M(1)/100000 for c,z in records):
            leaves.append((a,b,1))
        elif depth>=max_depth:
            return 0
        else:
            m=(a+b)/2
            w.extend([(a,m,depth+1),(m,b,depth+1)])
    leaves.sort()
    assert valid_coverage(leaves,Q(0),Q(1))
    return len(leaves)

POOL=[(-325,200,False),(-342,217,False),(-424,303,False),(-1200,1200,False),(-1200,1130,False),(-1100,1100,False),(-290,162,False),(200,0,True),(200,100,True),(250,0,True)]
G=g_original[2:4,0]

def coefficients(v,mid):
    B,P,pivot,rate,shift=block(v)
    if not (pivot>0 and 1-square(B[1,2])>0 and rate>0 and v>0):
        return []
    B0,*_=block(mid)
    C0=inverse(iv,B0)
    C=iv.matrix(4)
    for i in range(4):
        C[i,i]=C0[i,i].real.mid
        for j in range(i):
            C[i,j]=iv.mpc(C0[i,j].real.mid,C0[i,j].imag.mid)
            C[j,i]=conj(iv,C[i,j])
    D=iv.matrix(4)
    D[2,3]=B[2,3]-B0[2,3]
    D[3,2]=conj(iv,D[2,3])
    Cline=2*C-C*B0*C
    CD=C[:,2]*(D[2,3]*C[3,:])+C[:,3]*(D[3,2]*C[2,:])
    aim=dot(g_original,B0*g_original)-v*(1-v)*shift+2*(conj(iv,G[0])*D[2,3]*G[1]).real
    u=B[2,3]
    anc=1-square(u)-square(G[0])-square(G[1])
    ret=[(-anc,-2*u*G[1]*conj(iv,G[0]))]
    for li,mi,upper in POOL:
        ell,mu=M(li)/100,M(mi)/100
        sign=-1 if upper else 1
        J0=sign*B0+mu*Cline
        change=sign*D-mu*CD
        H0=J0[:2,:2]+ell*iv.eye(2)
        H=H0+change[:2,:2]
        # Find a local integer-power curvature floor, checked outward.
        floor=None
        for k in (2,4,8,16,32,64,128,256,512,1024,2048):
            rho=M(1)/k
            Hr=H-rho*iv.eye(2)
            if Hr[0,0].real>0 and determinant(iv,Hr).real>0:
                floor=rho
                break
        if floor is None:continue
        X=-inverse(iv,H0)*J0[:2,2:]
        V=iv.matrix([[X[i,j] if i<2 else int(i-2==j) for j in range(2)] for i in range(4)])
        Vt=iv.matrix([[conj(iv,V[i,j]) for i in range(4)] for j in range(2)])
        Xt=Vt[:,:2]
        CV=C*V
        L=H0*X+J0[:2,2:] - mu*(C[:2,2]*(D[2,3]*CV[3,:])+C[:2,3]*(D[3,2]*CV[2,:]))
        LH=iv.matrix([[conj(iv,L[i,j]) for i in range(2)] for j in range(2)])
        K=Vt*J0*V+ell*Xt*X-LH*L/floor
        for j in range(2):
            for k in range(2):
                K[j,k] += (sign*conj(iv,V[2,j])*V[3,k]-mu*conj(iv,CV[2,j])*CV[3,k])*D[2,3]
                K[j,k] += (sign*conj(iv,V[3,j])*V[2,k]-mu*conj(iv,CV[3,j])*CV[2,k])*D[3,2]
        c=K[0,0].real*square(G[0])+K[1,1].real*square(G[1])-ell*norm-mu-sign*aim
        z=2*conj(iv,G[0])*K[0,1]*G[1]
        ret.append((c,z))
    return ret

def exact_slab(a,b,limit,cover_fn=upper_cover):
    started=[(a,b,0)]
    leaf=[]
    while started:
        x,y,depth=started.pop()
        r=coefficients(interval(x,y),interval((x+y)/2,(x+y)/2))
        n=cover_fn(r)
        if n:
            leaf.append((x,y,n))
        else:
            if depth>=limit: raise ValueError((x,y))
            mid=(x+y)/2
            started.extend([(mid,y,depth+1),(x,mid,depth+1)])
    return sorted(leaf)

def valid_coverage(rows,a,b):
    t=a
    for x,y,n in rows:
        if x!=t or y<x or (y==x and a!=b) or n<=0:
            return False
        t=y
    return t==b and bool(rows)

if __name__=="__main__":
    import sys
    if "sign" in sys.argv:
        a,b=Q(1,16),Q(7,16)
        def cuts(records):
            return 2 if all(any(phase_bound(c,z,M(t))>M(1)/100000 for c,z in records) for t in (0,1)) else 0
        z=exact_slab(a,b,14,cuts)
        assert valid_coverage(z,a,b)
        assert not valid_coverage(z[1:],a,b)
        assert not valid_coverage(z+[z[-1]],a,b)
        assert not valid_coverage(z[1:]+[(a,b,1)],a,b)
        print("PASS both real phases excluded throughout [1/16,7/16]:",len(z),"v cells",flush=True)
    elif len(sys.argv)>1:
        for a in [Q(1,16),Q(1,8)]:
            c=coefficients(interval(a,a),interval(a,a))
            n=upper_cover(c)
            assert n
            print("PASS all phases with Im(z)>=0 excluded at v =",a,"using",n,"angular intervals",flush=True)
    else:
        a,b=Q(1,16),Q(1,8)
        z=exact_slab(a,b,14)
        assert valid_coverage(z,a,b)
        assert not valid_coverage(z[1:],a,b)
        assert not valid_coverage(z+[z[-1]],a,b)
        assert not valid_coverage(z[1:]+[(a,b,1)],a,b)
        print("PASS upper-semicircle exclusion from 1/16 to 1/8:",len(z),"v cells,",sum(t[2] for t in z),"angular cells",flush=True)
