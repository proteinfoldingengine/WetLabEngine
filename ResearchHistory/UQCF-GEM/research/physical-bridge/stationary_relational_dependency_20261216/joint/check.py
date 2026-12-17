"""Joint organization in the inherited four-dimensional family.
Python 3.10+ with optional NumPy for --stress. Run with assertions enabled.
"""
from fractions import Fraction as F
from hashlib import sha256
from math import sqrt
from pathlib import Path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
prior = Path(__file__).resolve().parents[1] / "constraints" / "check.py"
assert sha256(prior.read_bytes()).hexdigest() == "05031ee91efe6d9b6624ae172c4b7b493293a6244b2c5c715d8bc72c5b7a8ca7"
expected = prior.with_name("results.txt").read_bytes().split(b"NumPy diagnostic")[0]
assert check_output([sys.executable, "-B", str(prior)]) == expected
print("Prior compatibility replay matched")

a = F(sum(i*i for i in range(1,17)), sum(i*i for i in range(1,34)))
b, delta = 1-a, 1-2*a
assert (a,b,delta)==(F(8,67),F(59,67),F(51,67))
lo, hi = a-a**3/2, a
zlo, zhi = a/3, a/2
assert 0 < zlo < zhi < a*b < lo < hi <= F(1,8)

def diag(d):
    return (d,b-d,a-d,d)

def spectrum(d,z):
    # Only for the explicit witnesses with C=0 and w=0, Z=z >= 0.
    assert 0<=z<=d<=a
    return sorted((b-d,a-d,d+z,d-z), reverse=True)

def product_witness(d):
    z = d*delta/(1-2*d)
    levels = spectrum(d,z)
    # In the putative product basis arrange the probabilities as
    # [[x,y],[d+z,d-z]]. Vanishing determinant is equivalent to independence.
    x,y=b-d,a-d
    assert x*(d-z)==(d+z)*y
    assert (x+y)*(x+d+z)==x
    assert (d+z,d-z)==(2*d*x/(1-2*d),2*d*y/(1-2*d))
    assert levels[0]*levels[3]==levels[1]*levels[2]
    return z

def one_at_a_time():
    # Test the entire domain on a grid. The proof covers every real value.
    for k in range(257):
        d=a*k/256
        assert 0<=product_witness(d)<=d
        z=a*k/256
        assert product_witness(z/(delta+2*z))==z
        # For the original split d alone always has a diagonal witness.
        assert sum(diag(d))==1 and min(diag(d))>=0
    # Equal mixture of four opposite phase products at d=ab.
    # Their exponents on 00,01,10,11 are 0,-1,+1,0. Surviving
    # positions and their amplitudes follow without floating point.
    exponents=[0,-1,1,0]
    kept={(i,j) for i in range(4) for j in range(4)
          if i!=j and (exponents[i]-exponents[j])%4==0}
    assert kept=={(0,3),(3,0)}
    assert diag(a*b)==(a*b,b*b,a*a,a*b)
    for k in range(257):
        z=zlo+(zhi-zlo)*k/256
        assert 0<=z/(a*b)<=1  # mix the phase average with the product
    print("Single-value controls | 257 d and 257 Z product spectra | 257 separable Z tests")

def region():
    margin=a*a/9-a**3/2
    assert margin>0
    # h=d-Z-sqrt(2dy) bounds lambda_3 below. Check its uniform
    # lower estimate with exact rationals and verify the strict gap.
    assert lo-zhi-a*a > a/3
    count=0
    for i in range(65):
        d=lo+(hi-lo)*i/64
        x,y=b-d,a-d
        assert 0<=2*d*y<=a**4
        assert x>d
        for j in range(65):
            z=zlo+(zhi-zlo)*j/64
            assert z*z>x*y
            assert d*d-z*z>x*y
            assert d-z-a*a>a/3
            assert (d-z-a*a)**2-y>margin
            vals=spectrum(d,z)
            assert vals[1]*vals[2]-vals[0]*vals[3]>margin
            assert all(abs(v)>0 for v in vals) or d==a
            assert product_witness(d)!=z
            count+=1
    print("Rational pairs in joint region",count,"| uniform spectral gap exceeds",margin)
    print(f"p range [{float(2*lo):.9f}, {float(2*hi):.9f}]")
    print(f"Z range [{float(zlo):.9f}, {float(zhi):.9f}]")

def sharp_tests():
    # Exact feasibility classification on the triangle, including
    # both curves explicitly and the two rank-deficient edges.
    kinds=[0]*4
    for i in range(129):
        d=a*i/128
        x,y=b-d,a-d
        squares={d*d*j/64 for j in range(65)}
        squares.update(h for h in [x*y,d-a*b] if 0<=h<=d*d)
        for z2 in squares:
            D=d*d-z2
            assert D-x*y==d-a*b-z2
            no_product=D>x*y
            entangled=z2>x*y
            kinds[2*no_product+entangled]+=1
            if no_product:
                assert D>0 and d>a*b
                assert x>2*d and d>y and (d-y)**2>z2
            else:
                # In the full family the two block determinants
                # can be made equal with this exchange magnitude.
                w2=x*y-D
                assert 0<=w2<=x*y and x*y-w2==D
            if entangled:
                assert d>a*b
    assert min(kinds)>0
    print("Sharp-region pairs [neither, entanglement only, no product only, both]", *kinds)

def example():
    d,z=F(119,1000),F(1,20)
    assert lo<d<hi and zlo<z<zhi
    x,y=b-d,a-d
    assert min(spectrum(d,z))>0 and len(set(spectrum(d,z)))==4
    assert product_witness(d)==F(2023,17018)
    assert z/(delta+2*z)==F(67,1154)
    h=float(d-z)-sqrt(float(2*d*y))
    n=(sqrt(float(delta**2+4*z*z))-float(1-2*d))/2
    print("Example p Z",2*d,z,"| feasible witness spectrum",*(str(v) for v in spectrum(d,z)))
    print(f"Example all completions | lambda3 >= {h:.9f} | lambda4 <= {float(y):.9f}")
    print(f"Example exact minimum native negativity, rounded {n:.9f}")
    # The independent product is unique in the inherited decomposition.
    assert (2*d,z)!=(2*a*b,0)
    print("PASS")

def stress():
    import numpy as np
    rng=np.random.default_rng(670816)
    ev=np.linalg.eigvalsh
    def check_bound(M,d,z,w,x,y):
        # Last two diagonal entries of the polynomial in the reordered basis
        # correspond to indices 1 and 2 of M in ordinary 00,01,10,11 order.
        l4,l3,l2,l1=ev(M)
        K=(l1*np.eye(4)-M)@(M-l4*np.eye(4))
        t=l1+l4-x-y
        gap=l2*l3-l1*l4
        rhs=d*d-z*z-x*y+abs(w)**2+K[1,1]+K[2,2]-t*(l2+l3)
        assert abs(K[1,1]-K[2,2]-(x-y)*t)<1e-10
        assert abs(gap-rhs)<1e-10
        assert gap>=d*d-z*z-x*y+abs(w)**2-1e-10
    def phase():
        return np.exp(2j*np.pi*rng.random())
    def unitary(n):
        return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
    def even_odd(A,B,C):
        raw=np.block([[A,C],[C.conj().T,B]])
        return raw[np.ix_([0,2,3,1],[0,2,3,1])]
    def neg(M):
        pt=M.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
        return -np.minimum(ev(pt),0.).sum()
    # The previous affine construction H minus the center on the
    # common support. Conjugate it and the states by a padded isometry.
    center=np.diag([0.,float(delta)/2,-float(delta)/2,0.])
    total=0
    for fixed in (False,True):
        for i in range(2048):
            d=float(lo)+(float(hi-lo)*rng.random()) if i else float(a)
            z=rng.uniform(float(zlo),float(zhi))
            x,y=float(b)-d,float(a)-d
            r=0 if fixed else rng.random()*sqrt(x*y)
            ze=z*phase()
            w=r*phase()
            A=np.array([[d,ze],[ze.conjugate(),d]])
            B=np.array([[x,w],[w.conjugate(),y]])
            u,v=phase()*rng.random(),phase()*rng.random()
            C=np.array([[u,v],[-v.conjugate(),-u.conjugate()]])
            # Scale C to a random fraction of its exact PSD boundary.
            if y>0 and min(ev(B))>1.e-13:
                K=C.conj().T@np.linalg.solve(A,C)
                R=np.linalg.inv(np.linalg.cholesky(B))
                radius=max(ev(R@K@R.conj().T))
                C*= (1. if i%7==0 else rng.random())/sqrt(radius)
            else:
                C*=0
            M=even_odd(A,B,C)
            tensor=M.reshape(2,2,2,2)
            assert np.max(abs(np.trace(tensor,axis1=1,axis2=3)-np.diag([float(b),float(a)])))<1.e-10
            assert np.max(abs(np.trace(tensor,axis1=0,axis2=2)-np.diag([float(a),float(b)])))<1.e-10
            if fixed:
                assert M[1,2]==0
            lam=ev(M)[::-1]
            check_bound(M,d,z,w,x,y)
            assert lam[3]>-1.e-10 and lam[3]<=y+1.e-10
            assert lam[2]>=d-z-sqrt(2*d*y)-1.e-10
            assert lam[1]*lam[2]-lam[0]*lam[3]>float(a*a/9-a**3/2)
            nmin=(sqrt(float(delta**2)+4*z*z)-(1-2*d))/2
            assert neg(M)>=nmin-1.e-10 and nmin>0
            assert abs(neg(even_odd(A,B,0*C))-nmin)<1.e-10
            V=unitary(7)[:,:4]
            G=V@center@V.conj().T
            # Remove padding by projecting onto the known family support.
            P=V@V.conj().T-4*(G@G)/float(delta**2)
            U=np.linalg.eigh(P)[1][:,-2:]
            two=ev(U.conj().T@V@M@V.conj().T@U)
            assert abs(sum(two)-2*d)<1.e-10
            assert abs((two[1]-two[0])/2-z)<1.e-10
            total+=1
    print("NumPy | complex states",total,"| zero exchange subset",total//2,
          "| padded isometries",total,"| PASS")
    # Independent branch check over the whole triangle. For allowed
    # product spectra, bracket the crossing of the two sorted products.
    # On the forbidden side test arbitrary coherences and the spectral bound.
    possible=excluded=0
    for _ in range(1536):
        d=float(a)*rng.random()
        z=d*rng.random()
        x,y=float(b)-d,float(a)-d
        h,l=d+z,d-z
        D=h*l
        if D<=x*y:
            end=sqrt(h*x*y/(x+y))
            def H(c):
                return np.array([[h,c,c],[c,x,0],[c,0,y]])
            def gap(c):
                f=np.sort(np.append(ev(H(c)),l))
                return f[1]*f[2]-f[0]*f[3]
            left,right=0.,end
            if y>l:
                for i in range(52):
                    mid=(left+right)/2
                    if ev(H(mid))[0]>l:
                        left=mid
                    else:
                        right=mid
                left,right=right,end
            assert gap(left)<1e-11 and gap(right)>-1e-11
            for i in range(52):
                mid=(left+right)/2
                if gap(mid)<0:
                    left=mid
                else:
                    right=mid
            assert abs(gap(right))<1e-11 and ev(H(right))[0]>-1e-11
            possible+=1
        else:
            ze=z*phase()
            A=np.array([[d,ze],[ze.conjugate(),d]])
            w=phase()*rng.random()*sqrt(x*y)
            B=np.array([[x,w],[w.conjugate(),y]])
            u,v=phase()*rng.random(),phase()*rng.random()
            C=np.array([[u,v],[-v.conjugate(),-u.conjugate()]])
            R=np.linalg.inv(np.linalg.cholesky(B))
            K=C.conj().T@np.linalg.solve(A,C)
            C*=rng.random()/sqrt(max(ev(R@K@R.conj().T)))
            M=even_odd(A,B,C)
            assert min(ev(M))>-1e-11
            check_bound(M,d,z,w,x,y)
            exact=ev(even_odd(A,np.diag([x,y]),np.zeros((2,2))))
            assert abs(exact[1]*exact[2]-exact[0]*exact[3]-(D-x*y))<1e-11
            excluded+=1
    print("NumPy | product crossings",possible,"| forbidden-side checks",excluded,"| PASS")

if __name__=="__main__":
    one_at_a_time()
    region()
    sharp_tests()
    example()
    if "--stress" in sys.argv:
        stress()
