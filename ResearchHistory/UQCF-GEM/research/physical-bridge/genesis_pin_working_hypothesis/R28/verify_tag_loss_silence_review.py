from sympy.matrices import MatrixBase
"""Coordinator corroboration of exact-version Grok review 7936677416.
New controls reconstructed independently from the posted formulas, not the reviewer's unposted script.
"""
from sympy import Matrix, eye, sqrt, Rational as R, kronecker_product as k, simplify, trace
z,x,u=eye(3).columnspace()
n=(z+x+u)/sqrt(3); a,b=R(9,14),R(5,14); c0,c1=-sqrt(12)/14,-R(6,14)
B0=Matrix([[a,c0],[c0,b]]); B1=Matrix([[a,c1],[c1,b]])
p=lambda v:v*v.H
O=Matrix([[0,0,0],[0,R(1,4),-R(1,6)],[0,-R(1,6),R(5,9)]])
P=k(p(z),eye(3)); J=k(p(z),O); T=k(eye(3),p(n))
def eq(x,y):
    d=x-y
    assert all(simplify(z)==0 for z in d) if isinstance(d,MatrixBase) else simplify(d)==0,(x,y)
def w(V,B,E):return simplify(trace(V.H*E*V*B))
def eps(V):return simplify(1-(V[:,0].H*T*V[:,0])[0])
def iso(V):eq(V.H*V,eye(2))
A=Matrix.hstack(k(x,n),k(u,z)); V=Matrix.hstack(k(x,n),k(z,z))
for U,B in [(A,B0),(V,B1)]:
    iso(U);eq(eps(U),0);eq(w(U,B,J),0)
delta=w(V,B1,P)-w(A,B0,P)
eq(delta,R(5,14)); r=simplify(delta/(2*abs(c1-c0)))
eq(r,5*sqrt(3)/24+R(5,8));assert r>R(1,2)
print('A: noncommon maps, delta=',delta,', r=',r)
B2=Matrix([[R(8,14),c1],[c1,R(6,14)]])
eq(B2.det(),R(12,196));eq(w(V,B0,J),0);eq(w(V,B2,J),0)
eq(w(V,B2,P)-w(V,B0,P),R(1,14));eq(eps(V),0)
print('B: unequal diagonals, delta=1/14 at zero tag loss and J')
W=Matrix.hstack(k(x,n),k(z,x));iso(W);eq(eps(W),0)
eq(w(W,Matrix([[1,0],[0,0]]),J),0);eq(w(W,B1,J),R(5,56))
print('C: rank-one silent; full-rank J=5/56')
r=R(4,17);alpha=(1-sqrt(1-4*r*r))/2
eq(alpha,R(1,17))
for sigma in (-1,1):
    S=Matrix.hstack(sqrt(alpha)*k(z,z)+sqrt(1-alpha)*k(x,n),sigma*(sqrt(1-alpha)*k(z,z)-sqrt(alpha)*k(x,n)))
    iso(S);eq(eps(S),R(2,51))
    for B in (B0,B1):eq(w(S,B,J),0)
    eq(w(S,B1,P)-w(S,B0,P),2*(c1-c0)*sigma*r)
print('D: new rational r=4/17 both signs saturate epsilon=2/51')
print('PASS: four exact control groups')
