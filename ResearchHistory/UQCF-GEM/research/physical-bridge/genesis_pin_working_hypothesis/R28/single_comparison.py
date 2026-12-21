"""F16 single comparison. Python 3 + SymPy, assertions enabled."""
import sympy as s
assert __debug__
V,Q=s.Matrix,s.Rational
e,n,z=s.eye(3).columnspace()
a=5*e/13+12*n/13
b=3*e/5+4*n/5
c=3*e/5-4*n/5
def P(v):
    x,y,w=v
    return V([[1+w,x-s.I*y],[x+s.I*y,1-w]])/2
def score(u,v):
    return s.factor(s.expand((P(u)*P(v)).trace()))
def norm(v): return s.factor(v.dot(v))
for u in (a,b,c):
    assert P(u)**2==P(u) and P(u).trace()==1
for u,v in [(a,b),(a,c),(b,c)]:
    assert 0<score(u,v)<1
alpha,beta=score(a,-e),score(b,-e)
assert (alpha,beta)==(Q(4,13),Q(1,5))
assert score(a,e)<score(b,e)==score(c,e)
assert score(a,-e)>score(b,-e)==score(c,-e)
assert score(a,(3*e+0*n)/4)<score(b,3*e/4)
assert score(a,(4*e+3*n)/5)<score(b,(4*e+3*n)/5) and score(b,(4*e+3*n)/5)>score(c,(4*e+3*n)/5)
print('B>=C only: minima',alpha,beta,'both A/B orders feasible PASS')
t=s.symbols('t',positive=True)
v=((t**2-1)*e+2*t*n)/(1+t**2)
assert norm(v)==1
X,Y=score(b,v)-beta,score(a,v)-alpha
R=s.factor(Y/X)
L=Q(15,13)
assert s.limit(R,t,0,dir='+')==L
assert s.factor(L-R).is_positive
assert s.limit((L*X-Y)/X**2,t,0,dir='+')==Q(25,52)
assert s.factor((score(b,e)-beta)/(score(a,e)-alpha))==Q(39,25)
print('forward',R,'limit',L,'quadratic coefficient 25/52, reverse contact 39/25 PASS')
# General exact boundary: p^2+q^2=1, B-coordinate w and positive transverse root r.
p,q,w,r=s.symbols('p q w r',real=True)
f,g=p*w-q*r,q*w+p*r
assert s.expand(f**2+g**2-(p**2+q**2)*(w**2+r**2))==0
assert s.expand((1+p*w)**2-q**2*(1-w**2)-(w+p)**2-(1-p**2-q**2)*(1-w**2))==0
for u in [Q(-3,5),Q(-1,2),0,Q(1,2),1]:
    opt=u*b+s.sqrt(1-u*u)*(-4*e/5+3*n/5)
    assert norm(opt)==1 and opt.dot(n)>=0 and opt.dot(b)==u
    assert s.simplify(2*score(a,opt)-1-(63*u+16*s.sqrt(1-u*u))/65)==0
print('boundary identities and five exact optimizer checks PASS')
# A>=B alone permits -b with B=0 and nonminimal A. Move slightly toward -a.
assert score(b,-b)==0<score(a,-b)
u=-(9*b+a)/10
assert score(b,u)<score(a,u)<score(a,-b)
print('A>=B only: zero denominator with nonminimal numerator PASS')
# Rotate a off the shared plane while keeping its n component.
d=3*e/13+12*n/13+4*z/13
assert norm(d)==1 and d.dot(n)==a.dot(n)
u=-(3*e+4*z)/5
assert score(d,u)==alpha<score(d,-e)
assert score(b,u)==score(c,u)>beta
print('out-of-plane perturbation separates minima PASS')
# Padded joint plane: external ray has scores zero, finite maximum witnessed
# at the common floor of the unpadded example.
# the two-axis linear functional (a-Lpad*b). Its n component is negative.
lp=Q(20,13)
assert score(a,-e)/score(b,-e)==lp and (a-lp*b).dot(n)<0
assert (a-lp*b).dot(e)==1-lp
print('exterior contact',lp,'PASS')
# Global best quadratic coefficient at w=p, and its different near-floor limit.
W=s.symbols('W',real=True)
D=Q(16,65)
den=1+Q(3,5)*W+Q(4,5)*s.sqrt(1-W**2)
coefficient=2*D/(Q(4,5)*den)
assert coefficient.subs(W,Q(3,5))==Q(4,13)
assert coefficient.subs(W,-Q(3,5))==Q(25,52)
print('best uniform coefficient 4/13 and near-floor coefficient 25/52 PASS')
