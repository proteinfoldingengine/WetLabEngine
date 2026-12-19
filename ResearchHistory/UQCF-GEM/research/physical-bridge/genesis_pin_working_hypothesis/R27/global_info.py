"""Spectral tests in the R27 three-sector model. Run with assertions."""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import finite as f
from itertools import combinations
from sympy import Matrix,I,diag,expand
Q=Matrix([[1]*4,[1,1,I,I],[1,-1,1,-1]])
G=Q.H*diag(64,3,5)*Q
T=list(combinations(range(4),3))
ref=[expand(G.extract(t,t).det()) for t in T]
assert ref==[7680]*4
one=(f.point(1),f.point(0))
def gram_minors(box):
    x,y,v,w=[(box[j],box[j+1]) for j in range(0,8,2)]
    U=[(one,one),(f.cm(x,v),f.cm(y,w)),(x,y),(v,w)]
    def g(i,j):
        return f.link(f.both(f.bar(U[i]),U[j]))
    for a,b,c in T:
        z=f.cm(f.cm(g(a,b),g(b,c)),g(c,a))
        yield f.add(f.point(72**3-72*sum(f.lengths)),f.times(2,z[0]))
for box in f.seen:
    m=list(gram_minors(box))
    assert all(0<a<=b<6638*f.B for a,b in m)
assert len(f.seen)==16
print("All 64 unequal-case three-column minors in (0,6638), reference 7680.")
from sympy import symbols,Rational as R,simplify,prod
a,b,c=symbols("a b c",real=True)
p=[a,b,c,1-a-b-c]
def stats(M):
    purity=sum(p[i]*p[j]*M[i,j]*M[j,i] for i in range(4) for j in range(4))/72**2
    determinant=sum(prod(p[i] for i in t)*M.extract(t,t).det() for t in T)/72**3
    return Matrix([expand(purity),expand(determinant)])
V=diag(8,3**R(1,2),5**R(1,2))*Q
rho=V*diag(*p)*V.H/72
S=stats(G)
assert simplify((rho*rho).trace()-S[0])==simplify(rho.det()-S[1])==0
assert stats(G.conjugate())==S
z=expand(G[0,1]*G[1,2]*G[2,0])
assert z==252960+1860*I
J=S.jacobian([a,b]).subs({a:R(1,10),b:R(2,10),c:R(3,10)})
print("Weight Jacobian",J,"determinant",J.det())
assert J.det()!=0
# Fourth-column sign alternative leaves the first triangle untouched.
V2=V.copy()
V2[1,3]*=-1
G2=V2.H*V2
assert G2[:3,:3]==G[:3,:3]
assert [expand(G2[i,j]*G2[j,i]) for i,j in combinations(range(4),2)]==[3844,4770,3490,3490,4770,3136]
assert expand((stats(G2)-S)[0]-2*c*p[3]*(3136-3844)/72**2)==0
print("Triangle fixed, omitted squared overlap 3844 or 3136.")
