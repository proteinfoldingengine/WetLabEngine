from fractions import Fraction as F
from sympy import Matrix, eye, sqrt

X=Matrix([[0,1],[1,0]])
Z=Matrix([[1,0],[0,-1]])
P=[(eye(2)+sg*A)/2 for A in (Z,X) for sg in (1,-1)]
T=lambda p: F(4,5)*p[0,0]*P[0]+F(1,5)*p[1,1]*P[1]
yieldlist=[T(p).trace() for p in P]
f=[(p*T(p)).trace()/y for p,y in zip(P,yieldlist,strict=True)]
assert yieldlist==[F(4,5),F(1,5),F(1,2),F(1,2)] and sum(f)/4==F(3,4)
ratio=sum((p*T(p)).trace() for p in P)/sum(yieldlist)
print("unequal herald rates", *yieldlist, "balanced score",sum(f)/4,"pooled score",ratio)

# Exact biased input marginal with both selected coordinates nonzero.
s=Matrix([F(9,25),0,F(12,25)])
axes=[Matrix([1,0,0]),Matrix([0,0,1])]
norm=(s.T*s)[0]
delta=sqrt(1-norm)
B=delta*eye(3)+(1-delta)*(s*s.T)/norm
V=Matrix.hstack(*[(B-s*s.T)*u/(1-(u.T*s)[0]**2) for u in axes])
G=V.T*V
D=eye(2)-G
assert D[0,0]>=0 and D[1,1]>=0 and D.det()>=0
for idx,v in enumerate(axes):
    p=(s+B*v)/(1+(v.T*s)[0]); m=(s-B*v)/(1-(v.T*s)[0])
    assert p.dot(p)==m.dot(m)==1 and (p-m)/2==V[:,idx]
print("biased filtered input: Gram determinant margin",D.det())

# Rank-one branch: prepare H after projection on an input not orthogonal to any probe.
K=(eye(2)+(Z+X)/sqrt(2))/2
branch=[(K*p).trace().simplify() for p in P]
assert min(branch)>0
assert sum((p*P[0]).trace() for p in P)/4==F(1,2)
assert (1+1/sqrt(2))/2>F(3,4)
print("rank-one branch 1/2; parallel output axes exceed 3/4; identity and label-given controls attain 1")
errors=sum(1-F(x) for x in (".940",".969",".985",".986"))
assert errors==F(3,25)
print("illustrative equal accepted one-photon fraction threshold >",errors)
