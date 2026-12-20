"""R27 shared geometry checks. Run with SymPy and assertions enabled."""
import contextlib
import io
from itertools import permutations
import sympy as s
if not __debug__:
    raise RuntimeError("Enable assertions")
with contextlib.redirect_stdout(io.StringIO()):
    from coherence_reference import A, G, H, t, y, z, da2
    from cycle_weakening import M
def zero(E):
    return all(s.factor(q)==0 for q in E)
W=M.T*H*M
T=M.T*A*M
L=W[1:,1:]
q=T[1:,0]/s.sqrt(20)
assert s.factor((q.H*L.inv()*q)[0]-da2)==0
r2=3*t**2/131
assert s.factor((q.H*s.diag(1/s.Integer(6),1/s.Integer(262))*q)[0]-(1-r2)*da2)==0
lam=s.symbols('lam')
assert s.factor((s.diag(1/s.Integer(6),1/s.Integer(262))*L).charpoly(lam).as_expr()-(lam-1)**2+r2)==0
print("Norm, intersection projector sum expectation and spectrum PASS")
# Plane of original 0,1 is span of w4 and w5+w6.
E=M.inv()*s.eye(3)[:,:2]
assert E==s.Matrix([[1,1],[1,-1],[1,-1]])/2
p=s.Matrix([1,1])
assert (p.T*L*p)[0]==268
assert (p.T*q)[0].subs(z,y)==0
# Stronger control: same occupied three-space, common 0,1 and w4.
# At t=1 reflect complementary direction perpendicular to w5+w6.
K=L.subs(t,1)
R=2*p*p.T*K/268-s.eye(2)
assert zero(R.H*K*R-K) and zero(R*p-p)
k=s.symbols('k',real=True)
f=K.inv()*q.subs({y:1,z:k})
poly=s.factor((f.H*K*R*f)[0])
roots=s.solve(poly,k)
assert len(roots)==2 and all(h.is_real and s.simplify(poly.subs(k,h))==0 for h in roots)
print("Same-span reflected contrast inner product",poly,"zeros",roots)
# All triple isometries at archive strength extend to the fourth ray.
G1=G.subs(t,1)
def tri(p):
    a,b,c=p[:3]
    return (abs(G1[a,b])**2,abs(G1[b,c])**2,abs(G1[c,a])**2,
            s.expand(G1[a,b]*G1[b,c]*G1[c,a]))
P=list(permutations(range(4)))
valid=[(p,h) for p in P for h in P if tri(p)==tri(h)]
assert all(G1.extract(p,p)==G1.extract(h,h) for p,h in valid)
print("Ordered triple pairs",len(P)**2,"compatible",len(valid),"all extend")
# Sharp threshold in a real plane. Two unit anchors separated by theta.
alpha,theta=s.symbols('alpha theta',real=True)
def ray(a):
    return s.Matrix([s.cos(a),s.sin(a)])
assert s.trigsimp(ray(-alpha).dot(ray(theta+alpha))-s.cos(theta+2*alpha))==0
assert s.trigsimp(ray(0).dot(ray(s.pi/2-2*alpha))-s.sin(2*alpha))==0
print("Sharp angular threshold PASS")
print("Archive r",s.sqrt(r2.subs(t,1)).evalf(12),"threshold degrees",
      (180*s.asin(s.sqrt(r2.subs(t,1)))/s.pi).evalf(12))
print("PASS")
