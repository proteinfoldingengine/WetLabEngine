"""§180: conditional gauge geometry strength in original state.
Original functions extracted via AST, without executing unrelated gates.
"""
import ast, itertools, hashlib, json, pathlib, types
import numpy as np
import sys
ROOT=pathlib.Path(__file__).parent
SOURCE=ROOT/'source'
HASHES={"source-component-interference/gate.py":"7efaa4a04579f7f568e417d211d9ec83be83f5cf","independent_hidden_fixture.py":"9a1580fe431a202caecb817545aae0cf894a51e4","asymmetric-heldout-ensemble/gate.py":"21801ef517a4755e6ac0c72899c06d3a16ed1e45","hamiltonian-null-classification/gate.py":"60be7f3046f146c1bf81edb0172c15ecb8c080d4","active-baseline-null/gate.py":"f1e8e5eab4e776dd81f10660174dc744d2604430","affine-open-null/gate.py":"1170638c632dc76e48b0f100ec066d4fce4c0581","two-body-unitary-source/gate.py":"1922f998cf5d4da3c277bacba7fe43f686269ebe","memory-enriched-null/gate.py":"0251091750dfd46d0214fe3b7ddf0e0a621043d6","atlas-descent-composition/gate.py":"01639bb958def3ec2e84579dcb4bc540bb8b1c84"}
for p,sha in HASHES.items():
    b=(SOURCE/p).read_bytes()
    assert hashlib.sha1(('blob %d\0'%len(b)).encode()+b).hexdigest()==sha
sys.path.insert(0,str(SOURCE))
import independent_hidden_fixture as F

def tree(p):return ast.parse((SOURCE/p).read_text())
def selected(p,ns,functions=(),assign=(),extra=None):
    nodes=[]
    for n in tree(p).body:
        if (isinstance(n,ast.FunctionDef) and n.name in functions) or (isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id in assign for t in n.targets)) or (extra and extra(n)):
            nodes.append(n)
    exec(compile(ast.Module(body=nodes,type_ignores=[]),str(SOURCE/p),'exec'),ns)
    return ns

a=selected('atlas-descent-composition/gate.py',dict(np=np,itertools=itertools,V64=types.SimpleNamespace(ASYM=types.SimpleNamespace(F=F))),assign=['EXPECTED','EDGES','LABELS','HIDDEN'])
# Original M.ONE, M.PAIR declarations and loops, with archived ordering.
t=tree('memory-enriched-null/gate.py')
i=next(i for i,n in enumerate(t.body) if isinstance(n,ast.Assign) and any(isinstance(x,ast.Name) and x.id=='ONE' for x in n.targets))
j=next(i for i,n in enumerate(t.body[i:],i) if isinstance(n,ast.Assign) and any(isinstance(x,ast.Tuple) and [y.id for y in x.elts]==['ONE','PAIR'] for x in n.targets))
m=dict(np=np,F=F,EDGES=a['EDGES'],HIDDEN=a['HIDDEN'])
exec(compile(ast.Module(body=t.body[i:j+1],type_ignores=[]),'retained_observables','exec'),m)
selected('memory-enriched-null/gate.py',m,functions=['moments','correlations','polar','polar_derivative'])
M=types.SimpleNamespace(**m)
v73=selected('two-body-unitary-source/gate.py',dict(np=np),functions=['skew_coords'])
v74=selected('hamiltonian-null-classification/gate.py',dict(np=np,M=M,V73=types.SimpleNamespace(**v73)),functions=['geometry_from_retained'])
v75=selected('affine-open-null/gate.py',dict(np=np,M=M,V74=types.SimpleNamespace(**v74)),assign=['OBS','G'])
v77=selected('active-baseline-null/gate.py',dict(np=np,V75=types.SimpleNamespace(**v75)),functions=['extract'])
s=selected('source-component-interference/gate.py',dict(np=np,M=M,V75=types.SimpleNamespace(**v75),V78=types.SimpleNamespace(V77=types.SimpleNamespace(**v77))),functions=['weights','channel','retained_factor','cross','retained','extract','polar_domain'],assign=['PP','QQ','AP','AM','UNITARIES','LAMBDAS','DEPTHS','STRENGTH','THRESHOLDS'])
cand=selected('asymmetric-heldout-ensemble/gate.py',dict(np=np,F=F),functions=['candidate'],assign=['SEED','EDGES'])['candidate']
channel=s['channel'];extract=s['extract'];hidden=np.array(a['HIDDEN'])
act=np.where(np.linalg.norm(s['retained'](np.array([s['cross'](h) for h in hidden])),axis=0)>1e-10)[0]
null=np.array([k for k in range(27) if k not in act])
assert len(act)==12 and len(null)==15
def spectrum(x):
    vals=np.linalg.svd(x,compute_uv=False)
    return dict(singular_values=vals.tolist(),ranks=([0]*3 if vals[0]<1e-12 else [int(sum(vals>r*vals[0])) for r in s['THRESHOLDS']]))
def rank(x):return spectrum(x)['ranks']
def rot(rho): return np.array([M.polar(c)[0] for c in M.correlations(rho)])
def skew_coords(x): return np.array([(x[0,1]-x[1,0]),(x[0,2]-x[2,0]),(x[1,2]-x[2,1])])/np.sqrt(2)
def geom_independent(center,ys):
    # independent direct assembly of skew equations from original correlation function
    O=rot(center);c0=np.array(M.correlations(center));q=[]
    for y in ys:
        # hidden tangents retain zero one-body moments, making delta C exactly affine
        dc=(np.array(M.correlations(center+y))-np.array(M.correlations(center-y)))/2
        q.append(np.concatenate([skew_coords(o.T@d-d.T@o) for o,d in zip(O,dc)]))
    return np.array(q).T


# Edge cycles: (1,2) local site1 rows, (2,0) local site0 columns.
PREF={1:[(0,1),(0,2),(0,3),(2,3),(2,2)],
      2:[(1,0),(2,0),(3,0),(3,1),(1,1)]}
def ops(e):return np.array([[F.op(*ab,c) for c in range(1,4)] for ab in PREF[e]])
def centered_object(z,e):
    pref=PREF[e];ab=M.moments(z,np.array([F.op(*p,0) for p in pref]))
    m=M.moments(z,np.array([F.op(0,0,c) for c in range(1,4)]))
    raw=np.array([M.moments(z,p) for p in ops(e)])
    return raw-np.outer(ab,m)
def closed(e,lam,u):
    aa=np.exp(-u)*np.cosh(lam*u);bb=np.exp(-u)*np.sinh(lam*u)
    if e==1:return np.array([[1,0,0,0,0],[0,aa,0,bb,0],[0,0,aa,0,-bb]])
    return np.array([[aa,0,0,bb,0],[0,np.exp(-2*u),0,0,0],[0,0,aa,0,bb]])
def project(e,lam,u):
    # original channel applied to existing Pauli operators; trace normalized projection
    ob=ops(e);x=np.array([[np.trace(channel(lam,u,p)@q).real/8 for q in ob[:,0]] for p in ob[:3,0]])
    return x
def construct(e,B,x):
    C=B@x.reshape(5,3)
    return C if e==1 else C.T
def homog(e,B,O):
    return np.array([skew_coords(O.T@C-C.T@O) for C in [construct(e,B,v) for v in np.eye(15)]]).T
def perturb(z,e,delta):return z+np.einsum('ij,ijab->ab',delta.reshape(5,3),ops(e))/8
def positive(z):return float(np.linalg.eigvalsh(z).min())
def rankdata(A):
    sv=np.linalg.svd(A,compute_uv=False)
    return dict(singular_values=sv.tolist(),ranks=[int(np.sum(sv>t*sv[0])) for t in s['THRESHOLDS']])

# All 64 Pauli operators and original-channel matrix, with analytic fixed projections.
P=s['PP'];Q=s['QQ'];Uplus=s['AP'];Uminus=s['AM']
full=np.array([F.op(*v)/np.sqrt(8) for v in itertools.product(range(4),repeat=3)])
def Ad(U,X):return U@X@U.conj().T
def fixed(lam,X):
    if lam==1:return (X+Ad(Uplus,X))/2
    if lam==-1:return (X+Ad(Uminus,X))/2
    return (X+Ad(P,X)+Ad(Q,X)+Ad(P,Ad(Q,X)))/4
def matrix(fn):
    return np.einsum('aij,bji->ab',full,np.array([fn(z) for z in full])).real




from scipy.optimize import root
B=F.op(0,1,0)
obs=np.array([F.op(0,1,c) for c in range(4)])
V=selected('two-body-unitary-source/gate.py',dict(np=np,itertools=itertools),functions=['unitary','channel'],assign=['SOURCE_LABELS'])
labels=[p for w in [1,2] for p in V['SOURCE_LABELS'][w] if p[2]==0 and p[1] in [2,3]]
assert len(labels)==8
ps=np.array([F.op(*p) for p in labels])
def moments(z):return np.einsum('aij,ji->a',obs,z).real
def cov(z):return np.array(M.correlations(z))
def compose(angles):
    W=np.eye(8,dtype=complex)
    for p,t in zip(ps,angles):
        W=V['unitary'](p,t)@W
    return W
def apply(z,angles):return V['channel'](compose(angles),z)
def deltaC(z,h):
    m=M.moments(z,M.ONE).reshape(3,3);dm=M.moments(h,M.ONE).reshape(3,3);d=M.moments(h,M.PAIR).reshape(3,3,3)
    return np.array([d[e]-np.outer(dm[i],m[j])-np.outer(m[i],dm[j]) for e,(i,j) in enumerate(M.EDGES)])


old=json.load(open(ROOT/'PREVIOUS.json'))
assert hashlib.sha256((ROOT/'PREVIOUS.json').read_bytes()).hexdigest()=='a47f9248012e4936e7aeae0c09ef55ca5897720d138a23bd6260b8d588968ab7'
glabels=[(i,k,0) for i in [1,2,3] for k in [0,1]]
assert all(p in V['SOURCE_LABELS'][sum(v!=0 for v in p)] for p in glabels)
strength=1e-3
grid=[-strength,strength,-np.pi/4,np.pi/4,-np.pi/2,np.pi/2,-np.pi,np.pi]
Aops=np.array([F.op(i,0,0) for i in [1,2,3]])
Cops=np.array([F.op(0,0,i) for i in [1,2,3]])
def T(z,b):
    Pi=(np.eye(8)+b*B)/2
    c=M.moments(z,Cops)
    return np.array([[np.trace(Pi@aa@cc@z).real for cc in Cops] for aa in Aops])-np.outer(M.moments(z,np.array([Pi@aa for aa in Aops])),c)
def Raxis(i,theta):
    a=np.eye(3)[i-1]
    K=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]])
    return np.eye(3)+np.sin(theta)*K+(1-np.cos(theta))*K@K
def stats(z):
    d=s['polar_domain'](z);return dict(valid=d['valid'],edges=d['edges'],determinants=[float(np.linalg.det(c)) for c in cov(z)])


assert hashlib.sha256((ROOT/'PASSING181.json').read_bytes()).hexdigest()=='be70efc8428c66345b7b28218e87d57c94bcae5fe07e7081f7d6500ae8b226c0'
prev=json.load(open(ROOT/'PASSING181.json'))['passed_coherent'][0]
source=next(x for x in old['cases'] if x['index']==prev['index'] and x['lambda_']==prev['lambda_'])
seed_pulse=next(x for x in source['finite'] if x['alpha']==prev['seed_alpha'] and x['accepted'])
initial=fixed(prev['lambda_'],cand(prev['index']))
seed=apply(initial,np.array(seed_pulse['angles']));target=moments(initial)
J=np.array(s['UNITARIES'])
assert np.max(abs(np.einsum('aij,bji->ab',J.conj().transpose(0,2,1),J)/8-np.eye(4)))<1e-12
def pairz(x):return [[float(v.real),float(v.imag)] for v in x]
def geometry(z):return dict(valid=s['polar_domain'](z)['valid'],minimum_singular_values=[float(np.linalg.svd(c,compute_uv=False)[-1]) for c in cov(z)],determinants=[float(np.linalg.det(c)) for c in cov(z)],moment_error=float(np.max(abs(moments(z)-target))))
# Choi basis formed by normalized orthogonal vectorizations of the four original Kraus operators.
def normalized_choi(ks):
    vs=np.array([k.flatten(order='F')/np.sqrt(8) for k in ks])
    return np.einsum('ai,aj->ij',vs,vs.conj())

jumps=np.array([Ad(j,seed) for j in J]);cs=np.array([cov(z) for z in jumps])
# A, D, Y coefficients, actual C20 matrices (not transposed).
basis=np.array([(cs[0,2]-cs[3,2])/2,(cs[1,2]-cs[2,2])/2,(cs[0,2]+cs[3,2])/2])
assert np.max(abs((cs[1,2]+cs[2,2])/2+basis[2]))<1e-12
for j,v in enumerate([[1,0,1],[0,1,-1],[0,-1,-1],[-1,0,1]]):
 assert np.linalg.norm(cs[j,2]-np.einsum('a,aij->ij',v,basis))<1e-12
Mmap=basis.reshape(3,9).T
mnorm=float(np.linalg.svd(Mmap,compute_uv=False)[0])
def skew(c):return np.array([c[0,1]-c[1,0],c[0,2]-c[2,0],c[1,2]-c[2,1]])/np.sqrt(2)
def simplex_closest(points):
 best=None
 for n in range(1,5):
  for ids in itertools.combinations(range(4),n):
   a=points[list(ids)]
   if n==1:q=np.ones(1)
   else:
    coef=np.linalg.lstsq((a[1:]-a[0]).T,-a[0],rcond=1e-12)[0];q=np.r_[1-coef.sum(),coef]
   if min(q)<-1e-11:continue
   rr=q@a;dist=float(np.linalg.norm(rr))
   if best is None or dist<best[0]:
    qq=np.zeros(4);qq[list(ids)]=q;best=(dist,qq,rr)
 w=best[2]/best[0] if best[0]>1e-12 else np.zeros(points.shape[1]);margin=float(min(points@w));return dict(distance=best[0],q=best[1].tolist(),residual=best[2].tolist(),separating_score=w.tolist(),certified_margin=margin)
def analyse(st):
 C=cov(st);O=np.array([M.polar(c)[0] for c in C])
 K=np.stack([skew(O[2].T@v) for v in basis],axis=1)
 vals=np.linalg.svd(K,compute_uv=False)
 cols=np.array([np.concatenate([skew(O[e].T@c[e]) for e in [1,2]]) for c in cs])
 edge_max=float(max(np.linalg.norm(c[e],2) for c in cs for e in (1,2)))
 hull=simplex_closest(cols)
 return dict(two_edge_orientation_distance_lower=max(0.,hull['certified_margin'])/edge_max,edge_max_operator_norm=edge_max,geometry=geometry(st),orientations=O.tolist(),C20_singular_values=np.linalg.svd(C[2],compute_uv=False).tolist(),skew_matrix=K.tolist(),skew_singular_values=vals.tolist(),rank=int(sum(vals>1e-12)),distance_lower=float(vals[-1]/mnorm),proper_skew_residual_lower=float(np.sqrt(3)*1e-4*vals[-1]/mnorm),two_edge_simplex= simplex_closest(cols),old4= moments(st).tolist(),self_polar_symmetry=float(np.max([np.linalg.norm(skew(o.T@c)) for o,c in zip(O,C)])))
rows=[]
for row in prev['all_passing']:
 theta,phi=row[:2];W=V['unitary'](Q,theta)@V['unitary'](P,phi);st=Ad(W,seed)
 x=analyse(st);x.update(theta=theta,phi=phi);rows.append(x)
q=np.array([.503,.08,0,.417]);control=np.einsum('i,ijk->jk',q,jumps);ctl=analyse(control)
v=q@np.array([[1,0,1],[0,1,-1],[0,-1,-1],[-1,0,1]])
assert np.linalg.norm(np.array(ctl['skew_matrix'])@v)<1e-12
# Independent affine closure on 500 uniform simplex samples, only spectator edges.
rng=np.random.default_rng(185);err=0.
for q0 in rng.dirichlet(np.ones(4),500):
 zz=np.einsum('i,ijk->jk',q0,jumps);pred=np.einsum('i,ieab->eab',q0,cs)
 err=max(err,float(np.max(abs(pred[1:]-cov(zz)[1:]))))
assert err<1e-12
print(json.dumps(dict(source_blobs=HASHES,prior_seed_sha256=hashlib.sha256((ROOT/'PREVIOUS.json').read_bytes()).hexdigest(),prior_passing_sha256=hashlib.sha256((ROOT/'PASSING181.json').read_bytes()).hexdigest(),C20_basis=basis.tolist(),map_norm=mnorm,control_weights=q.tolist(),control=ctl,affine_control_error=err,rows=rows),sort_keys=True,indent=2))
