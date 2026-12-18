"""Exact determinant identity and sharp floor for six R27 overlap magnitudes."""
import sympy as S
from itertools import permutations
r=62
a,b=S.sqrt(4770),S.sqrt(3490)
K=72*r*a*b
C=r*r*b*b
assert C<r*r*a*a and C<a*a*b*b and C<K
x,y,z=S.symbols('x y z',nonzero=True)
# x,y,z are cycle factors for 012,013,023 in positive row-0 gauge.
G=S.Matrix([[72,r,a,b],[r,72,b*x,a*y],[a,b/x,72,r*z],[b,a/y,r/z,72]])
def cos(q):return (q+1/q)/2
D=G.subs({x:1,y:1,z:1}).det()
assert D>0
L=D-2*K*sum(1-cos(v) for v in [x,y,z,x*z/y])
L+=2*(C*(1-cos(x*z))+a*a*b*b*(1-cos(x/y))+r*r*a*a*(1-cos(y/z)))
assert S.expand(G.det(method='berkowitz')-L)==0
c=S.symbols('c')
P=D-8*K*(1-c)+4*C*(1-c*c)
root=(216*S.sqrt(18497)-131*S.sqrt(3490))/21638
assert S.simplify(P.subs(c,root))==0 and root<1 and root>S.Rational(99999,100000)
assert S.expand(G.det(method='berkowitz').subs({y:x,z:x})-P.subs(c,cos(x)))==0
assert 72**2>r**2
assert 72**3-72*(r*r+a*a+b*b)+2*K*root>0
for q in set(permutations([1,1,-1,-1])):
 assert sorted(abs(q[0]+q[j]) for j in [1,2,3])==[0,0,2]
print('floor radians',S.N(S.acos(root),15),'reference',S.N(S.atan(S.Rational(1,136)),15))
