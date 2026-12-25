"""Python 3, exact arithmetic on diagonal states, no dependencies."""
from fractions import Fraction as F
from itertools import combinations,product
def tv(a,b):
    return sum(abs(x-y) for x,y in zip(a,b))/2
def alt(a,b,c):
    # Convex piecewise linear function, evaluate endpoints and all kinks.
    ts={F(0),F(1)}|{(x-y)/(z-y) for x,y,z in zip(a,b,c) if z!=y}
    return min(tv(a,[(1-t)*y+t*z for y,z in zip(b,c)]) for t in ts if 0<=t<=1)
def check(states):
    d=sorted(tv(x,y) for x,y in combinations(states,2))
    h=min(alt(states[i],states[i-1],states[i-2]) for i in range(3))
    lower=(d[0]+d[1]-d[2])/2
    assert 0<=lower<=h<=d[0]
    return d,h,lower
def prob(*q):
    return tuple(F(x,sum(q)) for x in q)
a,b,c=prob(0,2,1,1),prob(1,1,2,0),prob(2,0,1,1)
d,h,l=check([a,b,c])
assert d==[F(1,2)]*3 and h==l==F(1,4)
D,H,L=check([prob(2,0,0,2),prob(0,2,0,2),prob(0,0,2,2)])
assert d==D and H==F(1,2)
print("equilateral distances 1/2, widths",h,H)
p,q,r=prob(2,0,2,0),prob(1,1,2,0),prob(1,1,1,1)
mid=tuple((x+y)/2 for x,y in zip(p,r))
d,h,l=check([p,q,r])
D,H,L=check([p,mid,r])
assert d==D==[F(1,4),F(1,4),F(1,2)] and h>0 and H==l==0
print("saturated distances 1/4,1/4,1/2, widths",h,H)
grid=[prob(*x) for x in product(range(5),repeat=4) if sum(x)==4]
cnt=sharp=hidden=0
for triple in combinations(grid,3):
    d,h,l=check(triple)
    cnt+=1
    sharp+=int(l==h and h>0)
    hidden+=int(l==0 and h>0)
print("triples, positive sharp, zero bound with positive width",cnt,sharp,hidden)
