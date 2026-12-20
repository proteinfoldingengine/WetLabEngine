"""Exact controls. Python 3 with SymPy and assertions enabled."""
from itertools import combinations
from sympy import Matrix, Rational as Q, sqrt, simplify, eye, I, diag, trace, acos, pi
def sq(v):return simplify(v.dot(v))
def ball(V):
    B=Matrix.hstack(*(x-V[0] for x in V[1:]))
    G=(B.T*B).applyfunc(simplify)
    u=(G.inv()*G.diagonal().T/2).applyfunc(simplify)
    assert min(u)>0 and simplify(sum(u))<1
    c=(V[0]+B*u).applyfunc(simplify)
    r=sq(c-V[0])
    assert all(sq(c-x)==r for x in V)
    return c,r
def sig(v):
    a,b,c=v
    return Matrix([[c,a-I*b],[a+I*b,-c]])
def pts(rows):return [Matrix(r)/1000 for r in rows]
X=pts([(601,600,600),(600,-602,-600),(-600,600,-603),(-604,-600,600)])
Y=pts([(110,170,260),(120,-180,-270),(-130,190,-280),(-140,-200,290)])
a,r=ball(X)
b,s=ball(Y)
assert r==Q(2086981661891212798849,1927025532837596304000)
assert s==Q(3274579954971,25743446440000)
B=2-sqrt(r)
assert 1/B>Q(10424,10000) and B>sqrt(s)
print('Old family, normalized distance multipliers',float(1/B),float(1/sqrt(s)))
E=eye(2)
edges=list(combinations(range(4),2))
for i,j in edges:
    d=Y[i]-Y[j]
    assert sq(d)>0 and sig(d)**2==sq(d)*E
    assert sq(d)<4*s
def hinge(c):
    h=sqrt(Q(48,25))
    return [Matrix([Q(4,5),0,0]),Matrix([-Q(4,5),0,0]),
            Matrix([0,h,0]),Matrix([0,h*c,h*sqrt(1-c*c)])]
cut=Q(32,75)/(B**2-Q(16,25))-1
assert Q(52216,100000)<cut<Q(52217,100000)
print('Cosine threshold',float(cut),'degrees',float(acos(cut)*180/pi))
print('Maximum sixth length',float(sqrt(Q(96,25)*(1-cut))))
for c in [Q(3,5),Q(1,2),Q(1,3)]:
    V=hinge(c)
    center,u=ball(V)
    assert u==Q(16,25)+Q(32,75)/(1+c)<1
    for i,j in edges:
        d=sq(V[i]-V[j])
        assert d==(Q(96,25)*(1-c) if (i,j)==(2,3) else Q(64,25))
        assert d<sq(X[i]-X[j])
    for face in combinations(range(4),3):
        for A in [X,V]:
            m=sum((A[i] for i in face),Matrix.zeros(3,1))/3
            assert all(sq(A[i]-m)<1 for i in face)
    assert (sqrt(r)+sqrt(u)<2)==(c>cut)
    if c>cut:
        t=Q(11,250)
        for x,y in zip(X,V):
            R=diag((1+t)*E+sig(x-a),(1-t)*E+sig(y-center))/4
            assert trace(R)==1 and R.is_positive_definite
    print('cos',c,'second radius squared',u,'all triples balanced, full feasible',bool(c>cut))
print('PASS')
