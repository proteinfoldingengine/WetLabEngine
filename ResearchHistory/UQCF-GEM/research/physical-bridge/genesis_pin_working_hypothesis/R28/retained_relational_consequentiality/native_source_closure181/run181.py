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

gauge=[np.eye(8),P,Q,1j*P@Q]
# The successful §180 rotation uses an operator orthogonal to this entire algebra.
ZB=F.op(3,1,0)
assert np.linalg.norm(P@Q+Q@P)<1e-12
assert all(abs(np.trace(g.conj().T@ZB))<1e-12 for g in gauge)
J=s['UNITARIES']
assert all(np.linalg.norm(u@B-B@u)<1e-12 for u in J)
closure=[]
for a in J:
 row=[]
 for b in J:
  overlaps=[abs(np.trace(c.conj().T@a@b)/8) for c in J]
  j=int(np.argmax(overlaps));assert overlaps[j]>1-1e-12
  row.append(j)
 closure.append(row)
def report(st,target):
    d=stats(st)
    d['moment_error']=float(np.max(abs(moments(st)-target)))
    return d
def center(z,a):
    return np.array([np.trace(a@c@z).real for c in Cops])-np.trace(a@z).real*M.moments(z,Cops)
def source_formula(z,a,b):
    # a=e^{-(1+lambda)u}, b=e^{-(1-lambda)u}; original weights have AP probability controlled by a.
    # Verify through direct original conjugations below.
    A=(a+b)/2;D=(b-a)/2
    return np.array([A*center(z,F.op(1,0,0))+D*center(z,F.op(3,1,0)),a*b*center(z,F.op(2,0,0)),A*center(z,F.op(3,0,0))+D*center(z,F.op(1,1,0))])
grid=np.array([0,.01,.05,.1,.25,.5,.75,.9,.99,1])
anglegrid=np.linspace(-np.pi,np.pi,17)
rows=[]
for oldrow in old['cases']:
 idx=oldrow['index'];lam=oldrow['lambda_'];initial=fixed(lam,cand(idx));target=moments(initial)
 seeds=[(0,initial,[])]
 if idx==66:
  seeds += [(p['alpha'],apply(initial,np.array(p['angles'])),p['angles']) for p in oldrow['finite'] if p['accepted']]
 for alpha,z,seq in seeds:
  ybound=float(np.linalg.norm(center(z,F.op(2,0,0))))
  out=dict(index=idx,lambda_=lam,seed_alpha=alpha,seed_angles=seq,y_row_bound=ybound,word=[],channel_grid=[],coherent_grid=[])
  for j,U in enumerate(J):
   st=Ad(U,z);d=report(st,target)
   assert d['edges'][2]['singular_values'][-1]<=ybound+1e-12
   out['word'].append(dict(word=j,geometry=d))
  # Exact entire channel schedule maps: positive factors and continuous limits a=0,b=0.
  Vstates=np.array([Ad(U,z) for U in J])
  for a0 in grid:
   for b0 in grid:
    w=np.array([(1+a0)*(1+b0),(1-a0)*(1+b0),(1+a0)*(1-b0),(1-a0)*(1-b0)])/4
    st=np.einsum('a,aij->ij',w,Vstates)
    predicted=source_formula(z,a0,b0)
    ferr=float(np.max(abs(predicted-cov(st)[2].T)))
    assert ferr<1e-12
    d=report(st,target)
    assert d['edges'][2]['singular_values'][-1]<=a0*b0*ybound+1e-12
    # positive a,b also reproduce inherited channel exactly
    if a0>0 and b0>0 and a0*b0<1:
     u=-np.log(a0*b0)/2; l=(np.log(b0)-np.log(a0))/(2*u)
     assert np.linalg.norm(s['channel'](l,u,z)-st)<1e-12
    out['channel_grid'].append([float(a0),float(b0),d['valid'],d['moment_error'],ferr,d['determinants'],[e['singular_values'] for e in d['edges']]])
  for theta in anglegrid:
   for phi in anglegrid:
    U=V['unitary'](Q,theta)@V['unitary'](P,phi)
    st=Ad(U,z);d=report(st,target)
    # Both sectors transform by R and D R D.
    D=np.diag([-1,-1,1]);R=Raxis(1,theta)@Raxis(3,phi)
    ferr=float(np.max(abs(R@T(z,1)+D@R@D@T(z,-1)-cov(st)[2].T)))
    assert ferr<1e-12
    out['coherent_grid'].append([theta,phi,d['valid'],d['moment_error'],ferr,d['determinants'],[e['singular_values'] for e in d['edges']]])
  rows.append(out)
# Continuous bound on every source-channel sequence for the only seed whose Y row exceeds the cutoff.
# Use the fixed two outside rows to eliminate them by a unit cross-product vector.
special=next(x for x in rows if x['y_row_bound']>1e-4)
assert sum(x['y_row_bound']>1e-4 for x in rows)==1
z=apply(fixed(special['lambda_'],cand(special['index'])),np.array(special['seed_angles']))
x,z0=center(z,F.op(1,0,0)),center(z,F.op(3,0,0))
x1,z1=center(z,F.op(3,1,0)),center(z,F.op(1,1,0))
y=center(z,F.op(2,0,0))
n0=np.cross(x,z0);n1=np.cross(x1,z0)+np.cross(x,z1);n2=np.cross(x1,z1)
# Interval certificate by global coefficient derivative bound for n, dot product and scalar attenuation.
# n(r)=n0+r n1+r²n2, |r|<=1. For each fixed grid point and its radius h, n may move by L*h.
rgrid=np.linspace(-1.,1.,4001);h=1./4000;L=np.linalg.norm(n1)+2*np.linalg.norm(n2)
ng=n0+rgrid[:,None]*n1+rgrid[:,None]**2*n2
den=np.linalg.norm(ng,axis=1)-L*h
# use direct bound; cap by universal norm(y) when n may vanish
att=(1-np.maximum(0,abs(rgrid)-h))/(1+np.maximum(0,abs(rgrid)-h))
num=abs(ng@y)+np.linalg.norm(y)*L*h
bounds=np.minimum(np.linalg.norm(y),num/np.maximum(den,1e-300))*att
special['continuous_source_bound']=dict(n_coefficients=[n0.tolist(),n1.tolist(),n2.tolist()],grid_count=len(rgrid),h=h,L=float(L),minimum_denominator=float(np.min(den)),uniform_upper=float(np.max(bounds)),where=float(rgrid[np.argmax(bounds)]))
print(json.dumps(dict(sources=HASHES,prior_sha256=hashlib.sha256((ROOT/'PREVIOUS.json').read_bytes()).hexdigest(),word_adjoint_closure=closure,rows=rows),sort_keys=True))
