"""Rational isolating box for the joint primal-dual root. Python 3 + SymPy."""
import sympy as sp
if not __debug__: raise RuntimeError('Enable assertions')
a,b=sp.Rational(9,14),sp.Rational(5,14)
names='x y j w h d q l c B alpha u r L m n tau'
vs=sp.symbols(names)
x,y,j,w,h,d,q,l,c,B,alpha,u,r,L,m,n,tau=vs
# d,q,l are V / sqrt(3) entries; j,w are F=S / sqrt(3) entries.
f=sp.Matrix([
    x*x+y*y-a, 2*x*j-3*y*y, 4*w*w+4*j*j+9*y*y-4*b/3,
    h*h+c*c+3*(d*d+q*q+l*l)-1, h*d+c*l,
    2*(x+j)*c-7*y*d+6*w*q-y*h+2*(x+3*j)*l-2*tau,
    2*a-41*y*y-66*j*j-h*h-3*d*d-3*q*q,
    (L+22*r)*x+(n+21*r)*j-B*c-l,
    (n+21*r)*x+(m+66*r)*j-B*c-3*l,
    -B*(x+j)+alpha*c+u*l,
    -x-3*j+u*c+3*alpha*l,
    (4*L+9*m-12*n)*y+2*h+14*B*d,
    y+2*(alpha+r)*h+2*u*d,
    7*B*y+2*u*h+6*(alpha+r)*d,
    m*w-3*B*q,
    -B*w+(alpha+r)*q,
    tau*tau-sp.Rational(15,49)])
center = sp.Matrix([sp.Rational(v) for v in """
0.78491117817682950320497520748224906443049716040454
0.16362024700569384539558945491221080429198728417334
0.051161684228504519354431767759205136900413185798854
0.23705280919356817767280150305394279267069059572666
-0.12321214962563122240581192853325806744495840826938
-0.0032932243401227569978093469160656323400701686717482
0.0060370494024541828295434096646226511012301958998869
0.57290964694429653873592073174330543025501553800939
-0.00070825347820583644886824528857712061041808723254728
0.016892352735190466630546678228009122024755310179145
0.54599311521813057019904114298588211737519983369174
0.025326749696731386066510629845109197709869330842308
0.11730768005740482259750125666531576740138554124518
-1.9607084184625498989753985804471531755126511451732
0.0012905980949935165759499042796839245612896965592834
-0.77850440407642751680345817457970059313314882445869
0.55328333517248812645418077139748565869041738647023
""".split()])
radius = sp.Rational(1,10**35)
box = dict(zip(vs,center))
def norm(M):return max(sum(abs(v) for v in M.row(i)) for i in range(M.rows))
J=f.jacobian(vs)
A=J.xreplace(box).inv()
res=norm(A*f.xreplace(box))
# The induced infinity norm of J(z)-J(center) is at most rho*max Hessian sum.
M=max(sum(abs(v) for v in sp.hessian(fi,vs)) for fi in f)
lip=norm(A)*M*radius
assert res<radius/2 and lip<sp.Rational(1,2)
assert res<sp.Rational(1,10**46) and lip<sp.Rational(1,10**27)
assert all(abs(v)>radius for v in center)
if __name__=='__main__':
    print('Rational infinity-norm box, radius 1e-35: Newton shift <1e-46, contraction <1e-27. Unique joint root.')
# Exact rational interval helpers. Every endpoint is a SymPy Rational.
class I:
    __slots__=('lo','hi')
    def __init__(self,lo,hi=None):
        self.lo=sp.Rational(lo)
        self.hi=self.lo if hi is None else sp.Rational(hi)
        assert self.lo<=self.hi
    def __neg__(self):return I(-self.hi,-self.lo)
    def __add__(self,v):
        v=interval(v)
        return I(self.lo+v.lo,self.hi+v.hi)
    __radd__=__add__
    def __sub__(self,v):return self+(-interval(v))
    def __rsub__(self,v):return interval(v)+(-self)
    def __mul__(self,v):
        v=interval(v)
        vals=[i*j for i in (self.lo,self.hi) for j in (v.lo,v.hi)]
        return I(min(vals),max(vals))
    __rmul__=__mul__
    def __truediv__(self,v):
        v=interval(v)
        assert v.lo>0 or v.hi<0
        return self*I(1/v.hi,1/v.lo)
    def __rtruediv__(self,v):return interval(v)/self
    def __pow__(self,k):
        assert k>=0 and k==int(k)
        out=I(1)
        for _ in range(int(k)):out=out*self
        return out
def interval(v):
    if isinstance(v,I):return v
    if v in box:return I(box[v]-radius,box[v]+radius)
    return I(v)
intervals={str(v):interval(v) for v in vs}
def enclose(expr):
    ans=I(0)
    for mon,coeff in sp.Poly(expr,*vs,domain=sp.QQ).terms():
        term=I(coeff)
        for power,v in zip(mon,vs):
            if power:term*=interval(v)**power
        ans+=term
    return ans
def check():
    H1=sp.Matrix([[L+22*r,n+21*r,-B,-1],[n+21*r,m+66*r,-B,-3],
                  [-B,-B,alpha,u],[-1,-3,u,3*alpha]])
    H2=sp.Matrix([[L+9*m/4-3*n,sp.Rational(1,2),7*B/2],
                  [sp.Rational(1,2),alpha+r,u],[7*B/2,u,3*(alpha+r)]])
    H3=sp.Matrix([[m,-3*B],[-3*B,3*(alpha+r)]])
    H4=sp.Matrix([[m+66*r,-3],[-3,3*alpha]])
    for H,v,i,scale in [(H1,[x,j,c,l],7,[1]*4),
                        (H2,[y,h,d],11,[4,2,2]),
                        (H3,[w,q],14,[1,sp.Rational(1,3)])]:
        for k,z0 in enumerate(H*sp.Matrix(v)):
            assert sp.expand(z0*scale[k]-f[i+k])==0
        assert enclose(v[0]).lo>0
        for k in range(2,H.rows+1):assert enclose(H[1:k,1:k].det()).lo>0
    assert enclose(H4[0,0]).lo>0 and enclose(H4.det()).lo>0
    assert 0<interval(B).lo<interval(B).hi<1 and interval(r).lo>0
    K12=(x+j)*c-7*y*d/2+3*w*q
    assert enclose(K12).lo>0
    assert enclose(-h).lo>0 and enclose(q).lo>0 and interval(tau).lo>0
    sq=2*enclose(K12)**2/sp.Rational(15,49)
    lo=sp.Rational('0.014280793882093905663343718312')
    hi=lo+sp.Rational(1,10**30)
    assert lo**2<sq.lo<=sq.hi<hi**2
    print('Aligned certificate: PSD blocks of ranks 3, 2, 1, 2. Dual attained.')
    print('0.014280793882093905663343718312 < attained ratio < 0.014280793882093905663343718313')
if __name__=='__main__':check()
