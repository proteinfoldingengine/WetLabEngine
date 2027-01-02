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
YIX=F.op(2,0,1);rawread=np.concatenate([M.ONE,M.PAIR]);coords=np.concatenate([rawread,obs])
labels=[]
for o0 in coords:
 labels.append(next(''.join('IXYZ'[k] for k in pp) for pp in itertools.product(range(4),repeat=3) if np.linalg.norm(o0-F.op(*pp))<1e-12))
def val(z,ops):return M.moments(z,ops)
def fullcoords(z):return np.r_[z.real.flatten(),z.imag.flatten()]
def exactfaces(v,points):
 best=None
 for n in range(1,len(points)+1):
  for ids in itertools.combinations(range(len(points)),n):
   ps=points[list(ids)]
   if n==1:w=np.ones(1)
   else:
    c=np.linalg.lstsq((ps[1:]-ps[0]).T,v-ps[0],rcond=1e-12)[0];w=np.r_[1-c.sum(),c]
   if min(w)<-1e-11:continue
   z=w@ps;err=float(np.linalg.norm(v-z))
   if best is None or err<best[0]:
    q=np.zeros(len(points));q[list(ids)]=w;best=(err,z,q)
 err,z,q=best;w=(v-z)/err if err>1e-12 else np.zeros(len(v))
 return dict(distance=err,nearest_weights=q.tolist(),verified_separating_gap=float(w@v-max(points@w)),score=w.tolist())
def lp_sep(v,points):
 # Maximize margin over |w_j|<=1; explicitly check dual-direction inequality on every vertex.
 X=v[None,:]-points
 r=linprog(np.r_[np.zeros(len(v)),-1],A_ub=np.column_stack([-X,np.ones(len(points))]),b_ub=np.zeros(len(points)),bounds=[(-1,1)]*len(v)+[(None,None)],method='highs')
 assert r.success
 w=r.x[:-1];m=float(min(X@w))
 return dict(margin=m,reported_objective=float(r.x[-1]),unit_norm_margin=m/float(np.linalg.norm(w)) if np.linalg.norm(w)>0 else 0,score=w.tolist(),active_vertex=int(np.argmin(X@w)))
references=[];allj=[];allids=[];matched=[]
for idx in a['EXPECTED']:
 rho=cand(idx);old4=moments(rho);gap=float(np.max(abs(old4-target)))
 js=np.array([Ad(j,rho) for j in J])
 allj.extend(js);allids.extend([(idx,j) for j in range(4)])
 if gap<1e-12:matched.append((idx,js))
 entry=dict(index=idx,old_four=old4.tolist(),old_four_gap=gap,reference_geometry=geometry(rho),reference_min_sv=float(min(np.linalg.svd(c,compute_uv=False)[-1] for c in cov(rho))),reference_yix=expectation(rho,YIX) if 'expectation' in globals() else float(np.trace(rho@YIX).real),raw_retained=val(rho,rawread).tolist(),settings=[])
 for lam in s['LAMBDAS']:
  for depth in s['DEPTHS']:
   u=s['STRENGTH']*depth;st=s['channel'](lam,u,rho)
   entry['settings'].append(dict(lambda_=lam,depth=depth,u=u,yix=float(np.trace(st@YIX).real),geometry=geometry(st),minimum_density=float(np.linalg.eigvalsh(st).min()),old_four_change=float(np.max(abs(moments(st)-old4)))))
 references.append(entry)
assert len(matched)>=1
allj=np.array(allj);allread=np.array([val(z,coords) for z in allj])
states=[dict(kind='coherent',theta=v[0],phi=v[1],rho=Ad(V['unitary'](Q,v[0])@V['unitary'](P,v[1]),seed)) for v in prev['all_passing']]
q=np.array([.503,.08,0,.417]);classical=np.einsum('i,ijk->jk',q,np.array([Ad(j,seed) for j in J]));states.append(dict(kind='classical',rho=classical))
rows=[]
for case in states:
 rho=case.pop('rho');v=val(rho,rawread);w=val(rho,coords);b=fullcoords(rho)
 result=dict(**case,yix=float(np.trace(rho@YIX).real),target_raw=v.tolist(),target_four=moments(rho).tolist(),matched_ancestors=[],enlarged_raw_plus_four=lp_sep(w,allread))
 for idx,js in matched:
  rr=np.array([val(x,rawread) for x in js]);ff=np.array([fullcoords(x) for x in js])
  low=rr.min(axis=0);hi=rr.max(axis=0);gap=np.maximum(v-hi,low-v)
  ss=[dict(label=labels[k],target=float(v[k]),minimum=float(low[k]),maximum=float(hi[k]),gap=float(gap[k])) for k in np.flatnonzero(gap>1e-12)]
  result['matched_ancestors'].append(dict(index=idx,retained_hull=exactfaces(v,rr),full_state_hull=exactfaces(b,ff),single_read_separators=ss,ancestor_yix_bounds=[float(min(np.trace(z@YIX).real for z in js)),float(max(np.trace(z@YIX).real for z in js))]))
 rows.append(result)
# Supplemental direct-source diagnostic: remove entire stationary/re-entry preparation for the
# coherent origin discriminator itself; same old W angles, no new choice.
direct=[]
for idx in a['EXPECTED']:
 raw=cand(idx);js=np.array([Ad(j,raw) for j in J]);readjs=np.array([val(z,rawread) for z in js])
 for vv in prev['all_passing']:
  theta,phi=vv[:2];W=V['unitary'](Q,theta)@V['unitary'](P,phi);st=Ad(W,raw)
  cc=cov(st);dom=s['polar_domain'](st);mr=float(np.max(abs(moments(st)-moments(raw))))
  yy=float(np.trace(st@YIX).real);bound=max(abs(np.trace(z@YIX).real) for z in js)
  vv2=val(st,rawread);hull=exactfaces(vv2,readjs)
  direct.append(dict(index=idx,theta=theta,phi=phi,proper=dom['valid'],old_domain=bool(dom['valid'] and min(np.linalg.svd(c,compute_uv=False)[-1] for c in cc)>=.015),minimum_singular_values=[float(np.linalg.svd(c,compute_uv=False)[-1]) for c in cc],yix=yy,raw_yix_bound=float(bound),yix_gap=float(abs(yy)-bound),four_error=mr,raw_hull_distance=hull['distance'],raw_hull_margin=hull['verified_separating_gap'],minimum_density=float(np.linalg.eigvalsh(st).min()),hidden_memory_max=float(max(abs(np.trace(st@h).real) for h in M.HIDDEN))))
# Same original channel's CP-subchannel identity in §182 is state-independent.
# Evaluate directly on the original case66 raw state: no stationary projection or re-entry.
direct_branch=[]
raw=cand(66)
for vv in prev['all_passing']:
 theta,phi=vv[:2];W=V['unitary'](Q,theta)@V['unitary'](P,phi);st=Ad(W,raw)
 c=np.array([np.trace(j.conj().T@W)/8 for j in J])
 assert np.linalg.norm(W-np.einsum('i,ijk->jk',c,J))<1e-12
 for lam in s['LAMBDAS']:
  for dep in s['DEPTHS']:
   u=s['STRENGTH']*dep;w=s['weights'](lam,u);support=bool(np.all(abs(c[w<1e-14])<1e-12))
   pm=float(1/np.sum(abs(c[w>1e-14])**2/w[w>1e-14])) if support else 0.
   rem=s['channel'](lam,u,raw)-pm*st
   cholow=float(np.linalg.eigvalsh(np.diag(w)-pm*np.outer(c,c.conj())).min())
   assert cholow>=-1e-12 and np.linalg.eigvalsh(rem).min()>-1e-12
   row=dict(theta=theta,phi=phi,lambda_=lam,depth=dep,u=u,pmax=pm,min_remainder_choi=cholow,remainder_trace=float(np.trace(rem).real),remainder_density_min=float(np.linalg.eigvalsh(rem).min()),target_geometry=geometry(st),target_input_old_domain=bool(s['polar_domain'](st)['valid'] and min(np.linalg.svd(x,compute_uv=False)[-1] for x in cov(st))>=.015))
   direct_branch.append(row)
print(json.dumps(dict(direct_branch=direct_branch,direct_source=direct,source_blobs=HASHES,refs=references,matched_indices=[i for i,_ in matched],all_vertex_indices=allids,raw_labels=labels,all_read_vertices=allread.tolist(),rows=rows),sort_keys=True))
