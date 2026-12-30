"""F16 ordered rays. Exact symbolic and finite controls. Python 3, SymPy."""
import sympy as S
assert __debug__
Q,V=S.Rational,S.Matrix
z=V([0,0,1])
zero=V([0,0,0])
def P(r):
    x,y,t=r
    return V([[1+t,x-S.I*y],[x+S.I*y,1-t]])/2
def prob(a,v): return S.factor((1+a.dot(v))/2)
def check(triple,v):
    assert v.dot(v)<=1
    values=[prob(a,v) for a in triple]
    assert values[0]>=values[1]>=values[2]>=0
    for a,p in zip(triple,values):
        assert S.simplify((P(a)*P(v)).trace()-p)==0
    return values
base=[V([1,0,0]),V([Q(3,5),Q(4,5),0]),V([0,-1,0])]
direction=V([3,-1,0])
t=S.symbols('t', positive=True)
for h in [S.Integer(0),Q(4,5)]:
    a,b,c=tri=[S.sqrt(1-h*h)*r+h*z for r in base]
    for r in tri:
        assert P(r)**2==P(r) and P(r).trace()==1
    for u,v in [(a,b),(b,c),(a,c)]:
        assert 0<S.simplify((P(u)*P(v)).trace())<1
    assert b==h*z+(a-b)/2+Q(2,3)*(b-c)
    q=(1-h)/2
    assert check(tri,-z)==[q]*3
    v=(2*t*direction-(1-10*t*t)*z)/(1+10*t*t)
    assert S.factor(v.dot(v))==1
    assert prob(b,v)==prob(c,v)
    ratio=S.factor((prob(a,v)-q)/(prob(b,v)-q))
    assert S.limit(ratio,t,0,dir='+')==3
    for j in (4,16,64):
        w=v.subs(t,Q(1,j))
        A,B,C=check(tri,w)
        assert A>B==C and B>q
        assert ((A-q)/(B-q)==3)==(h==0)
    print('tie height',h,'floor',q,'ratio',ratio,'limit 3 PASS')
# A slack at the common minimizing state
a,b,c=tri=[V([Q(5,13),Q(12,13),0]),V([Q(3,5),Q(4,5),0]),V([Q(3,5),-Q(4,5),0])]
assert a==Q(25,39)*(b+c)/2+Q(15,26)*(b-c)
alpha,beta,low=check(tri,V([-1,0,0]))
assert (alpha,beta,low)==(Q(4,13),Q(1,5),Q(1,5))
v=V([t*t-1,2*t,0])/(1+t*t)
ratio=S.factor((prob(a,v)-alpha)/(prob(b,v)-beta))
assert S.limit(ratio,t,0,dir='+')==Q(15,13)
for j in (5,10,100):
    A,B,C=check(tri,v.subs(t,Q(1,j)))
    assert (A-alpha)/(B-beta)<Q(15,13)
print('slack floors',alpha,beta,'ratio',ratio,'limit 15/13 PASS')
# Orthogonal padding multiplies all scores by one common population.
A,B,C=check(tri,V([0,1,0]))
for p in [Q(1,9),Q(2,5),S.Integer(1)]:
    assert p*A/(p*B)==A/B
print('padding invariance PASS')
# Three independent rays e0,e1,e2 on their support.
# The ordered simplex has min A=1/3, min B=0.
for n in [4,10,100]:
    A,B,C=1-Q(1,n),Q(1,n),0
    assert A>=B>=C and (A-Q(1,3))/B==2*Q(n,3)-1
print('independent triple divergence PASS')
# Sorted witness: closest pair a,b of the height-zero triple.
a,b,c=base
m=(a+b)/2
v0=-m/S.sqrt(m.dot(m))
beta=prob(b,v0)
assert prob(a,v0)==beta<prob(c,v0)
assert a.dot(b)>max(b.dot(c),a.dot(c))
v=(1-t)*v0-t*c
assert S.diff(prob(c,v),t)<0
assert S.diff(prob(a,v),t)>0
for j in (10,100):
    w=v.subs(t,Q(1,j))
    A,B,C=sorted([prob(r,w) for r in base],reverse=True)
    assert A==prob(c,w)<prob(c,v0) and B>beta
print('sorted closest pair: median rises while largest falls PASS')
