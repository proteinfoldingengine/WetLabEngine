"""Verify all missing-edge classes. Python with mpmath, assertions enabled."""
from mpmath import mp,iv
if not __debug__:
    raise RuntimeError("Run without -O")
mp.dps=85
iv.dps=72
def cm(z,w):
    a,b=z;c,d=w
    return a*c-b*d,a*d+b*c
def bar(z):return z[0],-z[1]
def phase(t):
    return (1-t*t)/(1+t*t),2*t/(1+t*t)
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
from itertools import combinations
seeds=[
(0, None, 0, [-33.02074254168557, -0.06201811432383318, 20.444219490167118, 0.00047724870060134614, -0.49468870627065636, -0.49347866981001615, 1.6669661290861224]),
(0, None, 20, [-36.04487123964533, 0.08744713761447374, -12.110233091790594, -8.756424067406879e-05, 0.49362668090997003, 0.4947101845248562, 1.6667088768947027]),
(1, None, 0, [1.2314894813510897, -0.8680807890223232, -29.583651324786697, -2.646580945983612, 0.3410147617836901, -31.19349905765881, 0.8086957160397356]),
(1, None, 20, [1.2680981146602226, -0.8452781060806234, -28.635734196990867, -2.5502518299426744, 0.355110838705969, -31.339522018533092, 0.8087160798145485]),
(2, None, 0, [1.0763773801920289, -0.8478030717664468, 19.20635370202157, -3.248217534322418, 0.35458594152519135, 20.698099476018378, 0.8094241335611527]),
(2, None, 20, [1.0912109922740418, -0.8347042913751791, 18.883669308600403, -3.1663436420560562, 0.36265108354357206, 20.779709217779374, 0.8094450685273831]),
(0, 5, 0, [-0.005674559394262498, 0.9951555328928866, 0.9825454736647246, 12.622551956877572, 0.04115428553126447, 35.844502163366116, 1.0059111635368192]),
(1, 4, 0, [1.158719309994548, -0.9336018575932606, -24.35041714387344, -2.8693248016732653, 0.2995326500147955, -23.11919117162234, 0.8093509126414573]),
(2, 3, 0, [-1.1811816440830172, 0.832829125926549, 27.87814224870538, 2.8109442754345895, -0.3646975659055507, 28.62798418048827, 0.8083222473169892]),
(0, 1, 0, [-1.3249145881174489, 0.8241554203821044, 23.870816236821142, 2.4075095843962444, -0.37093113769954916, 25.589126141956093, 0.8091812606283223]),
(0, 2, 0, [-35.973732658290665, 0.080831035564718, -13.17087303378564, 0.00029086013912303226, 0.49403119874964263, 0.495175158253809, 1.6667094646174079]),
(1, 2, 0, [-5.970684901479843e-05, -0.9987494019623518, -1.0013713531094888, -10106.334522727588, -0.01029366708324266, 88.40508391070698, 1.0000000091021766]),
]
edges=list(combinations(range(4),2))
def maps(*v):
    x=[(1,0)]+list(map(phase,v[:3]))
    y=[(1,0)]+list(map(phase,v[3:6]))
    k=v[6]
    g={}
    for i,j in edges:
        a,b=cm(bar(x[i]),x[j]),cm(bar(y[i]),y[j])
        g[i,j]=(72-8*k+3*k*a[0]+5*k*b[0],3*k*a[1]+5*k*b[1])
    def n(p):return p[0]*p[0]+p[1]*p[1]
    def minor(i,j,l):
        a,b,c=g[i,j],g[j,l],g[i,l]
        return 72**3-72*(n(a)+n(b)+n(c))+2*cm(cm(a,b),bar(c))[0]
    h=[minor(*(j for j in range(4) if j!=i)) for i in range(4)]
    return [n(g[e]) for e in edges]+[sum(h)]+[a/sum(h) for a in h]
def jac(z):
    return [[u.d for u in maps(*[Dual(x,int(i==j)) for j,x in enumerate(z)])] for i in range(7)]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def freeze(x):return iv.mpf(int(x*2**200))/2**200
def show(z):
    scale=10**9
    a=int(mp.nint(mp.mpf(z.mid)*scale))
    assert abs(z*scale-a)<iv.mpf('0.5')
    return f"{a//scale}.{a%scale:09d}"
assert len(seeds)==12
seeds.append((None,None,-1,[1.301606453,-.837735645,-23.6647333,-2.46557598,.360989441,-25.7070086,.809183677]))
for e,f,s,seed in seeds:
    rhs=[int(i==e)-int(i==f) for i in range(6)]+[-s]
    target=[x+y for x,y in zip([3844,4770,3490,3490,4770,3844,30720],rhs)]
    if e is None:target[-1]=30720
    def fun(*v):return [a-b for a,b in zip(maps(*v),target)]
    m=mp.findroot(fun,seed,tol=mp.mpf('1e-73'))
    inv=mp.matrix([v[:7] for v in jac(m)]).T**-1
    c=list(map(freeze,m))
    r=iv.mpf(1)/2**125
    box=[x+iv.mpf([-1,1])*r for x in c]
    J=jac(box)
    F=fun(*c)
    vel=[]
    for i in range(7):
        row=[freeze(inv[i,j]) for j in range(7)]
        err=sum(abs(int(i==j)-dot(row,v)) for j,v in enumerate(J))
        assert abs(dot(row,F))/r+err<iv.mpf('1e-12')
        vel.append(dot(row,rhs))
    assert box[6]>0 and box[6]<6
    # Enclose true velocity from the Neumann series remainder.
    radius=max(abs(z) for z in vel)*iv.mpf('2e-12')
    speed=[z+iv.mpf([-1,1])*radius for z in vel]
    shares=maps(*box)[7:]
    if e is not None:assert all(abs(shares[i]-shares[j])>iv.mpf('1e-7') for i,j in edges)
    assert all(z>0 for z in shares)
    assert abs(dot(speed,[v[7] for v in J]))>iv.mpf('1e-10')
    print(e,f,s,show(box[6]),*map(show,shares),flush=True)
