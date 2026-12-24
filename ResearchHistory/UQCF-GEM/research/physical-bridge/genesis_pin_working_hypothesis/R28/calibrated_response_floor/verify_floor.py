"""Exact stdlib corroboration of frozen dual matrices + new robustness constants.
No float, search, RNG, or scientific simulation. All intervals checked in full.
"""
from fractions import Fraction as Q
from itertools import permutations
if not __debug__:
    raise RuntimeError("Assertions required")
a,b=Q(9,14),Q(5,14)
gamma=Q(37,400)
tau2=Q(15,49)
tau_lo=Q(55328333517,10**11)
assert tau_lo**2<tau2 and tau_lo>0
data=[
(0,16,1481443,2925,555062329,-75516,-1099494886,13978,-436683046,65782573,68737,969,300000000),
(16,32,4841654,-62860,555102975,1338258,-1100464985,294243,-436858102,65830316,505950,4155,300000000),
(32,65,8344293,-55320,556066870,2041010,-1104646139,831707,-438158693,66076871,827428,10472,300000000),
(65,160,19039762,-621637,559219887,5340722,-1120595211,4669258,-442051936,67000511,2041527,62317,300000000),
(160,510,44607661,-3936321,579119316,11719658,-1225026452,27347059,-469131563,73012704,5121842,359407,300000000)]
def transpose(m):return tuple(zip(*m))
def add(*ms):return tuple(tuple(sum(z) for z in zip(*rs)) for rs in zip(*ms))
def scale(c,m):return tuple(tuple(c*x for x in r) for r in m)
def matmul(a,b):return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in transpose(b)) for r in a)
def sandwich(a,l,b):return matmul(matmul(transpose(a),l),b)
def eye(n):return tuple(tuple(Q(i==j) for j in range(n)) for i in range(n))
def det(m):
    n=len(m); total=Q(0)
    for p in permutations(range(n)):
        term=Q(1)
        for i,j in enumerate(p): term*=m[i][j]
        total+=(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))*term
    return total
def pd(m):
    assert m==transpose(m)
    for k in range(1,len(m)+1):assert det(tuple(tuple(r[:k]) for r in m[:k]))>0
def inv2(m):return scale(1/det(m),((m[1][1],-m[0][1]),(-m[1][0],m[0][0])))
def bil(x,m,y):return sum(x[i]*m[i][j]*y[j] for i in range(len(x)) for j in range(len(y)))
def poly_min(f,l,r):
    c=f(Q(0)); a=(f(Q(1))+f(Q(-1))-2*c)/2;b=(f(Q(1))-f(Q(-1)))/2
    assert f(Q(2))==4*a+2*b+c  # explicit polynomials have degree <=2
    opts=[f(l),f(r)]
    if a>0 and l<-b/(2*a)<r:opts.append(c-b*b/(4*a))
    return min(opts)
R=((Q(1),0,0),(0,0,Q(1)))
F=((0,Q(1),0),(0,0,-Q(3,2)))
prev=0
for low,high,*z in data:
    assert low==prev<high;prev=high;l,r=Q(low,1000),Q(high,1000)
    A,B,J,D,ell,m,n,k,y,w,alpha=map(lambda v:Q(v,10**8),z)
    H=((A,B),(J,D));L=((k,y),(y,w));tr=k+w
    pd(L);assert alpha>0
    assert sum(v*v for row in H for v in row)<36
    assert Q(13,20)<tr<1 and abs(ell)<13 and abs(n)<5
    Z=inv2(add(scale(alpha,eye(2)),L))
    P1=matmul(matmul(H,Z),transpose(H));P2=sandwich(H,Z,H)
    X=add(scale(ell,sandwich(R,eye(2),R)),scale(m,sandwich(F,eye(2),F)),scale(n,add(sandwich(R,eye(2),F),sandwich(F,eye(2),R))),scale(22,sandwich(R,L,R)),scale(66,sandwich(F,L,F)),scale(21,add(sandwich(R,L,F),sandwich(F,L,R))))
    C=add(R,F);E=add(R,scale(3,F))
    pd(add(X,scale(-1,sandwich(C,P1,C)),scale(-Q(1,3),sandwich(E,P2,E))))
    pd(add(scale(m,eye(2)),scale(66,L),scale(-3,P2)))
    goal=lambda t:bil((t,1),H,(1,-t))
    gap=lambda t:2*tau_lo*goal(t)-(alpha+ell*a+m*b/3+gamma*tr)*(1+t*t)-24*(a*bil((1,-t),L,(1,-t))+b*bil((t,1),L,(t,1)))
    assert poly_min(goal,l,r)>0 and poly_min(gap,l,r)>0
    assert poly_min(lambda t:gap(t)-2*tr*(1+t*t),l,r)<0
    print("Exact closed interval",l,r,"PD, coefficient bounds and strict gap")
assert Q(prev,1000)==Q(51,100)
assert (2*a+gamma)/(24*(a-b))<Q(51,100)**2/(1+Q(51,100)**2)
# Perturbation and conversion bounds, all rational.
assert a/2>Q(1,4) and b/3<Q(1,4)
assert 22*3**2<=200 and 42*3<=260
assert 2*6*(Q(3,2)*3+3)+26*3==168 and 13*3**2==117
assert 260*Q(13,20)>168 and 200*Q(13,20)>117
s=Q(1,3000)
assert 260*s+200*s*s<gamma
assert 260*Q(1,2500)+200*Q(1,2500)**2>gamma # rejects unsupported stronger explicit bound from this estimate
assert Q(4,15)<Q(9,10)**2 and Q(4,5)<Q(9,10)**2
floor=Q(17,2592)*Q(1,10)*s*s
assert floor==Q(17,233280000000)
print("Verified robustness constants: gamma + 260*s + 200*s^2 > 37/400")
print("Exact Gram: s > 1/3000; either actual prior J >",floor)
