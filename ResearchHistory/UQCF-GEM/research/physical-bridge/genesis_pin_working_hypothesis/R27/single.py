"""One-configuration tests. Python with SymPy. No four-input comparison required."""
from ratio import (plus,minus,p,a,Y,c,h,d,Z,u,v,w,r,check,sqrt,I,Matrix,
                   diag,eye,R,simplify,trace,expand,J,kron)
from sympy import symbols, factor
P=p*p.T
Svec=Matrix([0,sqrt(u)/r,sqrt(w)/r])
S=Svec*Svec.T
C=diag(Y,0)/2
E=4*C*C
N=eye(3)-E
check('plane',I*(P*a-a*P),h*C)
# Original alpha=0, beta=+pi/2, considered as a single preparation.
q=plus
check('C expectation',(q.H*C*q)[0],d/2)
z=E*q
K=E-z*z.H/((z.H*z)[0])
K=K.applyfunc(simplify)
check('rank-one',trace(K),1)
check('projection',K*K,K)
check('fixed encoding',K*q,0*q)
assert (K*a-a*K).applyfunc(simplify)!=0*K
assert (K*P-P*K).applyfunc(simplify)!=0*K
# Off-diagonal token block of the physical operator, between slots 0 and 4.
block=J[0:3,:]*kron(K,eye(3))*J[12:15,:].H
assert (block-eye(3)*trace(block)/3).applyfunc(simplify)!=0*eye(3)
# Single-state family. t is an encoding parameter, never an evolution time.
t=symbols('t',real=True)
sigma=(eye(3)+P+S+t*C)/5
B=sigma[:2,:2]
b=sigma[:2,2]
det=factor(Matrix.hstack(b,B*b).det())
check('cyclic',det,-u*w*(h-I*t)/(250*r**4))
check('normalization',trace(sigma),1)
check('C expectation',trace(C*sigma),t/10)
# A direct symbolic check of the quadratic response identity for one action.
F=eye(3)-2*a
check("matched C",trace(C*sigma.subs(t,5*d)),(q.H*C*q)[0])
for val in (0,5*d):
    M=sigma.subs(t,val)
    assert M.is_positive_definite
    delta=M-F*M*F
    check('loss',trace((P+S+val*C)*delta),5*trace(delta**2)/2)
    print('t',val,'C',simplify(trace(C*M)),'det',det.subs(t,val),'loss',simplify(5*trace(delta**2)/2))
print('PASS: nonlocal fixed-state symmetry and two cyclic configurations')
# Sharp minimum sector rank. This mixed marginal is not a preparation ensemble.
low=(P+S)/2
assert low.rank()==2
B=low[:2,:2]
b=low[:2,2]
check('rank two',Matrix.hstack(b,B*b).det(),-u*w*h/(16*r**4))
print('PASS: sector rank two suffices')
