"""Coefficient-selection and endpoint audits. Python + SymPy, assertions on."""
from local import (x,y,G,p,a0,u,v,w,a,b,I,eye,check,sqrt,diag,R,Matrix,
                   symbols,derivs,gap,d)
from sympy import factor, simplify, expand, Rational
K=a*p-b*a0
O2=(a-b)**2+4*a*b*(1-v)
check('spectrum',K**3-(a-b)*K**2-a*b*(1-v)*K,0*K)
check('common angle',p*a0*p,p/24)
check('initial conserved contrast',gap(K),0)
check('P slope',derivs(K,p,1)[1],5*b/432)
check('A slope',derivs(K,a0,1)[1],5*a/432)
check('D slope',derivs(K,d,1)[1],-85*b/3888)
# Compare the unordered sets of the +/- states at the two supplied phases.
def value(z,m):
    return expand((z.H*G*m*z)[0])
end=diag(1,I,1)
for sign,z in [(1,x),(-1,y)]:
    check('norm',value(end*z,eye(3)),1)
    check('endpoint A',value(end*z,a0),v)
    check('endpoint P shift',value(end*z,p)-value(z,p),-2*u*v+2*sign*v*w)
check('endpoint overlap',(x.H*end.H*G*end*y)[0],R(31,36))
check('endpoint P contrast',value(end*x,p)-value(end*y,p),R(5,432))
# The full signed A gap only depends on a and Omega^2.
twin=-b-R(11,6)*a
check('same splitting',O2.subs(b,twin),O2)
check('twin ratio',twin.subs({a:1,b:1}),-R(17,6))
def eta(aa,bb):
    return simplify((aa-bb)/sqrt(O2.subs({a:aa,b:bb})))
for aa,bb,expected in [(1,1,True),(1,-1,False),(1,-R(17,6),False),
                       (6,-11,True),(1,2,False),(18,35,True)]:
    q=eta(aa,bb)
    assert q.is_rational is expected
    print('a,b,eta,exact',aa,bb,q,expected)
# Nonconstant analytic function on the real line.
k=symbols('k',real=True)
o=O2.subs({a:1,b:k})
check('slope of eta',((1-k)/sqrt(o)).diff(k),-R(23,12)*(1+k)/o**R(3,2))
print('PASS: static data, signed gaps, endpoint obstruction, recurrence classification')
