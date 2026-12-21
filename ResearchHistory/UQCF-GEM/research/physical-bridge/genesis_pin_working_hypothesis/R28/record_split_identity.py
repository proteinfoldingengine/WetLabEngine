"""Channel-independent identity check. Exact symbolic expansion and controls."""
from sympy import I, Matrix, Rational, eye, simplify, sqrt, symbols, trace, zeros
p,a,b,c = symbols("p a b c",real=True)
t = 1-p
assert simplify(1-(p*p*a+t*t*b+2*p*t*c) -
                (p*(1-a)+t*(1-b)+p*t*(a+b-2*c))) == 0
def S(A): return simplify(1-trace(A*A))
def test(U,V):
    # Rows = retained system, columns = complete record.
    Z,B,X = U*U.H,V*V.H,U*V.H
    assert trace(Z)==trace(B)==1 and trace(X)==0
    d = trace((Z-B)**2)
    h = trace(X*X.H)
    for r in [Rational(1,5),Rational(1,2),Rational(4,5)]:
        vals = []
        for w in [1,I,-1,-I]:
            W = sqrt(r)*U + w*sqrt(1-r)*V
            vals.append(S(W*W.H))
        rhs = r*S(Z)+(1-r)*S(B)+r*(1-r)*(d-2*h)
        assert simplify(sum(vals)/4-rhs)==0
        if X==zeros(2): assert vals==[rhs]*4
    return d,h,vals[0]
z,x=eye(2).columnspace()
A=z*z.H
assert test(A,x*z.H)==(2,1,0) # idle
assert test(A,z*x.H)==(0,0,0) # reset and transfer
assert test(A,x*x.H)==(2,0,Rational(8,25)) # full tag
assert test(A,x*(z+I*x).H/sqrt(2))==(2,Rational(1,2),Rational(4,25))
assert test(eye(2)/sqrt(2),(z*z.H-x*x.H)/sqrt(2))[0]==0
print("Identity and 60 exact preparations passed")
