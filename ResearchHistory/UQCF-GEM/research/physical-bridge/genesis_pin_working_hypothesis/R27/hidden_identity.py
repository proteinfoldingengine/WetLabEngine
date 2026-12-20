"""Exact checks for a hidden R27 contrast. SymPy and assertions required."""
import contextlib,io
import sympy as s
from itertools import combinations
if not __debug__: raise RuntimeError("Enable assertions")
with contextlib.redirect_stdout(io.StringIO()):
    from exclusion_gain import H,Ht,Q,X,leading,t,K,S,P,pair,bracket
    from incompatibility_identity import ordered,bracket as comm,a,b,c
    from cycle_weakening import M
I=s.I
R=s.Rational
x,y=s.symbols("x y",real=True)
T=I*s.Matrix([[0,x,y],[-x,0,x+y],[-y,-x-y,0]])
def skew(A):
    return s.Matrix([s.im(A[i,j]).expand() for i,j in combinations(range(3),2)])
ops=[5184*comm(P[i],P[j],t*K) for i,j in combinations(range(4),2)]
ops.extend(5184*ordered(f).subs({a:0,b:-3*t,c:3*t}) for f in combinations(range(4),3))
V=s.Matrix.hstack(*map(skew,ops)).T*s.Matrix([[1,0],[0,1],[1,1]])
assert V.rank()==2
directions=set()
for i,j in V.tolist():
    d=s.Matrix([j,-i])
    if list(V*d).count(0)==2:
        directions.add(tuple(d/d[next(k for k in range(2) if d[k])]))
assert len(directions)==4
print("Exactly eight nonzeros: (x,y) directions",sorted(directions))
G=Ht.inv()
lam2=(3*(x+y)**2+131*y**2)/(30*(131-3*t**2))
assert T.det()==0 and pair(T,G)==0
assert s.simplify(s.trace(G*T*G*T)/2-lam2)==0
assert all(pair(T,p)==0 for p in P)
assert s.expand(M.T*T*M-s.Matrix([[0,2*I*y,-2*I*(x+y)],[-2*I*y,0,0],[2*I*(x+y),0,0]]))==s.zeros(3)
assert s.expand(M.T*Ht*M)==s.Matrix([[20,0,0],[0,6,6*I*t],[0,-6*I*t,262]])
assert s.expand(T*s.Matrix([x+y,-y,x]))==s.zeros(3,1)
print("Squared trace distance",lam2)
# Negative-X control with unchanged spectrum, opposite D012 and eight contrasts.
T0=T.subs({x:-134,y:3})/134
q=s.Matrix([1,0,R(131,6164)*(-46+I)])
h=H.inv()
assert pair(q*q.H,X)<0 and pair(q*q.H,Q)==0
assert s.simplify((q.H*h*T0*h*q)[0])==0
assert min(leading(X+R(3,4770)*bracket(1)))>0
e=R(1,10**9)
W=[q*q.H+e*(H+sign*T0) for sign in (-1,1)]
for A0 in W:
    assert min(leading(A0))>0
d=pair(W[0],h)
assert d==pair(W[1],h)>0
l=s.symbols("l")
assert (W[0]*h).charpoly(l).as_expr().expand()==(W[1]*h).charpoly(l).as_expr().expand()
def vals(A0):
    return [s.factor(pair(w,A0.subs(t,R(1,2)))/d) for w in W]
assert all(vals(p)[0]==vals(p)[1] for p in P)
assert vals(X)[0]==vals(X)[1]<0
assert vals(Q)[0]==-vals(Q)[1]!=0
changes=[j for j,B in enumerate(ops) if vals(B)[0]!=vals(B)[1]]
assert changes==list(range(8))
print("Equal characteristic polynomials, equal seven scores, changed indices",changes)
print("Common X",s.N(vals(X)[0],12),"D012",list(map(lambda u:s.N(u,12),vals(Q))))
print("Pair trace distance",s.N(2*e*s.sqrt(lam2.subs({t:R(1,2),x:-1,y:R(3,134)}))/d,12))
# Common shift in a different invisible direction. The whole difference stays fixed.
shift=T.subs({x:1,y:R(3,128)})
assert all(pair(shift,p)==0 for p in P+[X,Q,h])
for sign in (-1,1):
    shifted=[w+sign*e*shift for w in W]
    assert all(min(leading(w))>0 for w in shifted)
    assert shifted[0]-shifted[1]==W[0]-W[1]
print("Distinct pairs with identical complete difference and original scores verified")
print("PASS")
