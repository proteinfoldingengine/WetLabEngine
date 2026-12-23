"""Independent sign control added in response to the Batch 48 review."""
import json
from sympy import eye, Rational, simplify, symbols, trace

n = 3
I = eye(n)
P = [I - I.col(i)*I.row(i) for i in range(n)]
def call(rho,i):
    return Rational(3,2)*P[i]*rho*P[i]
def state(row):
    rho = I/3
    for i in row:
        before_normalization = call(rho,i)
        rho = before_normalization/trace(before_normalization)
    return rho
full, short = state([0,1]), state([1])
out = []
for w,expected in [(0,Rational(3,4)),(2,-Rational(3,4)),(1,0)]:
    p,q=trace(call(full,w)),trace(call(short,w))
    assert p-q==expected
    out.append({'w':w+1,'full_density':str(p),'last_only_density':str(q),'full_minus_last':str(p-q)})
d,r,t,S,X = symbols('d r t S X', positive=True)
p = d/r*(1-(S-(1-t)*S*X)/(r-1+t))
q = d/r*(1-S/r)
assert simplify(p-q-d*(1-t)*S*(r*X-1)/(r**2*(r-1+t)))==0
print(json.dumps({'basis_indices_start_at':1,'u':1,'v':2,'density_relative_to_Haar':out,
                  'positive_sign_identity':True},indent=2))
