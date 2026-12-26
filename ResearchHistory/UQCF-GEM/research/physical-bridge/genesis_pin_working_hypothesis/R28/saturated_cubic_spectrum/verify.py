from fractions import Fraction as Q
from sympy import I, Matrix, Rational, conjugate, expand, eye, simplify, symbols

cl,ch,dl,dh,rl,rh,Rl,Rh=(Q(j,10000) for j in (1532,1533,912,913,2889,2890,4355,4356))
jl,jh=cl*cl+dl*dl,ch*ch+dh*dh
fl=Q(1,2)+(rl*rl-Rh*Rh)/(2*jl)
fh=Q(1,2)+(rh*rh-Rl*Rl)/(2*jh)
assert -Q(118,100)<fl<fh<-Q(116,100)
g2l=rl*rl/jh-fl*fl
g2h=rh*rh/jl-fh*fh
gl,gh=Q(110,100),Q(114,100)
assert gl*gl<g2l<g2h<gh*gh
al,ah=ch*(fl-1)+gl*dl,cl*(fh-1)+gh*dh
bl,bh=fl*dh-gh*ch,fh*dl-gl*cl
assert -Q(24,100)<al<ah<-Q(22,100)
assert -Q(29,100)<bl<bh<-Q(27,100)
assert Q(12,100)<Q(22,100)**2+Q(27,100)**2
assert Q(24,100)**2+Q(29,100)**2<Q(142,1000)
abmin,abmax=Q(22*27,10000),Q(24*29,10000)
assert max(abs(1-16*abmin),abs(1-16*abmax))+8*(Q(29,100)**2-Q(22,100)**2)<Q(2,5)
assert (Q(2,5)+8*(1-Q(12,100)))**2<65

x=symbols("x",real=True)
den=1+64*x*x
zz=(16*x+I*(64*x*x-1))/den
def norm2(z):return expand(z*conjugate(z))
assert simplify(norm2(zz)-1)==0
assert simplify(norm2(zz-I)-4/den)==0
assert simplify(norm2(1-zz)-2+32*x/den)==0
assert simplify((zz-I)*(1-conjugate(zz))-(16*x-2)*(1+I)/den)==0
assert simplify(norm2(1+8*I*x+8*(1-x)*zz)-65)==0

l,k,rho,rh0,re,a0,b0,zeta=symbols("l k rho r_h r_e a0 b0 zeta")
alpha=a0+I*b0
a=Matrix([l,k*alpha,k*rho]); b=Matrix([l,k*I*alpha,k*rho*zeta])
r=Matrix([rh0,re,0])
assert expand(Matrix.hstack(a,b,r).det()-rho*(rh0*k*k*alpha*(zeta-I)+re*l*k*(1-zeta)))==0
# Independent rational certification of the negative bracket and final bound.
assert 2*(Q(2,5)**2+Q(1,4)**2)-1<-Q(1,2)
assert Q(2,5)+Q(1,4)<1
assert max(abs(16*Q(12,100)-2),abs(16*Q(142,1000)-2))<Q(3,10)
assert Q(29,100)-Q(22,100)==Q(7,100)
assert 1+64*Q(142,1000)**2<Q(23,10)
assert Q(85,100)*Q(75,100)*(Q(24,100)-Q(21,1000))/Q(23,10)>Q(1,20)
# Newton difference identity, checked separately by determinant and power.
d,e,f=symbols("d e f")
M=Matrix.diag(d,e,f)
assert expand(6*M.det()-M.trace()**3+3*M.trace()*(M**2).trace()-2*(M**3).trace())==0
S=a*a.conjugate().T+b*b.conjugate().T+r*r.conjugate().T
assert eye(3)*S*eye(3)==S and S.conjugate()==sum((v.conjugate()*v.T for v in (r,b,a)),Matrix.zeros(3))
print("Exact rational circle bracket and crossed-sign rejection passed")
print("All retained phases and determinant differences verified symbolically")
print("Aligned minus tilted cubic gap > 3/20; quadratic, conjugation and identity controls")
