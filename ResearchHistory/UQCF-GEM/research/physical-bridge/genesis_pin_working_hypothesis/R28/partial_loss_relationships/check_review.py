"""Recompute the two review challenges and all four plane fractions."""
import geometry as geo
from inherited import (a,b,x,u,z,k,k2,rt,q,sp,eq,eye,identity,D,Wi,base,priors,
                       eta,X,target,effects,gram,pull,tr,fro2,ex)
if not __debug__:
    raise RuntimeError("Enable assertions")
v = q(200,16569)
L, M = b+(a-b)*k2, (a-b)+b*k2
eq((L+M)*(v-q(1,10000))-(a-b)*b,-q(2367,2800000))
R,U,V,S = identity[1],identity[2],identity[4],identity[5]
C = rt(b)*z*ex
H = 3*R/2+eta*S
for sign in [-1,1]:
    A = (x+sign*k*u)*rt(v)*sp.Matrix([[1,1]])+z*sp.Matrix([[a-b,-b]])/rt(a)
    rows = A,R,U,C,V,S
    N = H.H*A
    eq(A.H*A,sp.diag(a-b,b))
    eq(24*pull(gram,rows),24*D)
    eq((R+eta*S).H*U+V.H*(S+eta*R),target)
    eq((3*S/2+eta*R).H*C,sp.zeros(2))
    assert (A.rank(),N.rank(),sp.Matrix.vstack(*(r.reshape(1,6) for r in rows)).rank())==(2,1,6)
    rr = tuple(r*Wi for r in rows)
    count = sum(tr(B*(pull(E,rr)-pull(E,base)))==0 for E in effects for B in priors)
    assert count==(30 if sign<0 else 26)
    assert (tr(N)==0)==(tr(X*N)==0)==(sign<0)
    print("u sign",sign,"passes",count,"of 30, ranks 2/1/6")
d,ep,em,B,t,s=geo.d,geo.ep,geo.em,geo.B,geo.t,geo.s
cases = [
    (z,(-z+rt(80)*em)/9,q(243,263)),
    ((rt(41)*z+rt(40)*ep)/9,(rt(41)*t*z+rt(40)*s*em)/9,q(14347707,15424687)),
    (z,em,q(243,263)),
    ((rt(d)*z+sp.I*ep)/rt(1+d),-(rt(d)*z+sp.I*em)/rt(1+d),q(223,243))]
for wp,wm,expected in cases:
    A = sp.Matrix.hstack(wp,wm)
    P = (A.H*A).applyfunc(sp.simplify)
    normal = (eye-A*P.inv()*A.H).applyfunc(sp.simplify)
    frac = sp.factor(fro2(normal*x))
    eq(frac,expected)
    print("outside",frac)
assert 0 < cases[3][2] < q(242,263) < cases[0][2] < cases[1][2] < 1
print("Below-floor surplus -2367/2800000. Four fractions and both review controls verified.")
