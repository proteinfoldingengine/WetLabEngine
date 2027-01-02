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

from scipy.optimize import linprog
idxs=list(a['EXPECTED']);refs=np.array([cand(i) for i in idxs]);bvals=np.array([moments(z) for z in refs])
read=np.concatenate([M.ONE,M.PAIR])
assert any(np.linalg.norm(o-P)<1e-12 for o in read) and any(np.linalg.norm(o-Q)<1e-12 for o in read)
def expval(z,o):return float(np.trace(z@o).real)
def pq(z):return np.array([expval(z,P),expval(z,Q)])
def infer(z,ref):
 p,q=pq(z);r,t=pq(ref)
 aa=(p-q)/(r-t);bb=(p+q)/(r+t)
 uu=-np.log(aa*bb)/2.;ll=None if abs(uu)<1e-12 else float((np.log(bb)-np.log(aa))/(2*uu))
 return dict(a=float(aa),b=float(bb),u=float(uu),lambda_=ll)
pairs=[]
for i,j in itertools.combinations(range(12),2):
 d=bvals[i]-bvals[j];pairs.append(dict(index1=idxs[i],index2=idxs[j],l2=float(np.linalg.norm(d)),linf=float(np.max(abs(d)))))
rows=[];controls=[];ambiguities=[]
# All 12 original refs. Independently recover its address from four unchanged values.
for idx,rho in zip(idxs,refs):
 p0,q0=pq(rho);rr=dict(index=idx,reference_pq=[p0,q0],denominators=[float(p0-q0),float(p0+q0)],settings=[])
 # Mixture ambiguity: someone supplied ensemble of other archival refs, only test B-read.
 j=idxs.index(idx);ids=[k for k in range(12) if k!=j];V0=bvals[ids].T
 lp=linprog(np.zeros(len(ids)),A_eq=np.vstack([np.ones(len(ids)),V0]),b_eq=np.r_[1,bvals[j]],bounds=[(0,None)]*len(ids),method='highs')
 # Direct-separation certificate when the restricted B tuple is an extreme archive point.
 diff=bvals[j][None,:]-bvals[ids]
 cert=linprog(np.r_[np.zeros(4),-1.],A_ub=np.column_stack([-diff,np.ones(len(ids))]),b_ub=np.zeros(len(ids)),bounds=[(-1,1)]*4+[(None,None)],method='highs')
 assert cert.success
 sep=float(min(diff@cert.x[:4]))
 rr['reference_mixture_certificate']=dict(score=cert.x[:4].tolist(),margin=sep)
 rr['reference_mixture_ambiguity']=dict(feasible=bool(lp.success),weights=None if not lp.success else lp.x.tolist(),indices=[idxs[k] for k in ids],residual=None if not lp.success else float(np.max(abs(V0@lp.x-bvals[j]))))
 for lam in s['LAMBDAS']:
  for depth in [0]+s['DEPTHS']:
   u=s['STRENGTH']*depth
   st=s['channel'](lam,u,rho);b0=moments(st)
   near=int(np.argmin(np.linalg.norm(bvals-b0,axis=1)));assert idxs[near]==idx
   x=infer(st,refs[near]);aa=np.exp(-(1+lam)*u);bb=np.exp(-(1-lam)*u)
   assert abs(x['a']-aa)<1e-11 and abs(x['b']-bb)<1e-11
   rr['settings'].append(dict(lambda_=lam,depth=depth,u=u,inferred=x,ref_identity=idxs[near],four_error=float(np.max(abs(b0-bvals[near]))),factor_error=float(max(abs(x['a']-aa),abs(x['b']-bb))),u_error=float(abs(x['u']-u)),lambda_error=None if depth==0 else float(abs(x['lambda_']-lam)),output_geometry=s['polar_domain'](st)['valid']))
 # Exact same aggregate source as 0.8, lambda=.5, but two different declared paths
 seq=[(.5,.4),(.5,.4)];seq2=[(0.,.4),(1.,.4)]
 st=s['channel'](.5,.8,rho)
 a1=s['channel'](seq[1][0],seq[1][1],s['channel'](*seq[0],rho))
 a2=s['channel'](seq2[1][0],seq2[1][1],s['channel'](*seq2[0],rho))
 # The intermediate sources differ; indistinguishable same final full density.
 m1=s['channel'](*seq[0],rho);m2=s['channel'](*seq2[0],rho)
 ambiguities.append(dict(index=idx,seq1=seq,seq2=seq2,single=[.5,.8],difference1=float(np.linalg.norm(a1-st)),difference2=float(np.linalg.norm(a2-st)),intermediate_difference=float(np.linalg.norm(m1-m2)),intermediate1_min_density=float(np.linalg.eigvalsh(m1).min()),intermediate2_min_density=float(np.linalg.eigvalsh(m2).min()),intermediate1_min_edge_sv=float(min(np.linalg.svd(c,compute_uv=False)[-1] for c in cov(m1))),intermediate2_min_edge_sv=float(min(np.linalg.svd(c,compute_uv=False)[-1] for c in cov(m2))),inferred_with_original_ref=infer(st,rho),inferred_with_intermediate1_ref=infer(st,m1),inferred_with_intermediate2_ref=infer(st,m2)))
 for lam in [-1,1]:
  fixedrho=fixed(lam,rho);st=s['channel'](lam,.8,fixedrho)
  controls.append(dict(index=idx,lambda_=lam,denominators=[float(v) for v in [pq(fixedrho)[0]-pq(fixedrho)[1],sum(pq(fixedrho))]],state_difference=float(np.linalg.norm(st-fixedrho)),four_difference=float(np.max(abs(moments(st)-moments(fixedrho)))),raw_reference_domain_pass=bool(min(np.linalg.svd(c,compute_uv=False)[-1] for c in cov(rho))>=.015)))
 rows.append(rr)
print(json.dumps(dict(sources=HASHES,pairs=pairs,rows=rows,settled_controls=controls,history_ambiguities=ambiguities),sort_keys=True))
