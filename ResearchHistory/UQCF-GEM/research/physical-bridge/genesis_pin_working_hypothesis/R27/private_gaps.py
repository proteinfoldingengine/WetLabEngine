"""Exact R27 private-gap controls. Run with SymPy and assertions enabled."""
import contextlib
import io
import sympy as s
if not __debug__:
    raise RuntimeError("Enable assertions")
with contextlib.redirect_stdout(io.StringIO()):
    from intersection_branches import V,B,proj,zero,I
Id=s.eye(3)
P=[proj(V.row_join(B)[:,i]) for i in range(7)]
D=P[0]-P[2]
L=P[1]-P[3]
K=s.sqrt(46)/24
a=s.Rational(59,69)
b=16*s.sqrt(5)/69
assert a**2+b**2==1
f,g,n=Id[:,0],Id[:,1],Id[:,2]
def S(u,v):
    return u*v.H+v*u.H
assert zero(D-K*S(f,g)) and zero(L-a*D-K*b*S(f,n))
def score(X,M):
    return s.simplify((X*M).trace())
u,v=s.symbols('u v', real=True)
Lu=a*D+K*b*S(f,(u+I*v)*n)
for j,sign in [(0,1),(2,-1),(1,1),(3,-1)]:
    d=sign*score(P[j],D)
    private=sign*score(P[j],Lu)
    assert d==(s.Rational(69,864) if j%2==0 else s.Rational(59,864))
    if j%2==0:
        assert s.simplify(private-a*d)==0
    else:
        assert s.simplify(private.subs({u:0,v:0})-a*d)==0
        assert s.simplify(s.diff(private,u)**2+s.diff(private,v)**2-2*(s.Rational(1280,59616))**2)==0
    print('Original',j,'shared',d,'private',s.factor(private))
assert all(score(P[j],D)==0 for j in (4,5,6))
lower=(3481-1280*s.sqrt(2))/59616
assert lower>0 and lower<a*s.Rational(69,864)
print('Original-state sharp uniform floor',s.N(lower,12),'relative',s.N(lower*864/59,12))
rho=(59*P[1]+69*P[2])/128
assert score(rho,L)==0 and score(rho,D)==-s.Rational(10,864)
mid=(P[1]+P[2])/2
assert score(mid,L)==-score(mid,D)==s.Rational(5,864)
print('Mixture tie and reversal controls PASS')
# Three equidistant residual directions and the two exact transition witnesses.
roots=[s.Integer(1),(-1+I*s.sqrt(3))/2,(-1-I*s.sqrt(3))/2]
gaps=[a*D+K*b*S(f,z*n) for z in roots]
assert zero(sum(gaps,s.zeros(3))-3*a*D)
R=s.Matrix([[s.re(z),s.im(z)] for z in roots])
assert R.T*R==s.Rational(3,2)*s.eye(2)
def pure(x,w):
    q=(f+x*g+w*n)/s.sqrt(2)
    assert s.simplify((q.H*q)[0]-1)==0
    return q*q.H
for r,m,w in [(s.Rational(1,2),2,1),(s.Integer(1),1,-1)]:
    tau=b*r/s.sqrt(a*a+b*b*r*r)
    witness=pure(tau,w*s.sqrt(1-tau**2))
    assert s.simplify(score(witness,D)-K*tau)==0
    values=[score(witness,G) for G in gaps]
    assert values.count(0)==m
    print(m,'ties, sharp fraction squared',s.factor(tau**2),'fraction',s.N(tau,12),'absolute gap',s.N(K*tau,12))
# At every nonzero shared magnitude, the all-unequal private-pair control.
x=s.symbols('x',real=True)
state=(f*f.H+g*g.H+x*S(f,g))/2
assert score(state,D)==K*x
assert all(s.simplify(score(state,G)-a*K*x)==0 for G in gaps)
print('Continuous no-tie control PASS')
# Squared distance of the origin to the real affine hull of k simplex vertices.
for m in range(3,13):
    for k in range(1,m+1):
        gram=(m*s.eye(k)-s.ones(k))/(m-1)
        r2=s.Rational(m-k,k*(m-1))
        assert gram*s.ones(k,1)/k==s.ones(k,1)*r2
print('Simplex affine distances through m=12 PASS')
print('PASS')
