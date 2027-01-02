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
rows=[];alts=[]
tot=dict(pair_checks=0,balanced_pair_controls=0,balanced_failures=0,unbalanced_pair_failures=0,proper_first=0,proper_both=0,proper_both_nonbalanced=0,old_domain_both=0,zero_reference=0,zero_visible=0,max_v_error=0.,max_parameter_error=0.,max_B_error=0.,min_visible=1.,min_eigen_denom=1.,min_D=1.,min_density=1.,max_return_formula_error=0.)
for idx in a['EXPECTED']:
 rho=cand(idx);assert max(abs(M.moments(rho,hop)))<1e-12
 for l1,u1 in settings:
  st=channel(l1,u1,rho);x=retained(st);h=M.moments(st,hop);cs=check_state(st)
  tot['proper_first']+=int(cs['later_domain'])
  for l2,u2 in settings:
   end=channel(l2,u2,st);y=retained(end);ce=check_state(end)
   den=min(abs(x[ip]-x[iq]),abs(x[ip]+x[iq]))
   tot['min_eigen_denom']=min(tot['min_eigen_denom'],den)
   if den<1e-12:tot['zero_reference']+=1;continue
   a2,b2=compare(x,y);A=(a2+b2)/2;D=(b2-a2)/2
   error=max(abs(a2-np.exp(-(1+l2)*u2)),abs(b2-np.exp(-(1-l2)*u2)))
   tot['max_parameter_error']=max(tot['max_parameter_error'],error)
   errB=float(max(abs(moments(end)-moments(rho))));tot['max_B_error']=max(tot['max_B_error'],errB)
   tot['min_density']=min(tot['min_density'],ce['min_density'])
   proper=bool(cs['later_domain'] and ce['later_domain'])
   old=bool(cs['old_geometry_domain'] and ce['old_geometry_domain'])
   tot['proper_both']+=int(proper);tot['old_domain_both']+=int(old)
   vals=[];ferrors=[];enderrors=[];v1=l1*u1
   for pair in pairs:
    j,k,e=pair['visible'],pair['hidden'],pair['sign'];tv=x[j];ferr=abs(y[j]-(A*tv+e*D*h[k]))
    ferrors.append(ferr);tot['max_return_formula_error']=max(tot['max_return_formula_error'],ferr)
    if abs(tv)<1e-12:tot['zero_visible']+=1;vals.append(None);continue
    tot['min_visible']=min(tot['min_visible'],abs(tv))
    if abs(D)<1e-12:
     tot['balanced_pair_controls']+=1
     if ferr>1e-11:tot['balanced_failures']+=1
     vals.append(None);continue
    tot['min_D']=min(tot['min_D'],abs(D))
    tot['pair_checks']+=1
    r=(y[j]/tv-A)/D
    if abs(r)>=1:tot['unbalanced_pair_failures']+=1;vals.append(None);continue
    v=float(np.arctanh(r));vals.append(v);enderrors.append(abs(v-v1))
    tot['max_v_error']=max(tot['max_v_error'],abs(v-v1))
    if abs(v-v1)>1e-9:tot['unbalanced_pair_failures']+=1
   if abs(D)>1e-12:tot['proper_both_nonbalanced']+=int(proper)
   rows.append(dict(index=idx,l1=l1,u1=u1,l2=l2,u2=u2,a=float(a2),b=float(b2),D=float(D),v_estimates=vals,min_eigen_denom=float(den),first_domain=cs['later_domain'],end_domain=ce['later_domain'],old_both=old,min_end_density=ce['min_density'],B_error=errB,formula_error=float(max(ferrors,default=0)),max_v_error=float(max(enderrors,default=0))))
  if l1!=0 and u1>0:
   K=np.array([retained(channel(-l1,u1,p/8)) for p in read]).T
   coeff=np.linalg.solve(K,x)
   alt=(np.eye(8)+np.einsum('i,ijk->jk',coeff,read))/8
   c=check_state(alt);other=channel(-l1,u1,alt);yy=retained(other)
   data=[]
   for l2,u2 in settings:
    end=channel(l2,u2,st);end2=channel(l2,u2,other)
    rr=retained(end);ss=retained(end2)
    diff=max(abs(rr-ss));gap=max(abs(rr[j['visible']]-ss[j['visible']]) for j in pairs)
    data.append(dict(l2=l2,u2=u2,retained_linf=float(diff),pair_linf=float(gap),balanced=l2*u2==0,both_later_proper=bool(check_state(end)['later_domain'] and check_state(end2)['later_domain']),both_positive=bool(positive(end)>-1e-12 and positive(end2)>-1e-12)))
   alts.append(dict(index=idx,l1=l1,u1=u1,alternate_input=c,initial_retained_linf=float(max(abs(x-yy))),initial_full_difference=float(np.linalg.norm(st-other)),cases=data))
accepted=[z for z in alts if z['alternate_input']['old_geometry_domain'] and z['alternate_input']['min_density']>0]
ad=[d for z in accepted for d in z['cases'] if not d['balanced']]
bal=[d for z in accepted for d in z['cases'] if d['balanced']]
tot.update(alt_input_count=len(alts),alt_accepted_count=len(accepted),alt_unbalanced_count=len(ad),alt_balanced_count=len(bal),alt_min_nonbalanced_linf=min(d['retained_linf'] for d in ad),alt_max_balanced_linf=max(d['retained_linf'] for d in bal),alt_both_proper_count=sum(d['both_later_proper'] for d in ad),alt_both_positive_count=sum(d['both_positive'] for d in ad),alt_max_initial_retained_error=max(z['initial_retained_linf'] for z in accepted))
assert tot['pair_checks']==12*21*16*12 and tot['balanced_pair_controls']==12*21*5*12
assert tot['zero_reference']==tot['zero_visible']==tot['balanced_failures']==tot['unbalanced_pair_failures']==0
assert tot['max_parameter_error']<1e-11 and tot['max_return_formula_error']<1e-11
assert tot['alt_accepted_count']==170 and tot['alt_min_nonbalanced_linf']>1e-8 and tot['alt_max_balanced_linf']<1e-11
print(json.dumps(dict(source_blobs=HASHES,pairs=pairs,summary=tot,rows=rows,matched_alternates=alts),sort_keys=True))
