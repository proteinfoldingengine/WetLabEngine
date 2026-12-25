import sympy as s
from itertools import product
I=s.eye(8)
F=I[:,[0,2,1,3,4,6,5,7]]
Q=sum(((I[:,2+i]+I[:,4+i])*(I[:,2+i]+I[:,4+i]).T/2 for i in range(2)),s.zeros(8))
R=F*Q*F
P=(I-F)/2
W=(I[:,1]+I[:,2]+I[:,4])/s.sqrt(3)
rho=W*W.T
def ex(x,M): return s.trace(x*M)
assert F*F==I and P*P==P and Q*Q==Q
assert ex(rho,P)==0 and ex(rho,Q)==ex(rho,R)==s.Rational(2,3)
ab=s.Matrix(4,4,lambda i,j:sum(rho[2*i+k,2*j+k] for k in range(2)))
ctrl=s.kronecker_product(ab,s.diag(2,1)/3)
assert ex(ctrl,Q)==s.Rational(2,3) and ex(ctrl,R)==s.Rational(2,9)
assert P[3,3]==P[0,0]==0 and Q[3,3]==s.Rational(1,2) and Q[0,0]==0
assert 4*143*36<144**2
for v in product((0,1,-1),repeat=8):
    if not any(v): continue
    x=s.Matrix(v)
    n=x.dot(x)
    a=x.dot(P*x)
    assert x.dot((Q-R)*x)**2<=4*a*(n-a)
print("PASS W, controls, noise margin and 6560 unnormalized real vectors")