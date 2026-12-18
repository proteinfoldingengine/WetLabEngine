"""Static Gram and cycle checks, in the existing S,A,B order."""
from sympy import Matrix,eye,diag,sqrt,I,Rational as R,simplify,trace,expand,kronecker_product
from itertools import combinations
u,v,w=R(8,9),R(1,24),R(5,72)
s,a,b=[eye(3)[:,j] for j in range(3)]
p=Matrix([sqrt(u),sqrt(v),sqrt(w)])
def ray(z):return z*z.H
def prob(x,y):return simplify(trace(ray(x)*ray(y)))
def cycle(x,y,z):return expand(trace(ray(x)*ray(y)*ray(z)))
def zero(X):assert X.applyfunc(simplify)==0*X
roles=[s,a,b,p]
edges=[(i,j) for i,j in combinations(range(4),2) if prob(roles[i],roles[j])!=0]
assert edges==[(0,3),(1,3),(2,3)]
assert len({frozenset(prob(x,y) for x in roles) for y in roles})==4
J=eye(3)-2*ray(a)
# Both tests can be made projectively, avoiding a mere change of phase on a.
U=eye(3)+(I-1)*ray(p)
zero(U.H*U-eye(3))
frame=Matrix.hstack(*roles)
zero((U*frame).H*(U*frame)-frame.H*frame)
def score(z):return expand(abs((z.T*J*z)[0])**2)
print('squared bilinear score of a',score(a),score(U*a))
assert score(a)!=score(U*a)
q0=diag(1,1,I)*p
q1=diag(1,1,-I)*p
q2=diag(1,I,I)*p
P,A=ray(p),ray(a)
h=2*sqrt(v*(1-v))
C=I*(P*A-A*P)/h
for z in (q0,q1):
    loop=cycle(p,a,z)
    assert simplify(trace(C*ray(z))+2*loop.as_real_imag()[1]/h)==0
    print('P,A,state cycle',loop)
assert simplify(cycle(p,a,q0).as_real_imag()[1]+v*w)==0
tri=[q0,q1,q2]
ps=[prob(x,y) for x,y in combinations(tri,2)]
assert len(set(ps))==3
z=cycle(*tri)
assert z.as_real_imag()[1]==(1-2*w)*2*w*v
assert cycle(*[x.conjugate() for x in tri])==z.conjugate()
assert all(prob(x,y)==prob(x.conjugate(),y.conjugate()) for x,y in combinations(tri,2))
print('triangle probabilities',ps,'cycle',z)
# Full token-pointer states in the occupied 9D span.
rho=[kronecker_product(ray(x),eye(3)/3) for x in tri]
assert simplify(trace(rho[0]*rho[1]*rho[2])-z/9)==0
print('PASS')
