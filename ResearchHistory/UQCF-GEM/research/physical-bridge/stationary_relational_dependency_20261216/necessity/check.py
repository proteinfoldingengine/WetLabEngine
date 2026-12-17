"""Source-level necessity checks. Python 3.10+, standard library.
Use --stress for a separate NumPy diagnostic. No sampled ranks in the proof.
"""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import sqrt
from pathlib import Path
from subprocess import check_output
import runpy
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[1]
prior = root / "joint" / "check.py"
assert sha256(prior.read_bytes()).hexdigest() == "e35648c4b253d12aaec54fedac002c194d25ad1d507542da1f3ef01136a631a4"
expected = prior.with_name("results.txt").read_bytes().split(b"NumPy |")[0]
assert check_output([sys.executable, "-B", str(prior)]) == expected
print("Prior joint-organization replay matched")
src = runpy.run_path(str(root / "boundary" / "check.py"))
sites = list(range(1,34))
edges = [(i,i+1) for i in sites[:-1] if i!=16]
L,R = [sorted(g) for g in sorted(src["blocks"](sites,edges),key=len)]
rays = src["support"](L,R)
dot = src["sparse_dot"]
norms = [dot(g,g) for g in rays]
nr,nl = norms[1:3]
a,b = F(nl,nl+nr),F(nr,nl+nr)
m,delta = a*b,b-a
assert (nl,nr,a,b,delta)==(1496,11033,F(8,67),F(59,67),F(51,67))
d0,z0 = F(119,1000),F(1,20)
assert d0-m>z0*z0>(b-d0)*(a-d0)

def weights(d):
    return (d,b-d,a-d,d)

def same_records():
    def lower(i,ray):
        mask=1<<i
        return {k^mask:v for k,v in ray.items() if k&mask}
    images={i:[lower(i,ray) for ray in rays] for i in sites}
    # For every edge the normalized difference kills every support vector.
    for i,j in edges:
        for r,s in zip(images[i],images[j]):
            assert r.keys()==s.keys()
            assert all(j*r[k]==i*s[k] for k in r)
    # Every F_i^dagger F_j has zero 00,11 entry. Check its entire
    # expectation as a polynomial in the freely varying diagonal d.
    count=0
    for i,j in product(sites,repeat=2):
        assert dot(images[i][0],images[j][3])==dot(images[i][3],images[j][0])==0
        coef=[F(dot(r,s),t) for r,s,t in zip(images[i],images[j],norms)]
        assert coef[0]-coef[1]-coef[2]+coef[3]==0
        const=b*coef[1]+a*coef[2]
        assert const==(F(i*j,nl+nr) if (i in L)==(j in L) else 0)
        count+=1
    print("Original equations",len(edges),"| Gram entries constant on the whole triangle",count)
    # All cross pairs give the same determinant test after rescaling.
    for i,j in product(L,R):
        scale=F(i*i*j*j,nl*nr)
        joint=F(dot(lower(i,images[j][3]),lower(i,images[j][3])),norms[3])
        amp2=F(dot(rays[0],lower(i,images[j][3]))**2,norms[3])
        assert joint==amp2==scale
        ni,nj=F(i*i,nl+nr),F(j*j,nl+nr)
        assert d0*joint-ni*nj-z0*z0*amp2==scale*(d0-m-z0*z0)>0
    print("Cross-pair identities",len(L)*len(R),"| original product p Z",2*m,0)
    assert weights(m)==(m,b*b,a*a,m)
    assert min(weights(m))>0
    assert (1-2*m)==a*a+b*b

def number_data():
    # k is |w|^2. The scaled eigenvalue gap uses nonnegative squared roots.
    samples=0
    for i in range(129):
        d=a*i/128
        x,y=b-d,a-d
        q=x+y
        for j in range(33):
            k=x*y*j/32
            r2=delta*delta+4*k
            assert q*q-r2==4*(x*y-k)>=0
            z2=d*d*r2/(q*q)
            assert 0<=z2<=d*d
            # The trace and determinant of A equal those of (2d/q)B.
            assert 2*d==2*d*(x+y)/q
            assert d*d-z2==(2*d/q)**2*(x*y-k)
            assert d-m-z2<=0
            samples+=1
    print("Number-preserving data | product spectra certified",samples)
    z=d0*delta/(1-2*d0)
    assert z==F(2023,17018) and z0<z<d0
    assert (b-d0)*(d0-z)==(a-d0)*(d0+z)
    assert d0-m<z*z
    print("Same d and w=0 | forced Z example",z0,"| product-completion Z",z)
    # The sign group removes every off diagonal in the four-ray basis.
    signs=[(1,r,l,l*r) for l,r in product([-1,1],repeat=2)]
    assert all(sum(s[i]*s[j] for s in signs)==4*int(i==j)
               for i,j in product(range(4),repeat=2))
    assert min(weights(m))>0 and weights(0)[0]==weights(0)[3]==0 and weights(a)[2]==0
    print("Sign average | all 12 off-diagonal positions vanish")

def disk(d,U,V):
    x,y=b-d,a-d
    assert y>0
    l=d-U*U/x-V*V/y
    r=d-V*V/x-U*U/y
    assert min(l,r)>=0
    return U*V*(1/x+1/y),l*r

def added_data():
    U,V=F(34,10000),F(68,10000)
    center,r2=disk(d0,U,V)
    # Strict interval in rational arithmetic, before decimal reporting.
    lo,hi=F(37,1000),F(78,1000)
    assert lo<center<hi and r2<min((center-lo)**2,(hi-center)**2)
    assert (b-d0)*(a-d0)<lo**2<hi**2<d0-m
    assert center+sqrt(r2)<d0
    print("Conditional data | fixed d,U,V",d0,U,V)
    print(f"Feasible Z interval [{float(center)-sqrt(r2):.9f}, {float(center)+sqrt(r2):.9f}]")
    assert disk(d0,U,0)[0]==disk(d0,0,V)[0]==0
    x0,y0=b-d0,a-d0
    for single in (U,V):
        assert single**2*(x0+y0)<d0*x0*y0
    c_m,r_m=disk(m,U,V)
    assert c_m**2<r_m
    print("Removing either conditional magnitude permits Z=0 | removing d permits (2ab,0)")
    # Uniform product and separability control after d is released.
    H=a**3*b
    assert H==m*(a-m) and 2*m>a
    t,r=a/2,a/10
    x=b-t
    K=H*(1/(x-r)+1/(t-r))
    T=2*H/t
    assert K<t-r and (3*t-r)**2<4*x*r
    assert T<t and max(K+T,t)**2<(x-T)*(t-T)
    print("Uniform control without fixed d | rational inequalities verified")

def stress():
    import numpy as np
    rng=np.random.default_rng(33682026)
    def angle():
        return np.exp(2j*np.pi*rng.random())
    def matrix(d,z,w,u=0,v=0):
        M=np.array([[d,z,u,v],[z.conjugate(),d,-v.conjugate(),-u.conjugate()],
                    [u.conjugate(),-v,float(b)-d,w],[v.conjugate(),-u,w.conjugate(),float(a)-d]])
        assert np.max(abs(M-M.conj().T))<1.e-12
        return M
    ev=np.linalg.eigvalsh
    for _ in range(2048):
        d=rng.random()*float(a)
        x,y=float(b)-d,float(a)-d
        w=angle()*rng.random()*sqrt(x*y)
        z=d*sqrt(float(delta)**2+4*abs(w)**2)/(x+y)
        A=matrix(d,z*angle(),w)
        lam=ev(A)
        assert lam[0]>-1e-11 and abs(lam[0]*lam[3]-lam[1]*lam[2])<1e-11
        assert np.max(abs(ev(A[:2,:2])-2*d/(x+y)*ev(A[2:,2:])))<1e-11
    for _ in range(2048):
        d=float(d0)
        x,y=float(b)-d,float(a)-d
        u,v=.0034*angle(),.0068*angle()
        c=-u*v*(1/x+1/y)
        s=sqrt((d-abs(u)**2/x-abs(v)**2/y)*(d-abs(v)**2/x-abs(u)**2/y))
        zz=angle()
        for t in [.65,1.,1.01]:
            z=c+s*zz*t
            lam=ev(matrix(d,z,0,u,v))
            if t<=1:
                assert lam[0]>=-1.e-11 and x*y<abs(z)**2<d-float(m)
                assert lam[1]*lam[2]-lam[0]*lam[3]>=d-float(m)-abs(z)**2-1.e-11
            else:
                assert lam[0]<-1.e-10
    print("NumPy | product spectra 2048 | conditional disks 2048 | interior, boundary, exterior verified")
    t=float(a)/2
    x=float(b)-t
    r=float(a)/10
    scale=sqrt(float(a**3*b))
    for i in range(17):
        for j in range(17):
            u,v=scale*i/16,scale*j/16
            left=-u*v*(1/(x-r)+1/(t-r))
            right=-u*v*(1/x+1/t)+sqrt((t-u*u/x-v*v/t)*(t-v*v/x-u*u/t))
            def evaluate(z):
                M=matrix(t,z,0,u,v)
                l=ev(M)
                assert min(l)>-1.e-10
                # Partial transpose in 00,01,10,11 order.
                order=[0,2,3,1]
                std=M[np.ix_(order,order)]
                pt=std.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
                assert min(ev(pt))>-1.e-10
                return l[1]*l[2]-l[0]*l[3]
            assert evaluate(left)<0 and evaluate(right)>-1.e-10
            for k in range(48):
                mid=(left+right)/2
                if evaluate(mid)<0:
                    left=mid
                else:
                    right=mid
            assert abs(evaluate(right))<1.e-10
    print("NumPy | 289 product-spectrum crossings with positive partial transpose")
    # With d fixed and just one modulus specified, choose equal moduli.
    for single in (.0034,.0068):
        d=float(d0)
        x,y=float(b)-d,float(a)-d
        low=-d
        high=d-2*single**2*(1/x+1/y)
        def spectral_gap(z):
            l=ev(matrix(d,z,0,single,single))
            assert min(l)>-1.e-11
            return l[1]*l[2]-l[0]*l[3]
        def cross(z):
            c=sqrt(2)*single
            return d+z-ev(np.array([[d-z,c,c],[c,x,0],[c,0,y]]))[0]
        assert cross(low)<0 and cross(high)>0
        for _ in range(52):
            mid=(low+high)/2
            if cross(mid)<0:
                low=mid
            else:
                high=mid
        low=-d
        assert spectral_gap(low)>0 and spectral_gap(high)<=1.e-11
        for _ in range(52):
            mid=(low+high)/2
            if spectral_gap(mid)>0:
                low=mid
            else:
                high=mid
        assert abs(spectral_gap(low))<1.e-11
    print("NumPy | 2 fixed-d single-modulus product crossings")

if __name__=="__main__":
    same_records()
    number_data()
    added_data()
    if "--stress" in sys.argv:
        stress()
    print("PASS")
