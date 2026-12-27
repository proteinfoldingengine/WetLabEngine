import sympy as s
from itertools import combinations
I=s.I
def norm(v):
    v=s.Matrix(v);return v/s.sqrt((v.H*v)[0])
def simp(m):return m.applyfunc(s.simplify)
def gram(vs): return simp(s.Matrix.hstack(*vs).H*s.Matrix.hstack(*vs))
def W(g):return simp(g.multiply_elementwise(g.conjugate()))
def cubic(g):return s.simplify(s.trace(g**3))
def prod(v,e): return s.kronecker_product(v,e)
def eq(a,b):return simp(a-b)==s.zeros(*a.shape)
h,a,y,b,z=map(norm,([1,0,0],[2,1,0],[1,0,1],[1,I,I],[1,-I,I]))
vs=[h,a,y,b,z]; G=gram(vs); w=W(G)
assert G.rank()==3 and cubic(G)==s.Rational(194,5)
assert [w[0,j] for j in range(1,5)]==[s.Rational(4,5),s.Rational(1,2),s.Rational(1,3),s.Rational(1,3)]
# Same common environment ray, independent phases and label transport.
e=norm([3,4*I]); phases=[1,I,-1,-I,(3+4*I)/5]
local=[p*v for p,v in zip(phases,vs)]
env=[s.conjugate(p)*e for p in phases]
out=[prod(v,t) for v,t in zip(local,env)]
assert eq(gram(out),G) and eq(W(gram(local)),w)
assert cubic(gram(local))==cubic(G) and gram(local).rank()==G.rank()
for perm in [(4,1,3,0,2),(2,3,0,4,1)]:
    assert cubic(gram([local[i] for i in perm]))==cubic(G)
# Same W mirror: rank preserved but cubic changes, so not common-isometry pure retained output.
mirror=vs[:-1]+[norm([1,-I,-I])]
assert eq(W(gram(mirror)),w) and cubic(gram(mirror))==s.Rational(184,5)
print("Five-ray root-star W retained; global/local cubic 194/5; rank 3; mirror cubic 184/5 rejected by conditional inheritance.")
# Disconnected retained edges, with nonzero cross-input edges: both components preserve edge weight.
u,v=norm([1,0]),norm([3,4]); f,g=norm([1,0]),norm([3,4])
loc=[u,v,u,v]; env=[f,f,g,g]; orig=[prod(x,t) for x,t in zip(loc,env)]
G0,G1=gram(orig),gram(loc); W0,W1=W(G0),W(G1)
assert W0[0,1]==W1[0,1]==W0[2,3]==W1[2,3]==s.Rational(9,25)
assert all(W0[i,j]>0 for i in [0,1] for j in [2,3])
assert W0[0,2]==s.Rational(9,25) and W1[0,2]==1
assert G0.rank()==4 and G1.rank()==2 and cubic(G0)!=cubic(G1)
print("Disconnected retained-edge countercontrol: input cross W=9/25 versus local W=1; occupied rank 4 -> 2.")
# Connected only by zero edge fails to force common complementary ray.
q=norm([0,1]); zz=[prod(u,f),prod(q,g)]
assert W(gram(zz))[0,1]==W(gram([u,q]))[0,1]==0
assert abs((f.H*g)[0])**2==s.Rational(9,25)
print("Zero-edge control: overlap equality 0, distinct complementary rays.")
# Mixed marginal: supply common maximally entangled spectator. Global Gram preserved; local mixed fidelities stay W.
bell=norm([1,0,0,1]); mixedGlobal=[prod(x,bell) for x in vs]; assert eq(gram(mixedGlobal),G)
rho=[s.kronecker_product(x*x.H,s.eye(2)/2) for x in vs]
for i,j in combinations(range(5),2):
    # root fidelity Tr sqrt(sqrt(rho_i) rho_j sqrt(rho_i)); rho_i=P_i⊗I/2, hence two equal eigenvalues W_ij/4.
    root=s.kronecker_product(vs[i]*vs[i].H,s.eye(2)/s.sqrt(2))
    assert eq(root*rho[j]*root,w[i,j]*s.kronecker_product(vs[i]*vs[i].H,s.eye(2))/4)
R=sum(rho,s.zeros(6)); assert s.simplify(s.trace(R**3))==s.Rational(97,10)
print("Mixed spectator control: all squared fidelities W; local density-sum cubic 97/10, not the pure-projector cubic.")
# Identity, no physical dynamics: the common hypothetical isometry can be identity on its domain.
assert eq(gram([s.eye(3)*x for x in vs]),G)
print("Identity and phase/permutation controls pass. No physical trigger; exact symbolic checks only.")
