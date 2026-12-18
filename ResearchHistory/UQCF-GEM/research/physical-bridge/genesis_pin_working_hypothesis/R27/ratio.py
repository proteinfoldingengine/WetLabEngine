"""Exact checks for RATIO.md. No generator or evolution parameter."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'R25'))
from four_arm import make_writer,check
from sympy import (Matrix,eye,zeros,sqrt,Rational as R,I,diag,trace,symbols,
                   simplify,factor,expand)
V,S,A,B=make_writer()
u,v,w=R(8,9),R(1,24),R(5,72)
P=V*V.H
check('PAP',P*A*P,v*P)
r=sqrt(1-v)
# Orthogonal isometries for three sector directions: A, complementary, dark
L=A*V/sqrt(v)
F=(S+B)*V/r
N=(sqrt(w/u)*S-sqrt(u/w)*B)*V/r
J=Matrix.hstack(L,F,N)
check('frame',J.H*J,eye(9))
p=Matrix([sqrt(v),r,0])
a=diag(1,0,0)
from sympy import kronecker_product as kron
check('P block',J.H*P*J,kron(p*p.T,eye(3)))
check('A block',J.H*A*J,kron(a,eye(3)))
def state(sign):
    z=Matrix([sqrt(v),(u+sign*I*w)/r,sqrt(u*w)*(1-sign*I)/r])
    check('encoding',J*kron(z,eye(3)),(S+A+sign*I*B)*V)
    return z
plus,minus=state(1),state(-1)
check('overlap',(plus.H*minus)[0],R(31,36))
D=sqrt(1-R(31,36)**2)
d=2*w*sqrt(v)/r
Y=Matrix([[0,-I],[I,0]])
Z=plus*plus.H-minus*minus.H
check('active difference',Z[:2,:2],d*Y)
check('full determinant',Z.det(),0)
check('full norm',trace(Z**2),2*D**2)
c=2*v-1
h=2*sqrt(v)*r
k=symbols('k',real=True)
# Maximum possible magnitude y for any finite signed ratio k
limit=d*h/sqrt((k-c)**2+h**2)
check('ellipse',factor((k*limit-c*limit)**2+h**2*limit**2),d**2*h**2)
for target in [-1,0,1]:
    y=R(1,200)
    nx=(target-c)*y/(h*d)
    nz=y/d
    ny=sqrt(1-nx**2-nz**2)
    assert ny.is_positive
    H=Matrix([[nz,nx-I*ny],[nx+I*ny,-nz]])
    # Unitary intertwiner taking the Pauli Y to H, identity on the dark mode.
    U=diag((eye(2)+H*Y)/sqrt(2+2*ny),1)
    check('unitary',U.H*U,eye(3))
    out=U*Z*U.H
    check('A gap',out[0,0],y)
    check('P gap',(p.T*out*p)[0],target*y)
    print('ratio',target,'Delta A',y,'Delta P',target*y)
print('D, d, c, h',D,d,c,h)
# Completion for an arbitrary admissible 2x2 compression with eigenvalues m,-n
m,n,l=symbols('m n l',real=True)
f=m*(D**2-m**2)/(m+n)
g=n*(D**2-n**2)/(m+n)
pol=(l-m)*(l+n)*(l+m-n)-f*(l+n)-g*(l-m)
check('completion',factor(pol),l*(l**2-D**2))
print('PASS: angular constraint, same-denominator witnesses and completion')
