"""Independent symbolic trace and elimination control."""
from sympy import I, Matrix, Rational as F, expand, re, symbols, trace

p,q,z,x,y,r,e = symbols("p q z x y r e", real=True)
ha,hb=F(1,3),F(2,7)
ya,yb=F(4,11)-I/9,F(3,7)+I/5
za,zb=F(2,5)+I/10,F(1,4)-I/8
ab=F(2,9)+I/6

def gram(a,b):
    return Matrix([[1,a,q,ha,hb],[a.conjugate(),1,b,ya,yb],
                   [q,b,1,za,zb],[ha,ya.conjugate(),za.conjugate(),1,ab],
                   [hb,yb.conjugate(),zb.conjugate(),ab.conjugate(),1]])

original=gram(p,z)
modified=gram(p-x-I*y,z-r)
loss2=expand(trace(original**2-modified**2)/2)
loss3=expand(trace(original**3-modified**3)/6)
Q=q*z+ha*ya+hb*yb
K=re(q*p+za*ya.conjugate()+zb*yb.conjugate())
assert loss2==expand(2*p*x+2*z*r-r*r-x*x-y*y)
assert expand(loss3-loss2-((re(Q)-q*r)*x-Q.as_real_imag()[1]*y+K*r))==0
assert loss3.coeff(x,1).coeff(r,1)==-q
print("PASS independent symbolic full-matrix trace subtraction and mixed term")
