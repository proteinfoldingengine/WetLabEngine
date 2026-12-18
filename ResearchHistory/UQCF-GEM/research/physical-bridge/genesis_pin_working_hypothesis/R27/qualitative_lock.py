"""Rank-three phase locking and a higher-dimensional control. SymPy 1.14."""
import sympy as S
r=62
a,b=S.sqrt(4770),S.sqrt(3490)
z,c=S.symbols('z c')
G=S.Matrix([[72,r,a,b],[r,72,b*z,a/z],[a,b/z,72,r/z],[b,a*z,r*z,72]])
p=S.expand(G.det(method='berkowitz'))
ref=136/S.sqrt(18497)
outer=S.Rational(808,5)/S.sqrt(18497)
assert outer>1 and 0<ref<1
def determinant(x):return -66589200*(x-ref)*(x-outer)
assert S.expand(p-determinant((z+1/z)/2))==0
assert S.simplify(18497-136**2)==1
# Reference phase of 012 is arg(62*(59+3i)*(69-3i)).
I=S.I
t=S.expand(62*(59+3*I)*(69-3*I))
assert S.re(t)==136*S.im(t) and S.im(t)>0
assert S.expand(G[:3,:3].det().subs(z,(136+I)/S.sqrt(18497)))==7680
# All cosines strictly between ref and 1 give positive definite matrices:
# upper-left third minor is increasing in c and the determinant is positive.
minor=72**3-72*(r*r+a*a+b*b)+2*r*a*b*c
assert S.expand(G[:3,:3].det()-minor.subs(c,(z+1/z)/2))==0
assert 72**2>r**2 and minor.diff(c)>0
assert determinant((ref+1)/2)>0
print('roots',S.N(ref,14),S.N(outer,14),'absolute phase',S.N(S.acos(ref),14))
print('rank four control determinant at midpoint',S.N(determinant((ref+1)/2)))
