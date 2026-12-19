"""Two interval-certified common writer counterexamples. Python + mpmath."""
from mpmath import mp,iv
if not __debug__:
    raise RuntimeError("Run without -O")
mp.dps=85
iv.dps=72
seeds=[
[-.837735645,.360989441,-23.6647333,-25.7070086,.809183677],
[.935451554,-.300130542,24.9422891,22.820797,.809351714]]
def cm(z,w):
    a,b=z;c,d=w
    return a*c-b*d,a*d+b*c
def bar(z):return z[0],-z[1]
def phase(t):
    return (1-t*t)/(1+t*t),2*t/(1+t*t)
def calc(a,b,c,d,k):
    x,y,u,v=map(phase,(a,b,c,d))
    def g(x,y):
        return 72-8*k+3*k*x[0]+5*k*y[0],3*k*x[1]+5*k*y[1]
    A,B=g(x,y),g(u,v)
    C,D=g(cm(x,u),cm(y,v)),g(cm(bar(x),u),cm(bar(y),v))
    def n(z):return z[0]*z[0]+z[1]*z[1]
    def minor(p,q,r):
        return 72**3-72*(n(p)+n(q)+n(r))+2*cm(cm(p,q),bar(r))[0]
    # columns 0, X, U, XU. Triangles 0 X U and 0 X XU.
    h,j=minor(A,D,B),minor(A,B,C)
    return [n(A)-4770,n(B)-3490,n(C)-3844,n(D)-3844,h+j-15360],h,j
def fun(*args):return calc(*args)[0]
class Dual:
    def __init__(self,x,d=0):self.x,self.d=x,d
    def __add__(self,v):
        if not isinstance(v,Dual):v=Dual(v)
        return Dual(self.x+v.x,self.d+v.d)
    __radd__=__add__
    def __neg__(self):return Dual(-self.x,-self.d)
    def __sub__(self,v):return self+(-v)
    def __rsub__(self,v):return (-self)+v
    def __mul__(self,v):
        if not isinstance(v,Dual):v=Dual(v)
        return Dual(self.x*v.x,self.x*v.d+self.d*v.x)
    __rmul__=__mul__
    def __truediv__(self,v):
        return Dual(self.x/v.x,(self.d*v.x-self.x*v.d)/(v.x*v.x))
def jac(z):
    return [[v.d for v in fun(*[Dual(x,int(i==j)) for j,x in enumerate(z)])] for i in range(5)]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
for i,seed in enumerate(seeds):
    m=mp.findroot(fun,seed,tol=mp.mpf('1e-73'))
    inv=mp.matrix(jac(m)).T**-1
    # Exact dyadic centers, approximate inverse and radii.
    B=2**200
    def freeze(x):return iv.mpf(int(x*B))/B
    center=list(map(freeze,m))
    r=iv.mpf(1)/2**125
    box=[x+iv.mpf([-1,1])*r for x in center]
    J=jac(box) # columns
    F=fun(*center)
    for l in range(5):
        row=[freeze(inv[l,j]) for j in range(5)]
        bound=abs(dot(row,F))/r+sum(abs(int(l==j)-dot(row,v)) for j,v in enumerate(J))
        assert bound<iv.mpf('0.001')
    _,h,j=calc(*box)
    assert h>0 and j>0 and abs(h-j)>25
    assert 0<box[-1] and box[-1]<6
    def show(z):
        scale=10**12
        a=int(mp.nint(mp.mpf(z.mid)*scale))
        assert abs(z*scale-a)<iv.mpf('0.5')
        return f"{a//scale}.{a%scale:012d}"
    print("k",show(box[-1]),"shares 01,23",show(h/30720),show(j/30720))
    # Two extra coordinates twist the product arm only, breaking both
    # opposite-edge matches independently. Real angles, not Cayley slopes.
    def grad(t,u):
        x,y=phase(t),phase(u)
        z=cm(x,bar(y))
        k=box[-1]
        w,A,B=72-8*k,3*k,5*k
        return (-2*A*(w*x[1]+B*z[1]),-2*B*(w*y[1]-A*z[1]))
    a,b=grad(*box[:2])
    c,d=grad(*box[2:4])
    assert abs(a*d-b*c)>1
    print("Full seven-variable Jacobian nonsingular.")
