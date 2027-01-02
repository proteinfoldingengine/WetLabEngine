"""§172: centered homogeneous inverse from original V15.81 geometry.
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
projection_error=0.;cross_leak=0.
for e in [1,2]:
    for lam in s['LAMBDAS']:
        for n in [0]+list(s['DEPTHS']):
            u=n*s['STRENGTH'];B=closed(e,lam,u)
            for c in range(3):
                out=np.array([channel(lam,u,p) for p in ops(e)[:3,c]])
                ref=np.einsum('aij,bji->ab',out,ops(e)[:,c]).real/8
                projection_error=max(projection_error,float(np.max(abs(ref-B))))
                recon=np.einsum('ab,bij->aij',B,ops(e)[:,c])
                cross_leak=max(cross_leak,float(np.max(abs(out-recon))))
assert projection_error<1e-12 and cross_leak<1e-12
cases=[];exclusions=[];closure_error=0.;equation_error=0.;witnesses=[];scales=[];min_eig=1.
for idx in a['EXPECTED']:
    rho=cand(idx)
    hcoeff=np.array([(-1)**k*(k+1) for k in range(27)],float)
    hcoeff*=1e-4/np.linalg.norm(hcoeff)
    for case,initial in [('archived',rho),('probe',rho+sum(v*h for v,h in zip(hcoeff,hidden)))]:
        assert positive(initial)>0
        for lam in s['LAMBDAS']:
            centers=[]
            for n in [0]+list(s['DEPTHS']):
                u=n*s['STRENGTH'];z=channel(lam,u,initial)
                d=s['polar_domain'](z)
                if not d['valid']:
                    exclusions.append(dict(index=idx,case=case,lam=lam,n=n,domain=d));continue
                centers.append((n,u,z,rot(z)))
            for e in [1,2]:
                x=centered_object(initial,e).ravel();assert np.linalg.norm(x)>0
                maps=[];prefix=[];matrices=[]
                for n,u,z,O in centers:
                    B=closed(e,lam,u);C=construct(e,B,x)
                    err=float(np.max(abs(C-M.correlations(z)[e])))
                    closure_error=max(closure_error,err)
                    A=homog(e,B,O[e]);eq=float(np.linalg.norm(A@x))
                    equation_error=max(equation_error,eq);maps.append(A);matrices.append(B)
                    prefix.append(dict(n=n,**rankdata(np.vstack(maps))))
                A=np.vstack(maps);U,sv,Vh=np.linalg.svd(A,full_matrices=True)
                rank=prefix[-1]['ranks'][2]
                N=Vh[rank:].T
                null_projection_error=float(np.linalg.norm(x-N@(N.T@x)))
                recovered_error=None
                if rank==14:
                    v=N[:,0]
                    # Sign fixed exclusively by original positive polar, not true vector.
                    if np.trace(centers[0][3][e].T@construct(e,matrices[0],v))<0:v=-v
                    recovered_error=float(np.linalg.norm(v-x/np.linalg.norm(x)))
                    
                else:
                    # More than one null direction; two distinct positive states can have exactly
                    # the same rotation for every included setting by polar symmetry and continuity.
                    candidates=N-x[:,None]*(x@N)[None,:]/(x@x)
                    j=int(np.argmax(np.linalg.norm(candidates,axis=0)))
                    v=candidates[:,j]/np.linalg.norm(candidates[:,j]);delta=1e-4*v
                    alt=perturb(initial,e,delta);assert positive(alt)>0
                    gap=0.
                    for n,u,z,O in centers:
                        alternative=channel(lam,u,alt);assert s['polar_domain'](alternative)['valid']
                        gap=max(gap,float(np.max(abs(rot(alternative)-O))))
                    witnesses.append(dict(index=idx,case=case,lam=lam,edge=e,rank=rank,rotation_gap=gap,orthogonal_change=float(np.linalg.norm(delta)),min_eigenvalue=positive(alt)))
                    assert gap<1e-9
                cases.append(dict(index=idx,case=case,lam=lam,edge=e,prefix=prefix,recovered_error=recovered_error,null_projection_error=null_projection_error))
                # Edge-local scalar gauge is an alternate positive density state, not a source action.
                r=.9;alt=perturb(initial,e,(r-1)*x)
                assert positive(alt)>0;min_eig=min(min_eig,positive(alt));gap=0.;cgap=0.
                for n,u,z,O in centers:
                    altz=channel(lam,u,alt);assert s['polar_domain'](altz)['valid']
                    target=np.array(M.correlations(z));target[e]*=r
                    cgap=max(cgap,float(np.max(abs(np.array(M.correlations(altz))-target))))
                    gap=max(gap,float(np.max(abs(rot(altz)-O))))
                assert gap<1e-12 and cgap<1e-12
                scales.append(dict(index=idx,case=case,lam=lam,edge=e,max_rotation_gap=gap,max_corr_error=cgap,min_eigenvalue=positive(alt),independent_scale_change=float(np.linalg.norm((r-1)*x))))
assert closure_error<1e-12 and equation_error<1e-12
assert len(exclusions)==2 and all(x['index']==46 and x['lam']==-1 and x['n']==8 for x in exclusions)
print(json.dumps(dict(source_blobs=HASHES,projection_error=projection_error,cross_orbit_error=cross_leak,centered_law_error=closure_error,homogeneous_equation_error=equation_error,exclusions=exclusions,cases=cases,finite_null_witnesses=witnesses,edge_scale_witnesses=scales,min_scale_state_eigenvalue=min_eig),sort_keys=True,indent=2))
