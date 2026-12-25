import sympy as s
from itertools import product
I=s.I
phases=[1,-1,I,-I,(3+4*I)/5]
roots=[(s.Rational(3,5),s.Rational(4,5)),(s.Rational(4,5),s.Rational(3,5)),(s.Rational(5,13),s.Rational(12,13))]
counts=dict(states=0,collisions=0,reflection=0,covariance=0,antipodal=0,stationary=0,endpoint=0)
def eq(a,b):
    assert (a-b).applyfunc(s.simplify)==s.zeros(*a.shape)
for d,(b,c) in product([3,4,9],roots):
    E=s.eye(d); v=E[:,0]; w=E[:,1]; Q=v*v.H; W=w*w.H; P=E-Q; S=Q+W; R=E-2*Q; a=b*c/(d-1)
    center=(E-b*b*Q-c*c*W)/(d-1)
    def rho(z):
        u=b*v+c*z*w
        return (E-u*u.H)/(d-1)
    out0=(P*rho(1)*P)/(s.trace(P*rho(1)))
    for z in phases:
        x=rho(z); y=rho(-z); U=E+(z-1)*W
        eq(x,U*rho(1)*U.H); eq(P,U*P*U.H); counts['covariance']+=1
        eq(P*x*P/s.trace(P*x),out0); eq(U*out0*U.H,out0); counts['collisions']+=1
        eq(R*x*R,y); eq(R*R,E); eq(P*R,R*P); assert s.simplify(s.trace(Q*x*P*y))==-a*a; counts['reflection']+=1
        eq((x-y)**2,4*a*a*S); eq((x-center)**2,a*a*S); eq((x+y)/2,center); counts['antipodal']+=1
        eq(E*x*E,x); eq(E*out0*E,out0); counts['stationary']+=1
        counts['states']+=1
for d,b in product([3,4,9],[0,1]):
    E=s.eye(d); v=E[:,0]; w=E[:,1]; Q=v*v.H; R=E-2*Q; u=b*v+(1-b)*w; x=(E-u*u.H)/(d-1)
    eq(R*x*R,x); counts['endpoint']+=1
print(counts)
