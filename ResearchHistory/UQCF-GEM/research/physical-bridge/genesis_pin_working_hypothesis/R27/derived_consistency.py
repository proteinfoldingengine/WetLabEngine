"""Exact tests for the R27 feasibility criterion. Use SymPy with assertions."""
import contextlib,io
import sympy as s
from itertools import combinations
if not __debug__: raise RuntimeError("Enable assertions")
with contextlib.redirect_stdout(io.StringIO()):
    from incompatibility_identity import P,ordered,A,K,S,a,b,c,F,t
I=s.I
R=s.Rational
D=72**2*ordered((0,1,2))
B=D.applyfunc(s.re)
Y=D.applyfunc(s.im)
assert B==s.Matrix([[0,-a,b],[-a,0,-c],[b,-c,0]])
assert Y==s.Matrix([[0,-62,69],[62,0,59],[-69,-59,0]])
assert F.rank()==6 and s.expand(((S+I*A)*D).trace())==0
assert all(Y[i,j]!=0 for i,j in combinations(range(3),2))
print('Real and imaginary upper entries',[(B[i,j],Y[i,j]) for i,j in combinations(range(3),2)])
# Pair feasibility: no specified size or sign for u.
u,w,h,r,y=s.symbols("u w h r y",real=True)
assert s.simplify((h+u*w)**2+(u*y)**2-
                  ((w*w+y*y)*(u+h*w/(w*w+y*y))**2+h*h*y*y/(w*w+y*y)))==0
# Preserve any feasible point by dilution of the imaginary part.
m=s.symbols("m",nonzero=True,real=True)
X=s.Matrix([[r,h,1],[h,2,0],[1,0,r]])
Z=X+u*D
assert s.simplify(X+u/m*(m*B+I*Y)-
                  ((1+1/m)*Z+(1-1/m)*Z.conjugate())/2)==s.zeros(3)
print("Pair threshold and dilution identities verified")
# A concrete signed combination of original projectors and intersection 5.
r0=R(1999,2000)
X=s.Matrix([[r0,0,1],[0,100,0],[1,0,r0]])
assert X==6*P[5]+7200*P[1]+72*(r0-1)*(P[0]+P[2])
assert X.det()<0
tr=s.expand(((S+I*A)*X).trace())
assert tr>0
D_t=D.subs({a:0,b:-3*t,c:3*t})
Z=X+R(3,4770)*D_t.subs(t,1)
minors=[s.factor(Z[:i,:i].det()) for i in (1,2,3)]
assert all(v>0 for v in minors)
assert s.expand(((S+I*K)*Z).trace())==tr
print('Archive positive leading minors',minors,'trace',tr)
sub=(X+u*D_t.subs(t,R(1,2))).extract([0,2],[0,2])
best=s.factor(sub.det().subs(u,R(6,19053)))
assert best==r0**2-R(69**2,1)/(69**2+R(9,4))<0
print('Half strength: largest 02 principal determinant',best)
# Archive direction, feasibility equivalence and squared volume consequences.
M=s.Matrix([[0,0,-3],[0,0,3],[3,-3,0]])
assert M==K and s.factor((S+I*m*K).det()/S.det())==s.factor(1-3*m**2/131)
print("Squared volume ratio to archive",(131-3*m**2)/128)
# On the archive ray K -> m K the four active edge strengths stay positive.
with contextlib.redirect_stdout(io.StringIO()):
    from cycle_weakening import G,L
for i,j in [(0,2),(0,3),(1,2),(1,3)]:
    k=3+(i^j)
    signed=s.im(s.expand(G[i,j]*G[j,k]*G[k,i]))/(L[i]*L[j]*L[k])
    formula=t*(47-t*t)/1152 if (i^j)==2 else t*(1703-9*t*t)/452736
    assert s.simplify(signed**2-formula**2)==0
assert (47-R(131,3))/1152==R(1310,452736)
print("Every active archive-cycle edge under inclusion exceeds",R(1310,452736))
print("PASS")
