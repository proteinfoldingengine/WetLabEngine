"""Exact algebra for Q04-LOOP-SUPPORT. Python 3.12 / SymPy 1.14."""
from pathlib import Path
import hashlib
import runpy
import sympy as s

if not __debug__:
    raise RuntimeError("Assertions required")

I, S, M, Q, D = s.I, s.sqrt, s.Matrix, s.Rational, s.diag
one=s.eye(2)
X=M([[0,1],[1,0]])
Y=M([[0,-I],[I,0]])
Z=D(1,-1)
def simp(x):
    return s.simplify(s.expand_complex(x))
def sq(x):
    return simp(x*x.conjugate())
def same(a,b):
    assert (a-b).applyfunc(simp).is_zero_matrix is True
def gram(flags):
    return M(len(flags),len(flags),lambda j,k:simp(s.trace(flags[j].H*flags[k])))
def partial(flags,side):
    return [((f.H*f).T if side=='R' else f*f.H).applyfunc(simp) for f in flags]
def span_rank(mats):
    return M([list(m) for m in mats]).rank()

# Independently reconstruct original and alternate by aligning phases at ray 0.
A,B,C=Q(8,9),Q(1,24),Q(5,72)
u=M([S(A),(1+I)*S(B)/2,0])
v=M([0,(1-I)*S(B)/2,0])
w=M([0,0,I*S(C)])
signs=[(1,1),(1,-1),(-1,1),(-1,-1)]
F=M.hstack(*[u+i*v+j*w for i,j in signs])
G=(F.H*F).applyfunc(simp)
assert G.rank()==3 and G.nullspace()==[M([1,-1,-1,1])]
J=D(*[g.conjugate()/S(sq(g)) for g in G[0,:]])
H=(J.H*G*J).applyfunc(simp)
H[1,3],H[3,1]=H[3,1],H[1,3]
H=(J*H*J.H).applyfunc(simp)
proj=(F[:,:3].H.inv()*H[:3,3]).applyfunc(simp)
alpha,beta,gamma=(M.hstack(u,v,w).inv()*proj).applyfunc(simp)
eta=simp(1-(proj.H*proj)[0])
full=F.row_join(proj)
K=(full.H*full).applyfunc(simp)
K[4,4]+=eta
same(K.extract([0,1,2,4],[0,1,2,4]),H)
assert K.rank()==4 and eta==Q(59,89344)
assert alpha==(22327+177*I)/22336 and simp(beta+1-I+I*alpha)==0
obstruction=simp(s.im(alpha.conjugate()*beta))
assert obstruction==Q(5907,714752)
print("F18: ranks",G.rank(),K.rank(),"residual",eta,"obstruction",obstruction)
print("Projection coefficients",alpha,beta,gamma)

# Verify the weighted real geometry on the quaternion basis.
a,b,c=S(131)/12,S(3)/12,S(10)/12
k=b/a
rho=(one+k*Z)/2
T=D(S(rho[0,0]),S(rho[1,1]))
basis=[one,-I*Z,I*X,I*Y]
Qgram=gram([q*T for q in basis])
same(Qgram.applyfunc(s.re),s.eye(4))
skew=Qgram.applyfunc(s.im)/k
same(skew.T,-skew)
same(skew*skew,-s.eye(4))
U=[a*basis[0]+i*b*basis[1]+j*c*basis[2] for i,j in signs]
for q in U:
    same(q.H*q,one)
same(gram([q*T for q in U]),G)
# Rank-matched, residual-matched positive control.
t=S(eta/(1-k*k))
V=S(1-t*t)*U[3]+t*basis[3]
same(V.H*V,one)
frames=[q*T for q in U+[V]]
for f in frames:
    same(f.H*f,rho)
L=gram(frames)
assert L.rank()==4
control_proj=(G[:3,:3].inv()*L[:3,4]).applyfunc(simp)
assert simp(1-(L[4,:3]*control_proj)[0]-eta)==0
control_uvw=(M.hstack(u,v,w).inv()*F[:,:3]*control_proj).applyfunc(simp)
assert simp(s.im(control_uvw[0].conjugate()*control_uvw[1]))==0
assert simp(c**2*s.im(control_uvw[2])**2-k**2*t**2)==0
assert K!=L
print("Two-direction hiding: four original flags PASS")
print("Control fifth: rank 4, residual",eta,"same four flags, receiver blind PASS")

# Counterexample with both factors fully occupied for every flag.
T=D(S(3)/2,Q(1,2))
P=T*T
U=[one,(one+I*Z)/S(2),(one+I*X)/S(2),(one+I*X+I*Z)/S(3),(one+3*I*Y)/S(10)]
fixed=[q*T for q in U]
z=(7+4*I*S(11))/15
assert sq(z)==1
last=M([[2*S(3),3*(3*z-1)],[-3*S(3)*(1+z),2]])/(4*S(10))
changed=fixed[:4]+[last]
L=gram(fixed)
same(gram(changed),L)
assert L.rank()==4 and L[:4,:4].rank()==3 and all(v!=0 for v in L)
assert L.applyfunc(sq).rank()==5
assert simp(L[0,2]*L[2,4]*L[4,0])==(2+3*I)/40
for group,expect in ((fixed,1),(changed,2)):
    for side in ['E','R']:
        data=partial(group,side)
        for state in data:
            assert simp(s.trace(state))==1 and simp(state.det())==Q(3,16)
        assert span_rank(data)==(expect if side=='R' else 4)
diff=partial(changed,'R')[-1]-P
assert simp(diff.det())==-Q(9,100) and simp(s.trace(diff))==0
print("Separate saturated control: same full Gram and spectra, R spans 1 and 2, trace distance 3/10")

# Two-sided hiding. Split the leading amplitude of each original flag.
def split(z,k):
    return M([(z[0]+k)/S(2),(z[0]-k)/S(2),z[1],z[2]])
extra=I*S(eta)*proj[0]/S(A-eta)
diags=[D(*split(F[:,j],0)) for j in range(4)]+[D(*split(proj,extra))]
same(gram(diags),K)
for side in ['E','R']:
    for m in partial(diags,side):
        same(m,D(A/2,A/2,B,C))
assert all(m.rank()==4 for m in diags)
assert span_rank(partial(diags,'E'))==span_rank(partial(diags,'R'))==1
# A wrong relative phase leaves the Gram intact yet changes the marginals.
wrong=diags[:4]+[D(*split(proj,-I*extra))]
same(gram(wrong),K)
assert span_rank(partial(wrong,'E'))==span_rank(partial(wrong,'R'))==2
print("Same F18 Gram, 4 x 4 full local supports, both sides blind PASS")
print("Same Gram, different residual phase, both sides distinguish PASS")

# Pinned previous proof (supplies the 3-direction upper bound).
prevfile=Path(__file__).with_name("upper.py")
data=prevfile.read_bytes()
assert hashlib.sha256(data).hexdigest()=="71c2ed105752f4e522b718e92f74ba8e2465a56c3ace16c796435396df96125c"
old=runpy.run_path(str(prevfile))
same(K,old["K"])
print("Upper witness from Q02-LOOP-E matches all 25 entries")
print("PASS")
