"""Exact elimination over Q. Run python triangle_restore.py with assertions enabled."""
from sympy import (symbols,expand,discriminant,Poly,resultant,cancel,fraction,
                   prem,gcd_list,Rational,factor,Matrix,I,conjugate,simplify)
x,y,u,v,k=symbols('x y u v k')
def F(x,y,l):
    return expand((64+3*x+5*y)*(64*x*y+3*y+5*x)-l*x*y)
for l in [3844,3490,4770]:
    p=Poly(F(x,y,l),y)
    assert gcd_list(p.all_coeffs())==1
    disc=Poly(discriminant(p.as_expr(),y),x)
    assert any(e%2 for _,e in disc.sqf_list()[1])
    print(l,factor(disc.as_expr()))
# A line with all three nonzero coefficients meets the phase torus in at most
# two points. A two-term plane forces a circle with one moving weight.
abc=[1-Rational(5184-j,1024) for j in (3844,4770,3490)]
a,b,c=abc
assert 1-a*a-b*b-c*c+2*a*b*c==Rational(12158865,33554432)
# Orient retained triangle so L01=3844,L02=4770,L12=3490.
g=64+3*x+5*y
A=expand(g*(64+3*u/x+5*v/y)-k*(64+3*u+5*v))
B=expand((64+3/x+5/y)*(64*u*v+3*x*v+5*y*u)*k*4770-3844*3490*(64*u*v+3*v+5*u))
r=resultant(A,B,v)
t=resultant(A,F(u,v,4770),v)
assert [Poly(f,u).degree() for f in (r,t)]==[2,3]
N,D=fraction(cancel(resultant(r,t,u)))
assert D==x**6*y**7
cs=Poly(prem(N,F(x,y,3844),y),x,y).coeffs()
d=gcd_list(cs)
assert len(cs)==47 and d==251628871680000000000000
print('coefficient count and gcd',len(cs),d)
# Same signed 012 phase and retained data, two strengths of 23.
for z,L in [(I,3844),(-I,3136)]:
    Q=Matrix([[1]*4,[1,1,I,z],[1,-1,1,-1]])
    G=Q.H*Matrix.diag(64,3,5)*Q
    assert [expand(G[i,j]*G[j,i]) for i in range(4) for j in range(i+1,4)]==[3844,4770,3490,3490,4770,L]
    print('L23,cycle',L,expand(G[0,1]*G[1,2]*G[2,0]))
    c=Q.nullspace()[0]
    assert all(simplify(w*conjugate(w))==1 for w in c)
