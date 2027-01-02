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

read=np.concatenate([M.ONE,M.PAIR])
hlab=list(itertools.product(range(1,4),repeat=3));hop=np.array([F.op(*v) for v in hlab])
labels=[]
for v in read:
 labels.append(next(''.join('IXYZ'[i] for i in p) for p in itertools.product(range(4),repeat=3) if np.linalg.norm(v-F.op(*p))<1e-12))
pairs=[]
for i,V0 in enumerate(read):
 Vp=J[1].conj().T@V0@J[1];Vm=J[2].conj().T@V0@J[2]
 c=np.array([np.trace(h@Vp).real/8 for h in hop])
 if max(abs(c))>.999999:
  k=int(np.argmax(abs(c)));sgn=int(round(c[k]));H=hop[k]
  assert np.linalg.norm(Vp-sgn*H)<1e-12 and np.linalg.norm(Vm+sgn*H)<1e-12
  assert np.linalg.norm(J[3].conj().T@V0@J[3]+V0)<1e-12
  pairs.append(dict(visible=i,visible_label=labels[i],hidden=k,hidden_label=''.join('IXYZ'[v] for v in hlab[k]),sign=sgn))
assert len(pairs)==12
def check_state(z):
 d=s['polar_domain'](z)
 return dict(min_density=float(np.linalg.eigvalsh(z).min()),maximum_hidden=float(max(abs(M.moments(z,hop)))),minimum_geometry_singular=float(min(e['singular_values'][-1] for e in d['edges'])),later_domain=d['valid'],old_geometry_domain=bool(d['valid'] and min(e['singular_values'][-1] for e in d['edges'])>=.015))
rows=[];ambiguities=[];visible_alt=[]
allzero=0
for idx in a['EXPECTED']:
 rho=cand(idx);r0=M.moments(rho,read);hidden0=M.moments(rho,hop)
 assert max(abs(hidden0))<1e-12
 row=dict(index=idx,reference_hidden_max=float(max(abs(hidden0))),settings=[])
 for lam in s['LAMBDAS']:
  for dep in [0]+s['DEPTHS']:
   u=s['STRENGTH']*dep;v=lam*u;st=s['channel'](lam,u,rho)
   rv=M.moments(st,read);hv=M.moments(st,hop)
   A=np.exp(-u)*np.cosh(v);D=np.exp(-u)*np.sinh(v)
   estimates=[];errs=[]
   for pair in pairs:
    j=pair['visible'];k=pair['hidden'];sign=pair['sign']
    errs.extend([abs(rv[j]-A*r0[j]),abs(hv[k]-sign*D*r0[j])])
    if abs(rv[j])<1e-12:estimates.append(None);allzero+=1
    else:estimates.append(float(np.arctanh(sign*hv[k]/rv[j])))
   row['settings'].append(dict(lambda_=lam,depth=dep,u=u,v=v,estimate=estimates,formula_error=float(max(errs)),max_v_error=float(max([abs(x-v) for x in estimates if x is not None],default=0.)),min_nonzero_visible=float(min(abs(rv[p['visible']]) for p in pairs if abs(rv[p['visible']])>=1e-12))))
   if dep>0 and abs(lam)>0:
    # Project actual opposite-sign channel into the original hidden-free retained affine input class.
    # I/8 + raw coefficients * Pauli/8, all hidden triples zero exactly.
    targetraw=rv
    K=np.array([M.moments(s['channel'](-lam,u,p/8),read) for p in read]).T
    coeff=np.linalg.solve(K,targetraw)
    alt=(np.eye(8)+np.einsum('i,ijk->jk',coeff,read))/8
    sout=s['channel'](-lam,u,alt)
    ac=check_state(alt)
    visible_alt.append(dict(index=idx,lambda_=lam,depth=dep,u=u,original_v=v,alternative_v=-v,minimum_visible_map_sv=float(np.linalg.svd(K,compute_uv=False)[-1]),alternate_input=ac,input_distance=float(np.linalg.norm(alt-rho)),output_raw_error=float(np.max(abs(M.moments(sout,read)-targetraw))),output_B_error=float(np.max(abs(moments(sout)-moments(st)))),B_error=float(np.max(abs(moments(alt)-moments(rho)))),full_output_distance=float(np.linalg.norm(sout-st))))
 rows.append(row)
 # Same complete output from a different hidden-free input and different nonzero final depths with v fixed.
 end=s['channel'](.5,.4,rho);mid=s['channel'](0.,.2,rho);end2=s['channel'](1.,.2,mid)
 ambiguities.append(dict(index=idx,first_reference=check_state(rho),alternative_reference=check_state(mid),output=check_state(end),identical_full_output_error=float(np.linalg.norm(end-end2)),same_B_error=float(np.max(abs(moments(mid)-moments(rho)))),input_difference=float(np.linalg.norm(mid-rho)),first_u=.4,first_v=.2,alternative_u=.2,alternative_v=.2))
print(json.dumps(dict(source_blobs=HASHES,pairs=pairs,rows=rows,zero_pair_count=allzero,complete_output_ambiguities=ambiguities,retained_opposite_v_ambiguities=visible_alt),sort_keys=True))
