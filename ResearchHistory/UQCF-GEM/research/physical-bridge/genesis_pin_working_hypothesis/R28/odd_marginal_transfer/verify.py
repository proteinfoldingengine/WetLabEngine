"""Deterministic exact controls, then sampled regression checks. Python 3.12."""
from itertools import product, permutations
from functools import reduce
import sympy as s
import numpy as np

if not __debug__:
    raise RuntimeError("Use ordinary Python with assertions enabled")
I, X, Y, Z = s.eye(2), s.Matrix([[0,1],[1,0]]), s.Matrix([[0,-s.I],[s.I,0]]), s.diag(1,-1)
k = s.kronecker_product
A, B, C = range(3)
pairs = [(A,B),(A,C),(B,C)]
L = [I,X,Y,Z]
E = s.eye(8)

def bits(i):
    return [(i>>2)&1,(i>>1)&1,i&1]

def index(b):
    return 4*b[0]+2*b[1]+b[2]

def gate(fn):
    return s.Matrix.hstack(*(E[:,index(fn(bits(j)))] for j in range(8)))

def marg(h, sites):
    u = s.zeros(2**len(sites))
    def proj(b):
        return sum(b[j]*2**i for i,j in enumerate(reversed(sites)))
    for i,j in product(range(8),repeat=2):
        a,b = bits(i),bits(j)
        if all(a[t]==b[t] for t in range(3) if t not in sites):
            u[proj(a),proj(b)] += h[i,j]
    return u

def d(h):
    return s.simplify(sum(abs(x)*m for x,m in h.eigenvals().items())/2)

def spec(h):
    return sorted([x for x,m in h.eigenvals().items() for _ in range(m)])

def bound(v):
    return sum((x+y)**2 for x,y in zip(v,reversed(v)))/s.Integer(4)

def residual(h):
    return sum(s.trace(h*k(*t))**2 for t in product(L,repeat=3) if I in t)/8

def witness(v):
    g = []
    for j in range(4):
        g.append((E[:,j]+E[:,7-j])/s.sqrt(2))
    for j in reversed(range(4)):
        g.append((E[:,j]-E[:,7-j])/s.sqrt(2))
    w = s.Matrix.hstack(*g)
    assert w.H*w==E
    return w*s.diag(*v)*w.H

def states(a,b):
    return all(h==h.H and s.trace(h)==1 and min(spec(h))>=0 for h in (a,b))

def data(h):
    return tuple(d(marg(h,q)) for q in pairs)

P = k(X,X,I)
T = sum((k(j,j,I) for j in L[1:]),s.zeros(8))
paired = ((E+P)/8,(E-P)/8)
unpaired = ((3*E+T)/24,(E-T)/8)
hide = gate(lambda b:[b[0],b[1],b[2]^b[0]])
swap = gate(lambda b:[b[0],b[2],b[1]])
for name,(a,b),floor in [('paired',paired,0),('unpaired',unpaired,s.Rational(2,9))]:
    h=a-b
    assert states(a,b) and not states(a+E,b)
    assert d(h)==1 and data(h)==(1,0,0)
    assert bound(spec(h))==floor
    w=witness(spec(h))
    assert spec(w)==spec(h) and residual(w)==floor
    for tag,u in [('identity',E),('CNOT',hide),('SWAP',swap)]:
        assert u.H*u==E
        f=u*h*u.H
        assert spec(f)==spec(h) and d(f)==1 and residual(f)>=floor
        ds=data(f)
        assert sum(t*t for t in ds)>=floor
        assert all(marg(f,[i]).is_zero_matrix for i in range(3))
        if tag=='SWAP':
            assert ds==(0,1,0)
        if tag=='CNOT' and name=='paired':
            assert f==k(X,X,X)/4 and ds==(0,0,0)
            assert all(u*z*u.H!=z for z in (a,b))
        for p in permutations(range(3)):
            v=gate(lambda z:[z[j] for j in p])
            assert sorted(data(v*f*v.H))==sorted(ds)
        print(name,tag,'AB AC BC',ds,'proper HS^2',residual(f))
    print('minimum',floor)
assert T**2==3*E-2*T
h2=sum((k(j,j) for j in L[1:]),s.zeros(4))/3
assert bound(spec(h2))>0 and all(k(I,j).multiply(h2).trace()==k(j,I).multiply(h2).trace()==0 for j in L)
h0=E[:,0]*E[:,0].H-E[:,7]*E[:,7].H
assert residual(witness(spec(h0)))==0 and residual(s.zeros(8))==0
print('exact: permutations, singular, zero, even failure, normalization control passed')

# Independent numeric route: partial traces and projections via tensor axes.
rng=np.random.default_rng(20261226)
def unit(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return np.linalg.qr(z)[0]

def drop(h,j,n):
    return np.trace(h.reshape([2]*(2*n)),axis1=j,axis2=n+j).reshape(2**(n-1),-1)

def low(h,n):
    # Remove the identity component at each site, leaving only full support.
    g=h.copy()
    for j in range(n):
        axes=list(range(n))
        axes.insert(j,axes.pop())
        f=np.kron(drop(g,j,n),np.eye(2)/2).reshape([2]*(2*n))
        g-=f.transpose(axes+[i+n for i in axes]).reshape(h.shape)
    return np.linalg.norm(h-g)**2

tol=1e-10
for n in (3,5):
    m=2**n
    for case in range(32):
        x,y=rng.random((2,m))
        v=np.sort(x/x.sum()-y/y.sum())
        if case==0:
            v=np.linspace(-1,1,m)/m
        b=np.linalg.norm(v+v[::-1])**2/4
        g=(np.eye(m)+np.fliplr(np.eye(m))*np.repeat([1,-1],m//2))/np.sqrt(2)
        assert np.linalg.norm(g.T@g-np.eye(m))<tol
        w=(g*v)@g.T
        assert abs(low(w,n)-b)<tol
        if case==0:
            assert all(np.linalg.norm(drop(w,j,n))<tol for j in range(n))
        for _ in range(4):
            u=unit(m)
            z=(u*v)@u.conj().T
            assert low(z,n)>=b-tol
    print(n,'qubits: 32 attained and 128 random basis checks passed')

h=np.array(unpaired[0]-unpaired[1],complex)
s23=np.array(swap,complex)
for _ in range(128):
    u=np.kron(unit(4),np.eye(2))@s23
    f=u@h@u.conj().T
    assert np.linalg.norm(drop(f,2,3))<tol
    assert np.linalg.norm(np.trace(f.reshape(4,2,4,2),axis1=0,axis2=2))<tol
    assert max(np.linalg.svd(drop(f,j,3),compute_uv=False).sum()/2 for j in (0,1))>=1/3-tol
print('128 unpaired AB-silent cases passed; seed 20261226, absolute tolerance 1e-10')
