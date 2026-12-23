"""Symbolic reconstruction of the sharp and partially legible flags on quiet_x."""
import json
from sympy import Matrix, Rational, eye, sqrt, simplify, symbols, zeros

checks=0
def eq(a,b):
    global checks
    e=a-b
    if isinstance(e,Matrix):
        if e.applyfunc(simplify)!=zeros(*e.shape): raise AssertionError(e)
    else:
        if simplify(e)!=0: raise AssertionError(e)
    checks+=1

z,x,u=eye(3).columnspace()
def turn(a,b):
    h=b*a.T-a*b.T
    return (eye(3)+h+h*h/(1+(a.T*b)[0])).applyfunc(simplify)

n=(z+x+u)/sqrt(3)
q=(x+u)/sqrt(2)
R=turn(q,x)*turn(n,z)
R=R.applyfunc(simplify)
eq(R.T*R,eye(3))
eq(R.det(),1)
eq(R*n,z)
eq(R[0,2],1/sqrt(3))
eq(R[2,0],0)
eq(R.trace(),1/sqrt(2)+1/sqrt(3)+1/sqrt(6))
P0=eye(3)-z*z.T
P1=eye(3)-(z+x)*(z+x).T/2
K=n*n.T*P1*P0
eq(K.T*K,u*u.T/3)
eq(K*R*z,zeros(3,1))
eq(K*z,zeros(3,1))
eq(turn(q,x)*z,z)
# Before the weak update the two pointer weights are proportional to 9 and 5.
weights=Matrix([9,5])
updated=Matrix([4*weights[0],weights[1]])
w=updated[0]/sum(updated)
eq(w,Rational(36,41))
D=3-R.trace()
F=(R+R.T+(1-R.trace())*eye(3))/D
eq(F.trace(),1)
eq(R*F,F)
eq(F*F,F)
eq(F.T,F)
eq(F[2,0],1/(sqrt(3)*D))
a=K*R*F*z
b=K*R*(eye(3)-F)*z
eq(a+b,zeros(3,1))
p=8/(41*D**2)
eq(w*((a.T*a)[0]+(b.T*b)[0]),p)
h=symbols("h",real=True)
eq(w*((a.T*a)[0]+(b.T*b)[0]+2*h*(a.T*b)[0]),(1-h)*p)
fixed_weight=w*F[0,0]+1-w
print(json.dumps(dict(symbolic_checks=checks,block_trace=str(R.trace()),
      weight_middle=str(w),fixed_weight=float(fixed_weight),
      unflagged=0,pointer_dephasing=0,sharp_formula="8/(41*(3-Tr(R))**2)",
      sharp_probability=float(p),real_overlap_factor="1-h"),indent=2))
