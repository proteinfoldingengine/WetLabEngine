from sympy import I, Matrix, Rational as Q, conjugate, expand, simplify, sqrt, symbols

x, y, d, ct, st = symbols("x y d ct st", real=True)
def norm2(z):
    return expand(z * conjugate(z))
assert simplify(norm2(1-8*(x-I*y)**2)-(1-8*(x*x+y*y))**2)==32*y*y
# In a frame with C on the positive real axis, reflect the imaginary part.
assert simplify(norm2(x+d*(ct+I*st))-norm2(x+d*(ct-I*st)))==0
# C/w = conjugate(w)+8*rho^2 on the unit circle. Its imaginary
# part cannot vanish for a nonreal w.
rho = symbols("rho", real=True)
assert expand((1+8*rho*(ct+I*st))*(ct-I*st)-8*rho*(ct*ct+st*st))==ct-I*st
p=Q(1,12)+2*sqrt(2)/9
q=Q(1,4)
k=2*sqrt(2)/3
s,t=sqrt(1-p*p),sqrt(1-q*q)
c,d=p/(3*k*s),q/(3*k*t)
r,R=q/(k*s),p/(k*t)
def pos(expr):
    assert simplify(expr).is_positive is True, str(expr)
pos(R-r)
pos(c+d-(R-r))
pos(R+r-c-d)
pos((R-r)**2-(c-d)**2)
pos(r-c)
pos(1-(c+r)**2)
pos(Q(7,8)-(c+r)**2)
# w=i and w=-1 are strict circle crossing cases; the aligned upper
# endpoint is nonreal and therefore follows the same reflection recipe.
pos(c*c+d*d-(R-r)**2)
# An exact endpoint construction. Reduce equalities symbolically in
# center/radius coordinates independently of nested numerical radicals.
D,a,b = symbols("D a b", positive=True)
along=(D*D+a*a-b*b)/(2*D)
off2=a*a-along*along
assert simplify((along-D)**2+off2-b*b)==0
assert simplify(4*D*D*off2-((a+b)**2-D*D)*(D*D-(a-b)**2))==0
# Sign proof for both branches of |1-8x|, 0 <= x < 7/8.
assert expand(8*(1-x)-(1-8*x))==7
assert expand(8*(1-x)+(8*x-1))==7
assert expand((1+8*x)-8*(1-x))==16*x-7
# Gram reconstruction without simplifying nested radicals: the two
# independent determinants factor before substituting exact phases.
A,B,U,V,P,S,Qh,T,K = symbols("A B U V P S Qh T K")
h=Matrix([1,0,0])
aa=Matrix([Q(1,3),K*A,K*U])
bb=Matrix([Q(1,3),K*B,K*V])
yy=Matrix([P,S,0])
zz=Matrix([Qh,T,0])
assert Matrix.hstack(h,aa,yy).det()==-K*S*U
assert Matrix.hstack(h,bb,zz).det()==-K*T*V
assert expand(Matrix.hstack(h,aa,bb).det()-K*K*(A*V-B*U))==0
# Real coefficient conjugation covers both right-site comparisons.
assert expand(norm2(x+d*(ct+I*st))-norm2(x+d*(ct-I*st)))==0
# w=-1 leaves the naive reflection fixed for real nonzero C.
assert simplify((x/conjugate(x))*(-1)+1)==0
# Exact rational chart fixtures test both mechanisms independently.
# These particular coefficients are algebraic controls, not new BDRH fits.
def check_equal(a, b):
    assert simplify(a-b)==0

alpha=Q(3,10)+I/5
r2=norm2(alpha)
C=1+8*r2*I
D=8*(1-r2)
reflected=simplify(C/conjugate(C)*(-I))
assert reflected!=I
check_equal(norm2(reflected),1)
check_equal(norm2(C+D*reflected),norm2(C+D*I))
Cprime=1-8*conjugate(alpha)**2
magnitude=sqrt(norm2(Cprime))
cosine=(49-magnitude**2-D**2)/(2*magnitude*D)
pos(1-cosine*cosine)
phase=simplify((Cprime/magnitude)*(cosine+I*sqrt(1-cosine*cosine)))
check_equal(norm2(phase),1)
check_equal(norm2(Cprime+D*phase),49)
assert -conjugate(alpha)!=-alpha
# Keep the previous forced-tilt witness as a rejecting control.
assert (1-Q(444,1000)**2)*(1-Q(528,1000)**2)>Q(76,100)**2
assert ((1+8*(Q(441,1000)*Q(526,1000)+Q(76,100)))/9)**2>Q(19,20)
pos(Q(9,10)-(65+16*(c*c+d*d-(R-r)**2)/(2*c*d))/81)
assert Matrix.eye(3)*Matrix.hstack(h,aa,bb,yy,zz)==Matrix.hstack(h,aa,bb,yy,zz)
print("Nonreal relative phase: exact amplitude reflection and distinct-phase obstruction")
print("w=-1: exact crossing, radical-axis identities and strict reachability of amplitude 7")
print("Gram rank factors for both tiles and the anchor triple verified")
print("Site conjugation covariance, failed naive endpoint recipe, high-outer control and identity verified")
