"""Exact R27 mutual reference checks. Run with SymPy and assertions enabled."""
import contextlib
import io
from itertools import permutations
import sympy as s

if not __debug__:
    raise RuntimeError("Enable assertions")
with contextlib.redirect_stdout(io.StringIO()):
    from plane_visibility import C, H, T, x, y, t, a, b, scores, edges, rays

z,u,v = s.symbols('z u v', real=True)
A = T.subs(x,z-y)
B = A.subs({y:u,z:v})
D = 30*(131-3*t**2)
Z = (131*y*u+3*z*v+3*s.I*t*(y*v-z*u))/D
h = H.inv()
direct = (rays[4]*A*h*B).trace()
assert s.factor(direct-Z)==0
assert s.factor((h*A*h*B).trace()/2-s.re(Z))==0
da2,db2 = (131*y**2+3*z**2)/D,(131*u**2+3*v**2)/D
r2 = 3*t**2/131
assert s.factor(Z*s.conjugate(Z)-r2*da2*db2-(1-r2)*s.re(Z)**2)==0
assert s.simplify(Z.subs({y:1,z:0,u:0,v:1})-3*s.I*t/D)==0
print('Complex overlap, real part, sharp bound identity and disjoint example PASS')
G = C[:,:4].T*H*C[:,:4]
V = range(4)
autos = [p for p in permutations(V) if G.extract(p,p)==G]
anti = [p for p in permutations(V) if G.extract(p,p)==G.conjugate()]
print('Unitary permutations',autos,'conjugating permutations',anti)
assert len(autos)==len(anti)==2
# Extract coordinates from each admissible vertex using only normalized Gram entries.
sa = [s.cancel(q.subs(x,z-y)) for q in scores]
sb = [q.subs({y:u,z:v}) for q in sa]
for sign in (1,-1):
    for p in permutations(V):
        choices = []
        for i in p:
            j,k = [next(l for l in p if s.re(G[i,l])==w) for w in (-69,59)]
            if s.im(G[i,j]).coeff(t)*sign>=0:
                continue
            def coord(q):
                return s.Matrix([s.cancel(q[edges.index(tuple(sorted((i,l))))]/f)
                                 for l,f in ((j,sign*a),(k,sign*b))])
            choices.append((coord(sa),coord(sb)))
        assert len(choices)==2
        assert choices[0][0]==-choices[1][0] and choices[0][1]==-choices[1][1]
        for alpha,beta in choices:
            assert alpha*beta.T==s.Matrix([y,sign*z])*s.Matrix([u,sign*v]).T
            Y,L = alpha
            U,N = beta
            assert s.expand((131*Y*U+3*L*N+3*s.I*sign*t*(Y*N-L*U))-D*Z)==0
print('24 labelings x 2 signs x 2 choices PASS')
X = s.Matrix([y,z])
Y = s.Matrix([u,v])
R = (X*Y.T+Y*X.T)/2
assert s.expand(2*(R.T*R).trace()-X.dot(X)*Y.dot(Y)-X.dot(Y)**2)==0
print('Exchange-symmetric tensor identity PASS')
for q in (s.Rational(1,2),1):
    print('t',q,'minimum normalized modulus',s.sqrt(r2.subs(t,q)).evalf(12))
print('PASS')
