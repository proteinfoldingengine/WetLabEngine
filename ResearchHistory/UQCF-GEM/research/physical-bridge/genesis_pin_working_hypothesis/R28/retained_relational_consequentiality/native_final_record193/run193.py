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



J=np.array(s['UNITARIES'])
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

# §192. Measurements below are mathematical moments, not newly installed physical readouts.
ip=labels.index('ZII');iq=labels.index('XXI')
def retained(z):return M.moments(z,read)
def compare(x,y):
  p,q=x[ip],x[iq];pp,qq=y[ip],y[iq]
  a=(pp-qq)/(p-q);b=(pp+qq)/(p+q)
  return a,b
settings=[(0.,0.)]+[(l,s['STRENGTH']*d) for l in s['LAMBDAS'] for d in s['DEPTHS']]

# §193: exact observable-space closure and same-final-read distinct intermediate histories.
def norm(x):return float(np.linalg.norm(x))
R=np.array(read);H=np.array(hop)
basis=np.concatenate([R,H])/np.sqrt(8)
assert norm(np.einsum('aij,bji->ab',basis,basis)-np.eye(63))<1e-12
O=np.array([np.einsum('aij,bji->ab',basis,np.array([Ad(j,p) for p in basis])).real for j in J])
Vspace=np.eye(63)[:36]
orbit=Vspace.copy();ranks=[];svs=[]
for _ in range(4):
 Z=np.vstack([orbit]+[orbit@o for o in O])
 _,sv,vh=np.linalg.svd(Z,full_matrices=False)
 rankv=int(sum(sv>1e-10));ranks.append(rankv);svs.append(sv.tolist())
 orbit=vh[:rankv]
pred=[*range(36),*[36+q['hidden'] for q in pairs]]
proj=np.diag([float(i in pred) for i in range(63)])
obs_err=norm(orbit.T@orbit-proj)
invariance=[norm((np.eye(63)-proj)@o@proj) for o in O]
null_labels=[''.join('IXYZ'[i] for i in hlab[k]) for k in range(27) if 36+k not in pred]
assert ranks==[48]*4 and obs_err<1e-12 and max(invariance)<1e-12
one=[]
for l,u in settings:
 T=np.einsum('aij,bji->ab',basis,np.array([channel(l,u,p) for p in basis])).real
 W=np.vstack([Vspace,Vspace@T])
 sv=np.linalg.svd(W,compute_uv=False);rv=int(sum(sv>1e-10))
 assert rv==(48 if l*u!=0 else 36)
 one.append(dict(l=l,u=u,rank=rv,min_positive_sv=float(sv[rv-1]),excluded_leak=norm(Vspace@T@(np.eye(63)-proj))))
# compose all fixed second settings; solve exact final visible matching of opposite first v
rows=[];maps={}
first=[(l,u) for l,u in settings if l*u!=0]
for l,u in first:
 for m,w in settings:
  K=np.array([retained(channel(m,w,channel(-l,u,p/8))) for p in read]).T
  sv=np.linalg.svd(K,compute_uv=False);assert sv[-1]>1e-10
  maps[(l,u,m,w)]=(K,float(sv[-1]))
for idx in a['EXPECTED']:
 rho=cand(idx);r0=retained(rho);assert max(abs(M.moments(rho,hop)))<1e-12
 for l,u in first:
  mid=channel(l,u,rho);x=retained(mid)
  for m,w in settings:
   end=channel(m,w,mid);y=retained(end)
   K,sv=maps[l,u,m,w];coeff=np.linalg.solve(K,y)
   alt=(np.eye(8)+np.einsum('i,ijk->jk',coeff,read))/8
   alt_mid=channel(-l,u,alt);alt_end=channel(m,w,alt_mid)
   z=retained(alt_mid);zz=retained(alt_end)
   d=check_state(alt);e=check_state(mid);f=check_state(alt_mid);g=check_state(end);h=check_state(alt_end)
   av=l*u;bv=m*w;expected=np.cosh(av+bv)/np.cosh(bv-av)
   vs=[q['visible'] for q in pairs]
   ratio_error=max(abs(coeff[vs]-expected*r0[vs]))
   mid_diff=float(max(abs(x-z)));final_diff=float(max(abs(y-zz)))
   row=dict(idx=idx,l=l,u=u,m=m,w=w,balanced=bv==0,min_inv_sv=sv,alternate_input=d,first_mid=e,alternate_mid=f,first_final=g,alternate_final=h,intermediate_retained_linf=mid_diff,final_retained_linf=final_diff,final_full_difference=norm(end-alt_end),final_B_error=float(max(abs(moments(end)-moments(alt_end)))),intermediate_eigen_reference_error=float(max(abs((x-z)[[ip,iq]]))),pair_ratio_error=float(ratio_error),raw_input_effect=norm(alt-rho))
   rows.append(row)
ok=[z for z in rows if z['alternate_input']['min_density']>0 and z['alternate_input']['old_geometry_domain']]
nb=[z for z in ok if not z['balanced']];bal=[z for z in ok if z['balanced']]
proper=[z for z in nb if all(z[k]['later_domain'] for k in ('first_mid','alternate_mid','first_final','alternate_final'))]
sums=dict(attempts=len(rows),accepted=len(ok),balanced_controls=len(bal),nonbalanced=len(nb),all_four_proper=len(proper),min_nonbalanced_intermediate_gap=min(z['intermediate_retained_linf'] for z in nb),min_proper_intermediate_gap=min(z['intermediate_retained_linf'] for z in proper),max_balanced_intermediate_gap=max(z['intermediate_retained_linf'] for z in bal),max_final_raw_error=max(z['final_retained_linf'] for z in ok),max_final_B_error=max(z['final_B_error'] for z in ok),min_full_final_difference=min(z['final_full_difference'] for z in ok),max_pair_formula_error=max(z['pair_ratio_error'] for z in rows),min_restricted_map_sv=min(z['min_inv_sv'] for z in rows),max_intermediate_eigen_reference_error=max(z['intermediate_eigen_reference_error'] for z in ok),min_positive_alt_density=min(z['alternate_input']['min_density'] for z in ok),min_alternate_old_geometry=min(z['alternate_input']['minimum_geometry_singular'] for z in ok),proper_nonbalanced_examples=len(proper))
assert sums['max_final_raw_error']<1e-11 and sums['max_pair_formula_error']<1e-11 and sums['max_balanced_intermediate_gap']<1e-11
assert sums['min_nonbalanced_intermediate_gap']>1e-8 and sums['min_full_final_difference']>1e-8
print(json.dumps(dict(source_blobs=HASHES,pairs=pairs,orbit=dict(ranks=ranks,svs=svs,projector_error=obs_err,invariance_errors=invariance,inaccessible_triples=null_labels,one_step=one),summary=sums,rows=rows),sort_keys=True))
