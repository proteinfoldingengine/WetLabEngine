"""Fixed-norm and isotropic controls. Uses the prior exact 27D embedding."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'intrinsic_relative_rank'))
from inherited import a,b,sp,rt,z,x,u,k,eta,ex,eu,identity,q,eq,tr,fro2,I,check,X,eye
if not __debug__:raise RuntimeError('Enable assertions')
p=a/2;g=9*p/4+b/6
B=sp.Matrix([[1,1],[1,-1]])/rt(2)
R,S=identity[1],identity[5]
H=3*R/2+eta*S;G=H.H*H
ep,em=(x-k*u)/rt(1+k*k),(x+k*u)/rt(1+k*k)
d=q(223,263)
eq((ep.H*em)[0],-d)
eq(B.H*G*B,g*sp.Matrix([[1,d],[d,1]]))
km=q(243,263);eq(9*p/(4*g),km)
def test(name,U,V,ref,wp,wm,nrank,ratio):
    A=(rt(p)*sp.Matrix.hstack(wp,wm)*B).applyfunc(sp.simplify)
    C=rt(b)*z*ex
    rows=(A,R,U,C,V,S)
    P=(A.H*A).applyfunc(sp.simplify)
    eq(P,ref)
    for M,v in ((P,a),(R.H*R,a),(S.H*S,b),(C.H*C,b),(R.H*S+S.H*R,0),
                (U.H*U+V.H*V,1),(U.H*V+V.H*U,0)):
        eq(tr(M),v);eq(tr(X*M))
    N=check(rows,True,False,False,True)
    stack=sp.Matrix.vstack(*(sp.Matrix(1,6,list(row)) for row in rows))
    ranks=(A.rank(),N.rank(),stack.rank());assert ranks==(2,nrank,6)
    expected=P.det()*G.det()/(p*g)
    eq(fro2(N),ratio*expected)
    if nrank==1:
        v=B[:,1]
        eq(v.H*N,sp.zeros(1,2))
        Q=eye-A*P.inv()*A.H
        eq(fro2(Q*R*v),km*p)
        eq(Q,(H*v)*(H*v).H/g)
    print(name,'ranks A,N,stack',ranks,'squared comparison norm / threshold',str(ratio)+
          (' outside fraction 243/263' if nrank==1 else ''))
U,V=identity[2],identity[4]
ref=sp.diag(a-b,b)
test('anisotropic loss',U,V,ref,z,(-z+rt(80)*em)/9,1,1)
t0=((40*d)**2-41**2-9**2)/(2*41*9)
assert abs(t0)<1
t=t0+I*rt(1-t0*t0);s=(41*t+9)/(40*d)
eq(t*t.conjugate(),1);eq(s*s.conjugate(),1)
test('anisotropic equality',U,V,ref,(rt(41)*z+rt(40)*ep)/9,
     (rt(41)*t*z+rt(40)*s*em)/9,2,1)
l=rt(q(17,18))
f2=1-l*l*a-(2-l)**2*b
assert f2>0
U=l*rt(a)*u*ex;V=((2-l)*rt(b)*x+rt(f2)*z)*eu
ref=p*sp.eye(2)
test('isotropic loss',U,V,ref,z,em,1,1)
test('isotropic equality',U,V,ref,(rt(d)*z+I*ep)/rt(1+d),
     -(rt(d)*z+I*em)/rt(1+d),2,2/(1+d))
