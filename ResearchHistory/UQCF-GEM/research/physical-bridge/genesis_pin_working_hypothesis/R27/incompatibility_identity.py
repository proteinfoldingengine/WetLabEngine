"""Exact R27 first commutators and metric freedom. SymPy, assertions enabled."""
import contextlib,io
from itertools import combinations, permutations
import sympy as s
if not __debug__: raise RuntimeError("Enable assertions")
with contextlib.redirect_stdout(io.StringIO()):
    from collective_identity import d
    from cycle_weakening import C,L,S,K,A,a,b,c,t
P=[C[:,j]*C[:,j].T/L[j] for j in range(7)]
pairs=list(combinations(range(3),2))
def vec(X):
    return s.Matrix(list(X.diagonal())+[f(X[j,k]) for f in (s.re,s.im) for j,k in pairs])
def stack(ms):return s.Matrix.hstack(*(vec(x) for x in ms))
def bracket(X,Y,B=A):
    G=S+s.I*B
    return s.expand(s.I*(X*G*Y-Y*G*X))
def diff(i,j):return P[i]-P[j]
def ordered(triple):
    i,j,k=triple
    return bracket(diff(j,i),diff(k,i))
F=stack(P)
assert F.rank()==6 and F[6:,:]==s.zeros(3,7)
for i,j,k in permutations(range(4),3):
    V=vec(ordered((i,j,k)))
    assert V[6:,:]!=s.zeros(3,1)
    assert V[6:,:].jacobian((a,b,c))==s.zeros(3,3)
    assert V[:6,:].jacobian((a,b,c)).rank()==3
print("All 24 ordered original triples: nonzero fixed skew component, real response rank 3")
U=stack([ordered(x) for x in combinations(range(4),3)])
assert all(U[6:,idx].det()!=0 for idx in combinations(range(4),3))
det=s.factor(U[6:,:3].det())
print("Any three of four face commutators complete rank 9. First skew minor",det)
X=stack([bracket(P[i],P[j]) for i,j in pairs])
assert X[6:,:].det()!=0
print("Direct pairs 01,02,12 also complete rank 9")
T=stack([bracket(P[i],P[j]) for i,j in combinations(range(4,7),2)])
assert T[6:,:]==s.zeros(3,3)
print("Intersection-only brackets add zero directions")
# Every first commutator in a common real coefficient span obeys the scaling identity.
BB=stack([bracket(P[i],P[j],t*K) for i,j in combinations(range(7),2)])
scale=s.diag(*([t]*6+[1]*3))
assert BB==scale*BB.subs(t,1)
assert scale*F==t*F and scale.det()==t**6
assert BB.subs(t,1).rank()==8 and BB.subs(t,0).rank()==3
print("Bracket-only rank 8 at positive t, 3 at t=0")
def trace_row(B):
    H=S+s.I*B
    return s.Matrix([[*list(S.diagonal()),*[2*S[i,j] for i,j in pairs],*[2*B[i,j] for i,j in pairs]]])
assert (trace_row(t*K)*BB).applyfunc(s.expand)==s.zeros(1,21)
assert (trace_row(A)*U).applyfunc(s.expand)==s.zeros(1,4)
assert (trace_row(A)*BB.subs(t,1)).jacobian([a,b,c]).rank()==3
assert (trace_row(A)*U.subs({a:0,b:-3,c:3})).jacobian([a,b,c]).rank()==3
print("Common trace constraints from archived difference brackets have rank 3")
print("Seven projectors and 21 brackets: all subset ranks invariant for t>0 by invertible row and column scaling")
print("Commuting pairs at archive", [p for j,p in enumerate(combinations(range(7),2)) if BB[:,j].subs(t,1)==s.zeros(9,1)])
assert d.subs(t,1)!=d.subs(t,s.Rational(1,2))
print("Common determinants at t=1 and t=1/2",d.subs(t,1),d.subs(t,s.Rational(1,2)))
print("First face bracket coordinates times 72^2",list(72**2*U[:,0]))
print("PASS")
