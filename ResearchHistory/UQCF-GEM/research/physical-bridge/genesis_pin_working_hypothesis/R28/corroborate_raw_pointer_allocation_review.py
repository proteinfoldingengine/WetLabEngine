"""Coordinator corroboration of review 7940041264, not a second independent review."""
from fractions import Fraction as F
import sympy as s
a,b,p,q,h=map(F,("9/14","5/14","1/8","1/24","17/108"))
I=s.eye(3); z,x,u=[I[:,j] for j in range(3)]
n=(z+x+u)/s.sqrt(3)
# direct output-block construction, not original verifier's Kraus stacking
P=lambda v:v*v.H
T=s.kronecker_product
A=s.Matrix.hstack(T(x,n),T(u,z))
O=s.Matrix([[0,0,0],[0,s.Rational(1,4),-s.Rational(1,6)],[0,-s.Rational(1,6),s.Rational(5,9)]])
def eq(v,w):
    if isinstance(v,s.MatrixBase):
        assert all(s.simplify(e)==0 for e in v-w)
    else:
        assert s.simplify(v-w)==0
def partial(R,old):
    return s.Matrix(3,3,lambda i,j:sum(R[3*k+i,3*k+j] if old else R[3*i+k,3*j+k] for k in range(3)))
def diag(g):return s.diag(g,(p-g)/2,(p-g)/2)
c=s.I/7
B=s.Matrix([[a,c],[-c,b]])
N=(1-p)*A*B*A.H+q*T(I,a*P(n)+b*P(z))
for alpha in (F(0),F(1,96),F(1,20),q/a):
    beta=(q-a*alpha)/b
    assert 0<=alpha<=p and 0<=beta<=p
    R=(1-p)*A*B*A.H+a*T(diag(alpha),P(n))+b*T(diag(beta),P(z))
    eq(partial(R,True),a*P(n)+b*P(z))
    eq(partial(R,False),partial(N,False))
    eq(s.trace(T(P(z),O)*R),a*alpha*h)
    t=(alpha+beta)/2
    assert alpha==F(7,2)*q-F(5,2)*t
    print("alpha",alpha,"J",a*alpha*h,"t2",t)
for delta in (F(1,60)-F(1,10**6),F(1,60),F(1,60)+F(1,10**6)):
    lower=a*h*max(F(0),q-F(5,2)*delta)
    print("delta",delta,"lower",lower)
assert a*h*F(5,2)*F(1,10**6)==F(17,67200000)
assert q/(2*b)-q==F(1,60)
print("PASS: four complex marginal allocations; exact threshold neighbors")
