"""§174: original source fixed algebra, centered strength and scale limits.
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
spectrum_rows=[];proj_error=0.;conserve_error=0.;comm_error=0.;proj_idem=0.
for lam in s['LAMBDAS']:
    proj=matrix(lambda X:fixed(lam,X))
    proj_idem=max(proj_idem,float(np.max(abs(proj@proj-proj))))
    d=int(round(np.trace(proj)));assert d==(32 if abs(lam)==1 else 16)
    for n in s['DEPTHS']:
        u=n*s['STRENGTH'];T=matrix(lambda X:channel(lam,u,X))
        eig,V=np.linalg.eigh((T+T.T)/2)
        keep=abs(eig-1)<1e-10
        got=V[:,keep]@V[:,keep].T
        assert keep.sum()==d
        proj_error=max(proj_error,float(np.max(abs(got-proj))))
        conserve_error=max(conserve_error,float(np.max(abs(T@proj-proj))),float(np.max(abs(proj@T-proj))))
        spectrum_rows.append(dict(lam=lam,u=u,fixed_dimension=d,min_nonfixed_gap=float(min(abs(eig[~keep]-1)))))
assert proj_error<1e-12 and conserve_error<1e-12 and proj_idem<1e-12
def endpoint_A(e,x,lam):
    if e==1:return np.array([x[1]+lam*x[3],x[2]-lam*x[4]])
    return np.array([x[0]+lam*x[3],x[2]+lam*x[4]])
refs=[];scales=[];valid=0;oldfail=0;cutoff=0;zero_domain_excluded=0;rot_error=0.;cov_error=0.;floor_error=0.;fixed_trajectory_error=0.;floor_rows=[]
for idx in a['EXPECTED']:
    rho=cand(idx)
    hcoeff=np.array([(-1)**k*(k+1) for k in range(27)],float);hcoeff*=1e-4/np.linalg.norm(hcoeff)
    for kind,z in [('archived',rho),('probe',rho+sum(v*h for v,h in zip(hcoeff,hidden)))]:
        assert positive(z)>0
        for lam in s['LAMBDAS']:
            x1=centered_object(z,1);x2=centered_object(z,2)
            retained=float(np.linalg.norm(x1[0]))
            assert retained>0
            j=int(np.argmax(abs(x1[0])))
            same_pauli_gap=abs(x1[0,j])/2
            refs.append(dict(index=idx,kind=kind,lam=lam,invariant_row_norm=retained,actual_max_raw_born_gap_vs_product=same_pauli_gap,guaranteed_max_gap=retained/(2*np.sqrt(3))))
            centers=[]
            for n in s['DEPTHS']:
                u=n*s['STRENGTH'];out=channel(lam,u,z)
                fixed_trajectory_error=max(fixed_trajectory_error,float(np.linalg.norm(fixed(lam,out)-fixed(lam,z))))
                c=np.array(M.correlations(out))
                floor_error=max(floor_error,float(np.max(abs(c[1][0]-x1[0]))))
                assert np.linalg.norm(c[1])>=retained-1e-12
                centers.append((n,u,out,c,s['polar_domain'](out)['valid']))
            if abs(lam)==1:
                q=np.exp(-2*(.2-.1))
                for e,x in [(1,x1),(2,x2)]:
                    a0=endpoint_A(e,x,lam);hn=float(np.linalg.norm(a0))
                    # raw centered rows of the pair projection at the two original strengths
                    f=[]
                    for _,u,out,c,_ in centers[:2]:
                        mat=c[e] if e==1 else c[e].T
                        f.append(mat[[1,2] if e==1 else [0,2]])
                    lower=(1-q)/(2*(1+q))*hn
                    err=float(np.linalg.norm(f[1]-q*f[0]-(1-q)*a0/2))
                    assert err<1e-12 and max(np.linalg.norm(v) for v in f)>=lower-1e-12
                    floor_rows.append(dict(index=idx,kind=kind,lam=lam,edge=e,conserved_norm=hn,conditional_two_read_floor=lower,actual_max=max(float(np.linalg.norm(v)) for v in f),linear_combination_error=err))
            for e,x in [(1,x1),(2,x2)]:
                for r in [.9,.1,0.]:
                    alt=perturb(z,e,(r-1)*x);mine=positive(alt)
                    # Entire fixed algebra expectation difference equals norm of projected difference.
                    fp=float(np.linalg.norm(fixed(lam,alt-z)))
                    if abs(lam)<1 and e==2:assert fp<1e-12
                    if abs(lam)<1 and e==1:assert abs(fp-(1-r)*retained/np.sqrt(8))<1e-12
                    if abs(lam)==1:
                        protected=endpoint_A(e,x,lam)
                        exp2=(np.linalg.norm(protected)**2/2+(retained**2 if e==1 else 0))/8
                        assert abs(fp-(1-r)*np.sqrt(exp2))<1e-12
                    row=dict(index=idx,kind=kind,lam=lam,edge=e,r=r,min_eigenvalue=mine,full_fixed_projection_difference=fp)
                    if mine<=0:
                        scales.append(row);continue
                    for n,u,out,c,ok in centers:
                        alternate=channel(lam,u,alt);ca=np.array(M.correlations(alternate))
                        target=c.copy();target[e]*=r
                        cov_error=max(cov_error,float(np.max(abs(ca-target))))
                        assert positive(alternate)>0
                        if r==0:
                            # Geometry undefined/singular on scaled edge; do not evaluate polar.
                            zero_domain_excluded+=1
                            assert np.linalg.norm(ca[e])<1e-12
                            continue
                        if not ok:oldfail+=1;continue
                        if not s['polar_domain'](alternate)['valid']:cutoff+=1;continue
                        valid+=1;rot_error=max(rot_error,float(np.max(abs(rot(alternate)-rot(out)))))
                    scales.append(row)
assert floor_error<1e-12 and fixed_trajectory_error<1e-12 and cov_error<1e-12 and rot_error<1e-11
print(json.dumps(dict(source_blobs=HASHES,full_fixed_spectrum=spectrum_rows,max_fixed_projector_error=proj_error,max_idempotence_error=proj_idem,max_fixed_map_error=conserve_error,max_fixed_trajectory_error=fixed_trajectory_error,max_invariant_row_error=floor_error,max_geometry_error=rot_error,max_covariance_scaling_error=cov_error,valid_geometry=valid,original_invalid=oldfail,extra_cutoff=cutoff,zero_geometry_excluded=zero_domain_excluded,reference_rows=refs,scaling_witnesses=scales,endpoint_two_read_floors=floor_rows),sort_keys=True,indent=2))
