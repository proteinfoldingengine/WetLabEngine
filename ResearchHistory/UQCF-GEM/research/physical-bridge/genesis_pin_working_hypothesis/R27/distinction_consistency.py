"""Exact R27 score-difference constraints. Run with SymPy and assertions enabled."""
import contextlib,io
from itertools import combinations
import sympy as s
if not __debug__: raise RuntimeError("Enable assertions")
with contextlib.redirect_stdout(io.StringIO()):
    from exclusion_gain import H,Ht,Q,z,X,leading,t,K,S,P,eps,pair,bracket
    from incompatibility_identity import ordered,bracket as comm,a,b,c
I=s.I
R=s.Rational
faces=list(combinations(range(4),3))
edges=list(combinations(range(4),2))
def skew(A):
    return s.Matrix([s.expand(s.im(A[i,j])) for i,j in combinations(range(3),2)])
def T(x,y,w):
    return I*s.Matrix([[0,x,y],[-x,0,w],[-y,-w,0]])
x,y,w=s.symbols('x y w',real=True)
assert all(pair(T(x,y,w),p)==0 for p in P)
assert s.Matrix.hstack(*[p.reshape(9,1) for p in P]).rank()==6
normal=s.simplify(skew(Ht.inv()))
assert s.simplify(normal-t/(262-6*t**2)*s.Matrix([1,1,-1]))==s.zeros(3,1)
print("Trace condition at nonzero t: w=x+y")
D=[5184*ordered(f).subs({a:0,b:-3*t,c:3*t}) for f in faces]
C=[5184*comm(P[i],P[j],t*K) for i,j in edges]
N=s.Matrix([[1,0],[0,1],[1,1]])
def rows(ops):
    M=s.Matrix.hstack(*map(skew,ops)).T*N
    assert s.Matrix([pair(T(x,y,x+y),op)/2 for op in ops])==M*s.Matrix([x,y])
    return M
U=rows(D)
V=rows(C)
assert U==s.Matrix([[-3,128],[-3,128],[-3,-134],[-3,-134]])
assert U[[0,2],:].det()==786
assert s.simplify(D[0]-D[1]+D[2]-D[3])==s.zeros(3)
print("Triangle rows",faces,U)
print("Pair rows",edges,V)
classes=set()
for r in range(6):
    i,j=V.row(r)
    null=s.Matrix([j,-i])
    assert null!=s.zeros(2,1)
    zero=tuple(edges[k] for k,v in enumerate(V*null) if v==0)
    classes.add(zero)
    assert len(zero)<=2
    assert len(zero)<2 or set(zero[0]).isdisjoint(zero[1])
assert len(classes)==4
print("All possible nonempty sets of equal pair scores for a nonzero distinction:",sorted(classes))
assert min(leading(X+R(3,4770)*bracket(1)))>0
# Realize two sharp controls. The center offset keeps all six pair signs fixed.
B=T(1,1,-R(7,59))
assert pair(B,Q)==0
for u,v,nedge,nface in [(1,0,4,4),(1,-R(3,134),6,2)]:
    L=T(u,v,u+v)/100
    mats=[H+B+sg*L for sg in (-1,1)]
    assert all(min(leading(m))>0 for m in mats)
    W=[z*z.H+eps*m for m in mats]
    norm=pair(W[0],H.inv())
    assert norm==pair(W[1],H.inv())>0
    def check(A):
        return [s.simplify(pair(m,A.subs(t,R(1,2)))/norm) for m in W]
    def changes(A):
        l,r=check(A)
        return s.simplify(l-r)!=0
    assert not any(changes(p) for p in P)
    assert not changes(X) and check(X)[0]<0
    d0,d1=check(D[0])
    assert s.simplify(d0+d1)==0 and d0>0
    assert sum(map(changes,C))==nedge and sum(map(changes,D))==nface
    assert all(s.sign(l)==s.sign(r)!=0 for l,r in map(check,C+D[1:]))
    print("Distinct scores: pairs",nedge,"triangles",nface,"sign flips only 012")
    print("Common X score",s.N(check(X)[0],10),"012 scores",s.N(d0,10),s.N(d1,10))
print("PASS")
