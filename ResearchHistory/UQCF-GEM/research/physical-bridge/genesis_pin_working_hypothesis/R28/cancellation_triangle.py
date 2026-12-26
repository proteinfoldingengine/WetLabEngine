"""F16 / Q02-R28-CANCELLATION-TRIANGLE. Python 3 + SymPy with assertions."""
import sympy as s
from itertools import permutations
R=s.Rational
def clean(A): return A.applyfunc(s.simplify)
def eq(a,b): assert s.simplify(s.expand_complex(a-b))==0, (a,b)
def dot(a,b): return s.simplify((a.H*b)[0])
def sq(t): return s.simplify(t*s.conjugate(t))
def ray(x): return x*x.H
def unit(x): return x/s.sqrt(dot(x,x))
def check(name,rays,zeros):
    I=s.eye(rays[0].rows)
    m=s.Matrix.hstack(*rays)
    for r in rays: eq(dot(r,r),1)
    G=clean(m.H*m)
    det=s.simplify(G.det())
    assert det>=0
    ov=lambda i,j:sq(G[i,j])
    D=lambda i,j:1-ov(i,j)
    ans={}
    for i,j,k in permutations(range(3)):
        b,a,z=[rays[n] for n in (i,j,k)]
        X,Y,Z=ov(i,j),ov(i,k),ov(j,k)
        T=dot(b,a)*dot(a,z)*dot(z,b)
        amp=dot(b,(I-ray(a))*(I-ray(z))*b)
        p=sq(amp)
        eq(amp,1-X-Y+T)
        eq(2*s.re(amp),det+D(i,j)+D(i,k)-D(j,k))
        eq(p,(1-X-Y)*det+Z*(1-X)*(1-Y))
        eq(sq(T),X*Y*Z)
        if i in ans: eq(ans[i][1],p)
        ans[i]=(amp,p)
        if D(j,k)<=max(D(i,j),D(i,k)) and min(D(i,j),D(i,k))>0:
            assert p>0
    for i,j,k in permutations(range(3)):
        eq(s.re(ans[i][0])+s.re(ans[j][0]),det+D(i,j))
    assert [i for i in range(3) if ans[i][1]==0]==zeros
    print(name,'Gram',det,'p',*[ans[i][1] for i in range(3)])
    return [ov(0,1),ov(0,2),ov(1,2)],det,ans
z,x,u=s.eye(3).columnspace()
a=unit(z+x)
arch=check('archive',[unit(z+x+u),a,z],[])
eq(arch[2][0][1],R(1,9))
# p on the uncompressed selected ray is 1/9, scaled by 9/110.
eq(R(9,110)*arch[2][0][1],R(1,110))
b=unit(3*z+x+u)
c=(3*z+(11+s.I*s.sqrt(95))*x/12+u/s.sqrt(2))/s.sqrt(11)
r=check('silent',[b,a,z],[0])
t=check('same pairs',[c,a,z],[])
assert r[0]==t[0]==[R(8,11),R(9,11),R(1,2)]
eq(r[1],R(1,22)); eq(t[1],R(1,44))
eq(t[2][0][1],R(3,242))
check('dependent',[a,x,z],[0])
check('dependent nonorthogonal',[unit(z+2*x),a,z],[])
check('orthogonal',[u,x,z],[])
check('repeat',[a,a,z],[0,1])
check('complex four coordinates',[unit(s.Matrix(v)) for v in
    [[1,1,s.I,2],[s.I,2,1,1],[2,1,0,1]]],[])
# Arbitrary-block failure even for a noncancelling selected b
b=unit(2*z+x+2*u)
check('fixed b active',[b,a,z],[])
h=(s.eye(3)-ray(z))*(s.eye(3)-ray(a))*b
outside=a.cross(b)
v=unit(b-outside*dot(h,b)/dot(h,outside))
eq(dot(h,v),0)
assert sq(dot(b,v))-sq(dot(a,v))>0
print('other block: positive order, silent PASS')
