"""Separate exact symbolic check of the two-edge moment identities."""
from sympy import I, Matrix, Rational as F, expand, re, symbols, trace

# Generic h-y, y-z and h-z baseline overlaps and arbitrary fixed rational
# complex anchor entries. This tests the mixed term with the full matrix
# trace, independent of the Schur/interval implementation.
p,q,z,x,y,delta = symbols("p q z x y delta", real=True)
ya = F(2,7)+I/3
yb = F(1,5)-I/6
za = F(3,8)-I/9
zb = F(1,4)+I/7
ha,hb = F(1,3),F(1,4)
ab = F(2,9)+I/5

def gram(hy,yz):
    return Matrix([[1,hy,q,ha,hb],
                   [hy.conjugate(),1,yz,ya,yb],
                   [q,yz,1,za,zb],
                   [ha,ya.conjugate(),za.conjugate(),1,ab],
                   [hb,yb.conjugate(),zb.conjugate(),ab.conjugate(),1]])

initial = gram(p,z)
modified = gram(p-x-I*y,z-delta)
l_yz = 2*z+q*p+re(za*ya.conjugate()+zb*yb.conjugate())
Q = q*z+ha*ya+hb*yb
cubic_reduction = 6*(delta*(l_yz-delta)+(2*p+re(Q)-q*delta)*x
                     -Q.as_real_imag()[1]*y-x*x-y*y)
quadratic_reduction = 2*(2*p*x-x*x-y*y+delta*(2*z-delta))
assert expand(trace(initial**3-modified**3)-cubic_reduction) == 0
assert expand(trace(initial**2-modified**2)-quadratic_reduction) == 0
assert expand(cubic_reduction).coeff(delta*x) == -6*q
print("PASS separate full 5×5 symbolic trace expansions, including mixed correction")
