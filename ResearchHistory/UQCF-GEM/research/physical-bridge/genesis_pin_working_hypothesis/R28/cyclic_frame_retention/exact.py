"""Independent symbolic proof checks for CFR. Python 3.12, SymPy 1.14."""
import sympy as s
from fractions import Fraction as Q
a,b,c=s.sqrt(s.Rational(4,5)),s.sqrt(s.Rational(1,2)),s.sqrt(s.Rational(2,5))
G=s.Matrix([[1,a,b],[a,1,c],[b,c,1]])
e=s.ones(3,1)
T=G-s.eye(3)
assert G.det()==s.Rational(1,10) and G[:2,:2].det()==s.Rational(1,5)
M=s.Matrix.hstack(e,G*e,G**2*e)
assert s.simplify(M.det()-2*(a-b)*(a-c)*(b-c))==0 or s.simplify(M.det()+2*(a-b)*(a-c)*(b-c))==0
assert (a-b)*(a-c)*(b-c)>0
print('positive singleton Gram: det',G.det(),'cyclic rank',M.rank())
p=s.Symbol('p')
f=p**3-s.Rational(17,10)*p+s.Rational(4,5)
J=T+p*s.eye(3)
assert s.expand(J.det()-f)==0
assert list(J.adjugate().diagonal())==[p*p-c*c,p*p-b*b,p*p-a*a]
lo,hi=Q(9013,10000),Q(9014,10000)
def poly(x): return x**3-Q(17,10)*x+Q(4,5)
assert poly(lo)<0<poly(hi) and 3*lo**2>Q(17,10)
L,U=Q(8123,10000),Q(81253,100000)
assert L<lo**2<hi**2<U
x,y,z=Q(4,5),Q(1,2),Q(2,5)
assert y*z<x*L and x*z<y*L
low=[Q(i,1000) for i in (642,558,110)]
high=[Q(i,1000) for i in (643,560,112)]
for i,d in enumerate((z,y,x)):
    assert low[i]**2<L-d<U-d<high[i]**2
assert high[0]<low[1]+low[2]
A,B,C=high
assert Q(894,1000)**2<x and Q(707,1000)**2<y and Q(632,1000)**2<z
Rmin=1+Q(1,3)*(Q(894,1000)*(L-Q(1,10))/(A*B)
                 +Q(707,1000)*(L-Q(7,10))/(A*C)
                 +Q(632,1000)*(Q(9,10)-U)/(B*C))
assert Rmin>Q(224,100)
qmax=(2+hi-Rmin)/(L+lo-Q(7,10))
assert 0<qmax<Q(13,20)
assert Q(33,100)**2+Q(199,90000)==Q(1,9)
assert Q(8,9)-2*Q(13,20)*(1-Q(33,100))>0
# Check target g independently for the aligned positive singleton Gram.
alpha=s.simplify((e.T*G.inv()*e)[0]/3)
for t in [0,s.Rational(1,5),-s.Rational(1,30),s.Rational(33,100)]:
    assert s.Rational(8,9)-2*alpha*(1-t)>0
# Repeated eigenvalues: the all-ones vector is a single eigenline.
D=(s.eye(3)+s.ones(3))/2
assert D*e==2*e and D.det()>0 and (D-s.eye(3)/2).rank()==1
# Rank-two four-flag obstruction via independent Hermitian coordinates.
flags=[s.Matrix(v) for v in ((1,0),(1,1),(0,1),(1,s.I))]
P=[v*v.H/(v.H*v)[0] for v in flags]
rows=s.Matrix([[m[0,0],m[1,1],s.re(m[1,0]),s.im(m[1,0])] for m in P])
assert abs(rows.det())==s.Rational(1,4)
print('noncyclic W completion: triangle, q < 13/20, strict Schur, four-flag span verified')
print('repeated eigenvalue control: cyclic dimension 1')
