"""Exact four-factor R27 confinement test. Axes R,A,B,C in that order."""
import contextlib,io
import sympy as s
with contextlib.redirect_stdout(io.StringIO()):
    from retained_span import V,W,Q,original,I,kron,R,check_zero
    from occupied_link import p,q,r
from itertools import product
dims=(3,9,9,3)
def flatten(m,axes):
    rest=[i for i in range(4) if i not in axes]
    def idx(t,inds):
        a=0
        for i in inds:a=a*dims[i]+t[i]
        return a
    n=s.prod(dims[i] for i in axes)
    return s.SparseMatrix(n,729//n,{(idx(t,axes),idx(t,rest)):v for t,v in zip(product(*map(range,dims)),m) if v})
def act(m,n,axes):
    z=flatten(m,axes)
    y=flatten(n,axes)
    out=z*(z.H*y)
    k=flatten(s.Matrix(range(1,730)),axes)
    rows=s.zeros(27,27)
    for (i,j),v in out.todok().items():
        a,b=divmod(int(k[i,j])-1,27)
        rows[a,b]=v
    return (rows*Q.T).applyfunc(s.expand)
F=[(m*W.T).applyfunc(s.expand) for m in V]
def combine(x):
    return sum((m*t for m,t in zip(F,x)),s.zeros(27,27)).applyfunc(s.expand)
a,b=[combine(original[:,i]/s.sqrt(72)) for i in range(2)]
def norm(x):
    return s.simplify(sum(z*s.conjugate(z) for z in x if z))
from native_link import tok
u,v=s.symbols('u v',real=True)
def coords(m):return m.reshape(729,1)
def thin(t):return s.SparseMatrix(t)
Y=u*p+v*q/3
def lifted(m,axis):
    if axis==2:
        G=s.Matrix.vstack(*[s.Matrix.hstack(*[tok(W*Y[3*i:3*i+3,3*j:3*j+3]*W.H) for j in range(3)]) for i in range(3)])
    else:G=R(7,8)*Y
    ax=(0,axis)
    out=thin(G)*flatten(m,ax)
    k=flatten(s.Matrix(range(1,730)),ax)
    rows=s.zeros(27,27)
    for (i,j),z in out.todok().items():
        a,b=divmod(int(k[i,j])-1,27)
        rows[a,b]=z
    return thin((rows*Q.T).applyfunc(s.expand))
spectra = [
    (0,0),
    (49*(4*u**2-u*v+v**2)/27648,49*(u**2+u*v-v**2)/27648),
    (49*(8*u**2-3*u*v+2*v**2)/46080,49*(3*u**2-3*u*v+2*v**2)/46080)]
for m,(g,h) in zip(F,spectra):
    x,y=[coords(lifted(m,axis)) for axis in (2,3)]
    check_zero([ (x.H*x)[0]-g,(y.H*y)[0]-g,(x.H*y)[0]-h ])
    print('Sector eigenvalues',s.factor(g+h),s.factor(g-h),flush=True)
# Full 729-component test, with no state reduction between the writers.
t=R(2401,3538944)
for axes in [(0,),(1,),(2,),(3,),(0,1),(0,2),(0,3)]:
    x=act(a,a,axes)
    y=act(a,a,tuple(i for i in range(4) if i not in axes))
    check_zero(x-y)
    expected=t if axes in ((0,2),(0,3)) else 0
    assert norm(x)==expected
    print('Cut',''.join('RABC'[i] for i in axes), 'squared exterior norm',expected,flush=True)
x,y=act(a,a,(0,2)),act(a,a,(0,3))
assert (coords(x).H*coords(y))[0].simplify()==t/3
print('Archived Gram diagonal',t,'off-diagonal',t/3)
# The sign switch is a diagonal unitary on A. Check contrasts on fixed A-arm input.
for axes in [(0,2),(0,3),(1,2),(1,3)]:
    gap=norm(act(a,a,axes)-act(b,a,axes))
    assert gap==(R(43855,23887872) if axes[0]==1 else 0)
    print('Fixed-input contrast',''.join('RABC'[i] for i in axes),gap)
print('PASS')
