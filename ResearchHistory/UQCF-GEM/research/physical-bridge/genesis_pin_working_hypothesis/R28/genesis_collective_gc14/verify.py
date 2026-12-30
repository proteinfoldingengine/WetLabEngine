"""GC14. Run with assertions on, standard library only."""
from fractions import Fraction as Q
from itertools import product, accumulate
from math import pi, sin, cos, sqrt, acos
assert __debug__
def rank(a,b,c):
    d=1-a*a-b*b-c*c
    e=2*a*b*c
    return None if d+e<0 else 3 if d-e>0 else 2
assert [rank(*t) for t in [(Q(1,3),)*3,(Q(1,2),)*3,
    (Q(1,4),Q(1,3),Q(1,2)),(Q(3,5),Q(2,3),Q(1,2)),
    (Q(9,10),Q(9,10),Q(1,10))]]==[3,2,3,2,None]
for r in range(1,9):
    m=2**r
    w=[2**i for i in range(r)]+[m+1]
    paths={}
    for signs in product((-1,1),repeat=r+1):
        walk=list(accumulate((x*y for x,y in zip(signs,w)),initial=0))
        assert len(set(walk))==len(walk) and walk[-1]%2==0
        paths[walk[-1]//2]=walk
    assert set(paths)==set(range(-m,m+1))-{0}
    windows=[{j+k for k in paths} for j in range(m+1)]
    assert not set.intersection(*windows)
    assert set.intersection(*windows[1:])=={0,m+1}
    # Units h/2. Every off-zero internal label has its own latitude.
    for j in range(m+1):
        R=20*m+2*j
        for i in range(m+1):
            if i==j: continue
            p=paths[j-i]
            assert p[-1]+20*m+2*i==R
            if i==0: assert R not in p
        for cut in range(len(w)+1):
            steps=w+[20*m+2*j]
            left=list(accumulate(steps[:cut],initial=0))
            right=list(accumulate(reversed(steps[cut+1:]),lambda u,v:u-v,initial=R))[::-1]
            full=left+right
            assert len(full)==len(steps)+1
            assert all(full[k+1]-full[k]==x for k,x in enumerate(steps) if k!=cut)
            if j==0:
                eq=full[:-2]+[R]
                assert len(set(eq))==len(eq)
                if cut<len(w): assert full[-2]==full[0] # old equatorial failure
    h=Q(1,10*m)
    a,b=(m-1)*h/2,(m+1)*h/2
    assert b-a==h and b+a==m*h and 0<1+a-b<1<1+a+b<3
    # Deleted V spoke and full qutrit, check actual complex fidelities.
    g=float(1+a)
    b=float(b)
    s,c=0.5,sqrt(3)/2
    x=sin(pi/3)*cos(b)
    y=(sin(pi/3)*cos(1)-x*cos(g))/sin(g)
    assert x*x+y*y<0.75
    assert abs(x*cos(g)+y*sin(g)-sin(pi/3)*cos(1))<1e-12
    radius=abs(c+s*complex(cos(b),sin(b)))
    lo,hi=-acos((c+s*cos(b))/radius),acos((c+s*cos(b))/radius)
    def z(t): return (radius*complex(cos(t),sin(t))-c)/s
    def fid(t,u): return abs(c+s*z(t)*complex(cos(u),-sin(u)))**2/2
    target=(1+sin(pi/3)*cos(1))/2
    assert fid(lo,g)<target<fid(hi,g)
    for _ in range(60):
        t=(lo+hi)/2
        if fid(t,g)<target: lo=t
        else: hi=t
    assert abs(z(t))<1 and abs(fid(t,g)-target)<1e-12
    assert abs(fid(t,0)-(1+sin(pi/3)*cos(b))/2)<1e-12
    print(m+1,'branches', (m+1)*(r+2),'cuts passed')
