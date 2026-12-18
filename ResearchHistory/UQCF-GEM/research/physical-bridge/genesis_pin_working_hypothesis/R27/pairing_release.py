"""Exact unpaired witness on releasing the fourth local marginal. SymPy 1.14."""
from sympy import Matrix, I, sqrt, Rational as Q, simplify, N, expand
r=Q(31,36);a=sqrt(4770)/72;b=sqrt(3490)/72
z=(136+I)/sqrt(18497)
G=Matrix([[1,r,a],[r,1,b*z],[a,b*z.conjugate(),1]])
assert simplify(G.det())>0
def phase(t):return (1+I*t)/(1-I*t)
def test(s):
    v=Matrix([b,a*phase(Q(1,2000)),r*phase(s)])
    return simplify(expand((v.H*G.inv()*v)[0]-1))
low,high=Q(-8,1000),Q(-75,10000)
assert test(low)>0 and test(high)<0
print('signed squared norm errors',N(test(low),12),N(test(high),12))
def lb(x):return x-x**3/3
t=Q(1,136);x=Q(1,2000)
assert 0<2*lb(x)<2*x<lb(t)
assert 2*lb(-high)+2*lb(x)>2*t
assert 2*(-low)+2*x<1
# Therefore 0 < theta013 < theta012 < |theta123| < |theta023| < 1.
assert 72**3-72*(3844+4770+3490)+2*62*sqrt(4770*3490)*(1-Q(16,1000)**2/2)>0
print('four unequal positive minors certified')
