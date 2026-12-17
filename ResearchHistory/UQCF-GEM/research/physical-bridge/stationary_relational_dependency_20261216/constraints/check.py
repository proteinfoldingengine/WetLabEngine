"""Exact arithmetic for the bounds and saturators. Python 3.10+, standard library.
Use --stress to also test non-block-diagonal complex matrices with NumPy.
"""
from decimal import Decimal, localcontext
from fractions import Fraction as F
from hashlib import sha256
from math import log2
from pathlib import Path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

prior = Path(__file__).resolve().parents[1] / "intrinsic" / "check.py"
assert sha256(prior.read_bytes()).hexdigest() == "d7171faca3775bde4acb88dab43c326fcfc9e9f7899b3e2fc244ecef0e57d197"
assert check_output([sys.executable, "-B", str(prior)]) == prior.with_name("results.txt").read_bytes()
print("Prior intrinsic audit replay matched")
n = sum(i*i for i in range(1,34))
a = F(sum(i*i for i in range(1,17)),n)
b = 1-a
delta = b-a
pstar = 2*a*b
assert (a,b,delta,pstar)==(F(8,67), F(59,67), F(51,67), F(944,4489))
assert delta**2 > F(1,2) and 2*a < F(1,3)

def H(*weights):
    assert sum(weights)==1 and min(weights)>=0
    return -sum(float(z)*log2(z) for z in weights if z)

def root(z):
    # Only decimal presentation and ordering checks need square roots.
    with localcontext() as ctx:
        ctx.prec = 48
        return (Decimal(z.numerator)/Decimal(z.denominator)).sqrt()

def dec(z):
    return Decimal(z.numerator)/Decimal(z.denominator)

def row(p):
    d,q = p/2,1-p
    x,y = b-d,a-d
    lower = 2*H(a,b)-H(d,d,x,y)
    upper = 2*H(a,b)-H(p,q)
    diameter = dec(p)+2*root(x*y)
    L=p*q+x*y*(1-2*p/q)
    small=(1-root(1-4*L))/2
    fixed_upper=2*H(a,b)-H(small,1-small)
    return diameter, lower, upper, fixed_upper

def systematic():
    # Parameter points include endpoints and the product probability.
    grid = sorted({2*a*i/256 for i in range(257)} | {pstar})
    samples = 0
    previous = Decimal("2")
    for p in grid:
        d,q = p/2,1-p
        x,y = b-d,a-d
        assert (d+x, d+y, x+y, x-y)==(b,a,q,delta)
        assert min(d,x,y)>=0 and 4*x*y==q*q-delta**2
        # The two saturated blocks have entries (d,d,±d) and
        # (x,y,±sqrt(x*y)). Both determinants vanish.
        off2 = d*d, x*y
        # tr rho^2 at the saturating endpoints from squared entries.
        assert 2*d*d+x*x+y*y+2*sum(off2)==p*p+q*q
        # Check q - 2 sqrt(x*y) >= 2p by squaring nonnegative sides.
        assert q-2*p>=0 and (q-2*p)**2-4*x*y == delta**2-4*p*(1-2*p)
        assert (q-2*p)**2>=4*x*y
        assert F(1,2)-4*p*(1-2*p)==8*(p-F(1,4))**2
        # Tight rank-two entropy witnesses for varying exchange magnitude.
        # Use r<=y<=sqrt(x*y). The radical endpoint uses c=0 directly.
        for j in range(17):
            r=y*j/16
            det=x*y-r*r
            c2=p*det/(q-2*r)
            L=p*q+det-2*c2
            assert c2>=0 and p*det-c2*(q-2*r)==0
            assert min(p*x-c2,p*y-c2,det)>=0
            assert p*q<=L<=F(1,4)
            if j==0:
                assert L==p*q+x*y*(1-2*p/q)
        # Determinant and common-lower-bound inequalities in the
        # Schur complement, including the singular limits s=0 and y.
        for k in range(17):
            s=y*k/16
            f=(x-s)*(y-s)
            assert min(s, f, x*y-s*s)>=0
            assert (x*y+s*s-f)**2-4*s*s*x*y==s*s*(x-y)**2
            assert x*y+s*s-f==s*q
            # sqrt(f)+s <= sqrt(x*y), via the equivalent
            # x*y+s^2-f >= 2s sqrt(x*y) with sqrt(x*y) >= s.
            assert x*y+s*s-f>=0
            assert x*y-(s*s+f)==s*(q-2*s)
            assert (q-2*s)**2-4*f==delta**2
            samples+=1
        diam,lo,hi,fixed=row(p)
        assert previous > diam
        previous=diam
        assert -1.e-12 <= lo <= fixed+1.e-12 and fixed<=hi+1.e-12
        # The product is compatible exactly at the unique factorizing diagonal.
        assert (d*d==x*y)==(p==pstar)
        # Conditional max information at either p endpoint is attained with w=0
        # at the upper p endpoint only. At p=0, imposing w=0 leaves one state.
        if p==0:
            assert d==0 and x*y>0
        if p==2*a:
            assert x*y==0 and d==a
    print("Grid points",len(grid),"| Schur checks",samples)
    print("p             D_max     I_min     I_max   I_max(w=0)  (information in bits)")
    for p in [F(0),a,pstar,2*a]:
        diam,lo,hi,fixed=row(p)
        print(f"{str(p):<12} {diam:9.6f} {lo:9.6f} {hi:9.6f} {fixed:11.6f}")
    assert row(2*a)[2] < row(F(0))[1]
    # Conservative subfamily on the identical logical support.
    # A=dI, C=0, |w| <= ab, 0 <= d <= ab.  All 2x2 odd disks fit.
    for i in range(257):
        d=a*b*i/256
        x,y=b-d,a-d
        assert x*y-(a*b)**2==(a*b-d)*(1-a*b-d)>=0
        assert d==0 or min(x,y)>0
    print(f"Constant-diameter control | same-p diameter {pstar} on [0,{pstar}]")
    print("PASS")

def stress():
    # Independent floating-point diagnostics. Bounds above are proved
    # analytically. No sampled search is used to set a bound.
    import numpy as np
    rng=np.random.default_rng(3367)
    def phase():
        return np.exp(2j*np.pi*rng.random())
    def ev(M):
        return np.linalg.eigvalsh(M)
    def dist(r,t):
        return abs(ev(r-t)).sum()/2
    def make(A,B,C):
        return np.block([[A,C],[C.conj().T,B]])
    count=0
    for p0 in sorted({2*a*i/64 for i in range(65)} | {pstar}):
        d=float(p0)/2
        p=2*d
        x,y=float(b)-d,float(a)-d
        q=1-p
        W=np.sqrt(x*y)
        upper=p+2*W
        L=np.diag([0,0,x-W,y-W])
        pair=[]
        for sign in [1,-1]:
            A=np.array([[d,sign*d],[sign*d,d]])
            B=np.array([[x,sign*W],[sign*W,y]])
            pair.append(make(A,B,np.zeros((2,2))))
        assert abs(dist(*pair)-upper)<1e-11
        for M in pair:
            assert np.max(abs(ev(M)-[0,0,p,q]))<1e-11
        for r in (0,W/2,W):
            c=np.sqrt(max(0., p*(x*y-r*r)/(q-2*r)))
            e=np.array([1.,-1.])/np.sqrt(2)
            extreme=make(p*np.outer(e,e),np.array([[x,r],[r,y]]),c*np.column_stack([e,e]))
            Lr=p*q+(x*y-r*r)*(1-2*p/(q-2*r))
            mu=(1-np.sqrt(1-4*Lr))/2
            assert np.max(abs(ev(extreme)-[0,0,mu,1-mu]))<1e-11
        prev=pair[0]
        for k in range(64):
            z=phase()*d*(1 if k%4==0 else rng.random())
            A=np.array([[d,z],[z.conjugate(),d]])
            u,v=phase()*rng.random(),phase()*rng.random()
            T=np.array([[u,v],[-v.conjugate(),-u.conjugate()]])
            s0=(T.conj().T@A@T)[0,0].real
            T*=np.sqrt(y*rng.random()/s0) if s0>0 else 0
            C=A@T
            S=T.conj().T@C
            assert abs(S[0,0]-S[1,1])<1e-11
            s=S[0,0].real
            w=S[0,1]+phase()*np.sqrt(max(0.,(x-s)*(y-s)))*(1 if k%3==0 else rng.random())
            B=np.array([[x,w],[w.conjugate(),y]])
            M=make(A,B,C)
            assert np.max(abs(C[1]+C[0,::-1].conj()))<1e-11
            lam=ev(M)
            assert min(lam)>-1e-11 and abs(sum(lam)-1)<1e-11
            r=abs(w)
            Lr=p*q+(x*y-r*r)*(1-2*p/(q-2*r))
            assert max(lam)<=(1+np.sqrt(1-4*Lr))/2+1e-11
            assert max(lam)<=q+1e-11 and lam@lam<=p*p+q*q+1e-11
            assert min(ev(M-L))>-1e-11
            assert dist(M,prev)<=upper+1e-11
            prev=M
            count+=1
    print("NumPy diagnostic | states",count,"| endpoint pairs",count//64,"| PASS")

if __name__=="__main__":
    systematic()
    if "--stress" in sys.argv:
        stress()
