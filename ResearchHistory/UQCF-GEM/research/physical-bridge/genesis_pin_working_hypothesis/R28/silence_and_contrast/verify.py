"""Exact checks for the calibrated tradeoff. Run with python3 -B verify.py."""
from pathlib import Path
import sys
import runpy
import sympy as sp
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
parent = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(parent/'intrinsic_relative_rank'))
floor = runpy.run_path(str(parent/'calibrated_response_floor'/'verify_floor.py'))
from inherited import (a,b,rt,eta,sp,eq,tr,X,Wi,priors,identity,rows,badgram,badsign,
                       q,h,fro2,eye,pull,gram,D,base,target,effects,z,J,k,x,u,ex)
import triplet
import matched
# Bound the five multipliers and the additional costs in the projected proof.
assert all(abs(row[7]) < 10**8 for row in floor['data']) # entry m
assert b/3 < q(1,4) and a/2 > q(1,4)
assert q(37,400)/260 < q(1,100)
assert 66*q(101,100)+42 < 110
assert 3*42 <= 260 and 22*9 <= 200 and 42+110 <= 260
assert q(13,20)*260 > 168 and q(13,20)*200 > 117
assert 36+2+10+110 < q(13,20)*260
assert 260*q(1,3000)+200*q(1,3000)**2 < q(37,400)
print('All five inherited charts and the new perturbation constants pass.')
p=a/2
g=9*p/4+b/6
kappa=9*p/(4*g)
eq(kappa,q(243,263))
eq((1-kappa)/(1+kappa),q(10,253))
# Symbolic scalar stock identity with freely varying r, s, u, P11, C22.
r,s,y,P,C=sp.symbols('r s y P C',real=True)
t=a+22*(r-s)-14*rt(3)*y+(a-b)-P+C
W=a*(b+3*r-s-2*rt(3)*y)+b*(a-r+3*s+2*rt(3)*y)+b*t+a*(1-t)-4*a*b
L=P+4*a-4*r+27*s+12*rt(3)*y
eq(L-q(20,7),q(25,2)*r+q(7,2)*s+C+q(7,2)*W)
eq(q(20,7)/(5*a+27*b),q(2,9))
print('Symbolic sum of squares and normalized 2/9 endpoint pass.')
# Symbolic crossed overlaps, allowing either off-diagonal coefficient to vanish.
d0,d1,v,w=sp.symbols('d0 d1 v w',real=True)
def cross(i,j):
    return (1-i)*(1+j)*v+(1+i)*(1-j)*w
eq(cross(d0,d1)+cross(d1,d0)-cross(d0,d0)-cross(d1,d1),(d0-d1)**2*(v+w))
eq(cross(d0,d1)-cross(d1,d0),2*(d1-d0)*(v-w))
eq(cross(d0,d1)*cross(d1,d0)-cross(d0,d0)*cross(d1,d1),4*(d1-d0)**2*v*w)
O=sp.Matrix([[1,1],[1,-1]])/rt(2)
B=[(Wi*prior*Wi).applyfunc(sp.simplify) for prior in priors]
ts=(-2/rt(15),-2/rt(5))
for mat,dt in zip(B,ts):
    eq(mat,sp.eye(2)+dt*X)
def simplified(mat):
    return mat.applyfunc(sp.simplify)
def audit(name,rr,expected,cal=True):
    A,R,U,C,V,S=rr
    H=3*R/2+eta*S
    N=simplified(H.H*A)
    Np=simplified(O*N*O)
    eq(Np[0,0]);eq(Np[1,1])
    AA=[simplified(A*m*A.H) for m in B]
    HH=[simplified(H*m*H.H) for m in B]
    K=simplified((R+eta*S).H*U+V.H*(S+eta*R))
    T=simplified(24*pull(gram,rr))
    assert (K==target)==(name!='without signed K')
    assert (T==24*D)==(name!='without Gram')
    for mat,val in [(A.H*A,a),(R.H*R,a),(C.H*C,b),(S.H*S,b),(R.H*S+S.H*R,0),
                    (U.H*U+V.H*V,1),(U.H*V+V.H*U,0)]:
        eq(tr(mat),val);eq(tr(X*mat))
    raw=tuple(row*Wi for row in rr)
    for E in effects:
        diff=pull(E,raw)-pull(E,base)
        for prior in priors: eq(tr(prior*diff))
    for ai,hi in zip(AA,HH): eq(tr(ai),a);eq(tr(hi),2*g)
    m,n=[sp.simplify(sp.Abs(Np[i,j])**2) for i,j in [(0,1),(1,0)]]
    eq(m+n,fro2(N))
    cs=sp.Matrix(2,2,lambda i,j:tr(AA[i]*HH[j]))
    for i in range(2):
        for j in range(2):
            eq(cs[i,j],cross(ts[i],ts[j]).subs({v:m,w:n}))
    gain=sp.simplify((cs[0,1]+cs[1,0]-cs[0,0]-cs[1,1])/(ts[0]-ts[1])**2)
    eq(gain,m+n)
    eq(tr((AA[1]-AA[0])*(HH[1]-HH[0])),-gain*(ts[0]-ts[1])**2)
    leak=sp.simplify(sum(fro2(z.H*r0) for r0 in (A,R,U)))
    assert (leak==0)==(expected=='silent')
    for prior in priors: assert (J(rr,prior,z)==0)==(leak==0)
    if gain:
        imbalance=sp.simplify(abs(m-n)/(m+n))
        assert (imbalance==1)==(N.rank()==1)
        if leak==0:
            assert imbalance<=q(10,253)
            assert min(m,n)>=q(9,4)*sp.simplify((A.H*A).det())
    else:
        imbalance='undefined'
    if cal:
        assert leak>q(1,3000)**2 or min(m,n)>0
        assert rt(leak)+rt(min(m,n)/p)>q(1,3000)
        if leak==0: assert gain>a/3000**2
        Y=2*R+3*rt(3)*S
        F=simplified(A.H*A+Y.H*Y)
        eq(tr(F),q(90,7))
        bracket=(fro2(rt(a)*(rt(3)*R[:,1]+S[:,1])-rt(b)*U[:,0])
                +fro2(rt(b)*(R[:,0]+rt(3)*S[:,0])-rt(a)*V[:,1])
                +b*fro2(V[:,0])+a*fro2(U[:,1]))
        eq(F[0,0]-q(20,7),q(25,2)*fro2(R[:,1])+q(7,2)*fro2(S[:,0])+fro2(C[:,1])+q(7,2)*bracket)
        assert F[0,0]>=q(20,7)
        iff=(simplified(R.H*R)==sp.diag(a,0) and simplified(S.H*S)==sp.diag(0,b)
             and simplified(C.H*C)==sp.diag(b,0) and simplified(U.H*U+V.H*V)==D)
        assert (F[0,0]==q(20,7))==iff
    else:
        eq(leak);eq(gain)
    print(name,'30/30, ranks',A.rank(),N.rank(),'leak squared',leak,'scaled gap',gain,'imbalance',imbalance)
    return gain,imbalance
audit('identity',identity,'positive')
audit('compensated',rows,'silent')
audit('full stack',triplet.silent,'silent')
audit('matched loss',matched.loss,'positive')
audit('matched equal',matched.equal,'positive')
for sign in (-1,1):
    A=(x-sign*k*u)*rt(q(200,16569))*sp.Matrix([[1,sign]])+z*sp.Matrix([[a-b,-sign*b]])/rt(a)
    rr=(A,*identity[1:3],rt(b)*z*ex,*identity[4:])
    audit('four stocks '+str(sign),rr,'positive')
audit('without Gram',badgram,'silent',False)
audit('without signed K',badsign,'silent',False)
print('PASS. Seven calibrated examples and two separate rejection controls.')
# Attain the balance ceiling using only the reduced plane assumptions.
# Columns in the X eigenbasis. No full calibration is claimed here.
At=rt(p)*sp.Matrix.hstack(u,x)
Rt=rt(p)*sp.Matrix.hstack(x,u)
St=rt(b/2)*sp.Matrix.hstack(u,z)
Ht=3*Rt/2+eta*St
At[:,0]=rt(p/g)*(3*rt(p)*u/2-eta*rt(b/2)*x)
Nt=simplified(Ht.H*At)
for j in (0,1):
    eq(Nt[j,j]);eq(fro2(At[:,j]),p);eq(fro2(Rt[:,j]),p)
    eq(fro2(St[:,j]),b/2);eq((Rt[:,j].H*St[:,j])[0])
eq(fro2(z.H*At)+fro2(z.H*Rt))
sv=[sp.simplify(fro2(Nt[:,j])) for j in (0,1)]
eq(min(sv)/max(sv),kappa)
eq((max(sv)-min(sv))/sum(sv),q(10,253))
print("Reduced plane control attains 10/253. No full calibration asserted.")
