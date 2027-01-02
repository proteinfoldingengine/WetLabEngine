"""§170: frozen source geometric readout at original V15.81 depths.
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

# §171; all alternate states are diagnostic input preparations, not additional source operations.
def spectator(z,r,tau):
    reduced=np.trace(z.reshape(4,2,4,2),axis1=1,axis2=3)
    return r*z+(1-r)*np.kron(reduced,tau)
def moms(z,p):
    return np.trace(z@p).real
labels=a['LABELS']
pairs_ab=[F.op(i,j,0) for i,j,k in labels]
third=[F.op(0,0,k) for i,j,k in labels]
Hraw=np.array([F.op(*label) for label in labels])
def hidden_raw(z):return M.moments(z,Hraw)
def centered(z):return hidden_raw(z)-M.moments(z,pairs_ab)*M.moments(z,third)
def weight12(z):return hidden_raw(z)[act]
tau_states=[('mixed',np.eye(2)/2)]
for i,name in [(1,'X'),(2,'Y'),(3,'Z')]:
    for sign in [-1,1]:
        tau_states.append((name+str(sign),(np.eye(2)+sign*F.P[i])/2))
# invariant response tests independently use exact correlations and original proper-polar routine.
maxcomm=0.;maxcov=0.;maxrot=0.;maxhidden=0.;maxcent=0.;maxfixedtau=0.;maxnorm=0.;minpos=1.;eligible=0;exclusions=[];details=[];angles=[];maxpair=0.;min_tau_gap=1e10
for idx in a['EXPECTED']:
    rho=cand(idx)
    hcoeff=np.array([(-1)**k*(k+1) for k in range(27)],float)
    hcoeff*=1e-4/np.linalg.norm(hcoeff)
    probe=rho+sum(v*h for v,h in zip(hcoeff,hidden))
    assert np.linalg.eigvalsh(probe).min()>0
    for r in [.5,.75,1.]:
        for label,tau in tau_states:
            altered=spectator(probe,r,tau)
            minpos=min(minpos,float(np.linalg.eigvalsh(altered).min()))
            assert abs(np.trace(altered)-1)<1e-12
            ztau=np.array([np.trace(tau@F.P[k]).real for i,j,k in labels])
            maxhidden=max(maxhidden,float(np.max(abs(hidden_raw(altered)-(r*hidden_raw(probe)+(1-r)*M.moments(probe,pairs_ab)*ztau)))))
            maxcent=max(maxcent,float(np.max(abs(centered(altered)-r*centered(probe)))))
            for lam in s['LAMBDAS']:
                for n in s['DEPTHS']:
                    u=n*s['STRENGTH'];old=channel(lam,u,probe);new=channel(lam,u,altered)
                    via=spectator(old,r,tau)
                    maxcomm=max(maxcomm,float(np.max(abs(new-via))))
                    oldc=np.array(M.correlations(old));newc=np.array(M.correlations(new))
                    target=oldc*np.array([1,r,r])[:,None,None]
                    maxcov=max(maxcov,float(np.max(abs(newc-target))))
                    maxnorm=max(maxnorm,float(abs(np.linalg.norm(newc[1])/np.linalg.norm(oldc[1])-r)))
                    minpos=min(minpos,float(np.linalg.eigvalsh(new).min()))
                    prev=s['polar_domain'](old);after=s['polar_domain'](new)
                    if not(prev['valid'] and after['valid']):
                        exclusions.append(dict(index=idx,r=r,tau=label,lam=lam,n=n,original_valid=prev['valid'],alternate_valid=after['valid']))
                        continue
                    eligible+=1;maxrot=max(maxrot,float(np.max(abs(rot(old)-rot(new)))))
                    # same r, different τ gives identical full connected pair tensor
                    mixed=channel(lam,u,spectator(probe,r,np.eye(2)/2))
                    maxfixedtau=max(maxfixedtau,float(np.max(abs(newc-np.array(M.correlations(mixed))))))
        if r!=1:
            # X± and Z± alternatives have identical full connected correlations; raw hidden differs.
            xs=[spectator(probe,r,(np.eye(2)+sgn*F.P[1])/2) for sgn in [-1,1]]
            q0,q1=map(weight12,xs)
            pairgap=float(np.linalg.norm(q1-q0));min_tau_gap=min(min_tau_gap,pairgap)
            maxpair=max(maxpair,pairgap)
            angle=float(np.degrees(np.arccos(np.clip(np.dot(q0,q1)/np.linalg.norm(q0)/np.linalg.norm(q1),-1,1))))
            angles.append(angle)
            crdiff=float(np.max(abs(np.array(M.correlations(xs[0]))-np.array(M.correlations(xs[1])))))
            assert crdiff<1e-12 and np.max(abs(centered(xs[0])-centered(xs[1])))<1e-12
            details.append(dict(index=idx,r=r,raw_active_distance=pairgap,raw_active_angle_deg=angle,connected_pair_gap=crdiff,
                    min_eigenvalue=float(min(np.linalg.eigvalsh(x).min() for x in xs))))
assert maxcomm<1e-12 and maxcov<1e-12 and maxrot<1e-12 and maxhidden<1e-12 and maxcent<1e-12 and maxfixedtau<1e-12 and maxnorm<1e-12 and minpos>0
assert len(exclusions)==21 and all(e['index']==46 and e['lam']==-1 and e['n']==8 and not e['original_valid'] and not e['alternate_valid'] for e in exclusions)
assert min_tau_gap>0

# Four-dimensional orbit of indistinguishable raw hidden coordinates: source-coupling
# strength and spectator Bloch vector are not inferred from rotations alone.
ranks=[]
for idx in a['EXPECTED']:
    rho=cand(idx)
    hcoeff=np.array([(-1)**k*(k+1) for k in range(27)],float)
    hcoeff*=1e-4/np.linalg.norm(hcoeff)
    probe=rho+sum(v*h for v,h in zip(hcoeff,hidden))
    Hraw0=hidden_raw(probe)[act];Sraw=M.moments(probe,pairs_ab)[act]
    cols=[Hraw0]+[Sraw*np.array([labels[k][2]==j for k in act]) for j in [1,2,3]]
    mat=np.array(cols).T;sv=np.linalg.svd(mat,compute_uv=False)
    assert np.linalg.matrix_rank(mat,tol=1e-12)==4
    ranks.append(dict(index=idx,min_singular=float(sv[-1]),max_singular=float(sv[0])))

print(json.dumps(dict(four_dimensional_orbit=ranks,source_blobs=HASHES,eligible=eligible,exclusions=exclusions,max_commutation_error=maxcomm,max_connected_covariance_error=maxcov,max_rotation_error=maxrot,max_raw_hidden_formula_error=maxhidden,max_centered_block_formula_error=maxcent,max_same_r_tau_connected_error=maxfixedtau,max_norm_ratio_error=maxnorm,min_density_eigenvalue=minpos,raw_hidden_distance_range=[min_tau_gap,maxpair],raw_hidden_angle_range=[min(angles),max(angles)],details=details),sort_keys=True,indent=2))
