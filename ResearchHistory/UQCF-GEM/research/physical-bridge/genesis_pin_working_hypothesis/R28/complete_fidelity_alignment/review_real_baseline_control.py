from itertools import combinations
from sympy import I, Matrix, Rational as R, re, simplify, sqrt

k = 2*sqrt(2)/3
p = R(1,12)+2*sqrt(2)/9
q = R(1,4)
Y,Z=(q-p/3)/k,(p-q/3)/k
A,B=sqrt(1-p*p-Y*Y),sqrt(1-q*q-Z*Z)
h=Matrix([1,0,0])
a,b=Matrix([R(1,3),k,0]),Matrix([R(1,3),-k,0])
y,z=Matrix([p,Y,A]),Matrix([q,-Z,B])
V=[a,h,b,y,z]
assert all(simplify(v.dot(v))==1 for v in V)
assert all(simplify(u.dot(v)**2)<1 for u,v in combinations(V,2))
for x0,x1,x2 in [(a,h,y),(h,b,z)]:
    assert simplify(Matrix.hstack(x0,x1,x2).det()**2)==R(119,162)
assert simplify(a.dot(b)**2)==R(49,81)
assert simplify(a.dot(y)**2)==q*q
assert simplify(h.dot(z)**2)==q*q
assert simplify(h.dot(y)**2-p*p)==0
assert simplify(b.dot(z)**2-p*p)==0

# At beta=pi all vectors are real, phase tangents are purely imaginary.
# Thus every first derivative of squared inner-product modulus is zero.
beta=[Matrix([0,0,0]),Matrix([0,0,0]),Matrix([0,-I*k,0]),Matrix([0,0,0]),Matrix([0,-I*Z,0])]
psi=[Matrix([0,0,0]) for _ in V]
phi=psi.copy()
gamma=psi.copy()
psi[4]=Matrix([0,-I*p/k,0])
phi[3]=Matrix([0,I*q/k,0])
gamma[4]=Matrix([0,0,I*B])
for s in (beta,psi,phi,gamma):
    for i,j in [(0,2),(0,4),(3,2),(3,4)]:
        g=V[i].dot(V[j])
        dg=s[i].conjugate().dot(V[j])+V[i].dot(s[j])
        assert simplify(2*re(g*dg))==0
print("Exact rank-three real aligned control: all sixteen phase derivatives vanish.")
