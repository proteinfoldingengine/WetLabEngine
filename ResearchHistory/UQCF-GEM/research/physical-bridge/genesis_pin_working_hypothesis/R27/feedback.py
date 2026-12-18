"""Exact contribution check. Run python -B R27/feedback.py. Imports local.py checks."""
from local import (U,x,y,p,a0,t,u,v,w,I,Matrix,diag,eye,V,S,A,B,P,check,zeros)
from sympy import sqrt, Rational as R, symbols, factor, oo
def clean(m):
    return m.applyfunc(lambda f:f.together().expand().cancel())
def comm(m,n):
    return m*n-n*m
# First check the full-space local-only identity, including the null direction.
ds,da,db = symbols('ds da db',real=True)
X = (ds*S+da*A+db*B)/3
K = comm(A,comm(P,X))
check('local direct',comm(A,X),zeros(27))
for sector,dj in [(S,ds),(B,db)]:
    check('mixed block',A*K*sector,(dj-da)*A*P*sector/3)
    assert A*P*sector != zeros(27)
# Token spectrum for an arbitrary encoding coefficient triple.
for C,weight,n in [(S,u,1),(A,v,3),(B,w,5)]:
    f = (C*V).reshape(9,9)
    check('sector uniform',f*f.H/3,weight*C[::3,::3]/n)
# Density operator convention: Delta = sum Z_ij V_i V_j^dagger / 3.
Z = clean(U*(x*x.H-y*y.H)*U.H)
J = clean(-I*(p*Z-Z*p.H))
F = clean(J+I*(a0*Z-Z*a0))
delta = factor((Z[1,1]-Z[2,2])/72)
h = 2*sqrt(138)*t/(207*(1+t*t)**2)
check('local difference',delta,h*(59*t*t+69)/69)
check('P-only rate quadrature',J[1,2].as_real_imag()[1],h*(27*t*t+37))
check('full rate quadrature',F[1,2].as_real_imag()[1],h*(22*t*t+42))
# At the missing half-angle point sin=0, cos=-1.
check('missing point',diag(*[Z[i,i].limit(t,oo) for i in range(3)
    ]),zeros(3))
print('PASS: local, mixed and total coefficients')
