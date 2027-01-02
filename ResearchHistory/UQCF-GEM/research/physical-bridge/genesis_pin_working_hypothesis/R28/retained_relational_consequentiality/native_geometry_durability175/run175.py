"""§175: original source durability and earlier coherent source diagnostic.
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

v73unit=selected('two-body-unitary-source/gate.py',dict(np=np,itertools=itertools),functions=['unitary','channel'],assign=['SOURCE_LABELS'],extra=lambda n:isinstance(n,ast.Assign) and any(isinstance(t,ast.Tuple) and [v.id for v in t.elts]==['S','ETA','P_MIX'] for t in n.targets))
p_labels=[label for label in v73unit['SOURCE_LABELS'][2] if label[2]==0]
assert len(p_labels)==9
local0=np.array([F.op(j,0,0) for j in range(1,4)])
pulse_orbits=[];rankmap={}
for lam in s['LAMBDAS']:
    for label in p_labels:
        for sign in [-1,1]:
            W=v73unit['unitary'](F.op(*label),sign*v73unit['S'])
            projected=np.array([fixed(lam,Ad(W.conj().T,p)) for p in local0])
            sv=np.linalg.svd(projected.reshape(3,64),compute_uv=False)
            rank=int(sum(sv>1e-11))
            if abs(lam)<1:assert rank<=1
            rankmap[(lam,label,sign)]=rank
            pulse_orbits.append(dict(lambda_=lam,label=label,sign=sign,projected_local_rank=rank,singular_values=sv.tolist()))
rng=np.random.default_rng(175)
seqs=[[(float(rng.choice(s['LAMBDAS'])),float(rng.choice(s['DEPTHS']))*.1) for j in range(8)] for k in range(32)]
# Mixed-source sequence identity on all 64 Pauli axes, not a physical occurrence.
compose=0.
for seq in seqs:
    U=sum(u for l,u in seq);L=sum(l*u for l,u in seq)
    for h in full:
        z=h
        for lam,u in seq:z=channel(lam,u,z)
        r=channel(L/U,U,h)
        compose=max(compose,float(np.max(abs(z-r))))
assert compose<1e-12
records=[];pulses=[];col_error=0.;maxbound=0.;comp_state_error=0.;min_eig=1.;orig_fail=0;extended_fail=0;allread_repair=0;e2_repair=0;recover_rank=0;unchanged_proj=0;max_pyth=0.
for idx in a['EXPECTED']:
    rho=cand(idx)
    hcoeff=np.array([(-1)**k*(k+1) for k in range(27)],float);hcoeff*=1e-4/np.linalg.norm(hcoeff)
    for kind,z in [('archived',rho),('probe',rho+sum(v*h for v,h in zip(hcoeff,hidden)))]:
        x2=centered_object(z,2);v=x2[1];vn=float(np.linalg.norm(v));cap=.5*np.log(vn/1e-4)
        assert 0<vn<=1 and cap>0
        rec=dict(index=idx,kind=kind,initial_y_column_norm=vn,old_cutoff_ceiling=cap,old_depth=[])
        def check(out,U):
            global col_error,maxbound,min_eig
            c=np.array(M.correlations(out));sigma=float(np.linalg.svd(c[2],compute_uv=False)[-1]);b=vn*np.exp(-2*U)
            col_error=max(col_error,float(np.max(abs(c[2,:,1]-np.exp(-2*U)*v))))
            maxbound=max(maxbound,sigma-b)
            mine=positive(out);min_eig=min(min_eig,mine);assert mine>0 and sigma<=b+1e-12
            return sigma,b
        for lam in s['LAMBDAS']:
            for n in s['DEPTHS']:
                u=n*.1;out=channel(lam,u,z);sigma,b=check(out,u)
                ok=s['polar_domain'](out)['valid']
                if not ok:orig_fail+=1
                rec['old_depth'].append(dict(lambda_=lam,u=u,smallest_singular=sigma,bound=b,valid=ok))
            # Mathematical extended-strength test only, not native evidence of repeated occurrence.
            u=cap+.1;out=channel(lam,u,z);sigma,b=check(out,u)
            assert sigma<1e-4 and not s['polar_domain'](out)['valid'];extended_fail+=1
            rec.setdefault('extended',[]).append(dict(lambda_=lam,u=u,smallest_singular=sigma,bound=b))
            # Actual stationary projection: no old geometry repair imposed.
            settled=fixed(lam,z);assert positive(settled)>0
            for label in p_labels:
                for sign in [-1,1]:
                    W=v73unit['unitary'](F.op(*label),sign*v73unit['S'])
                    after=v73unit['channel'](W,settled)
                    C=np.array(M.correlations(after));SVD=[np.linalg.svd(c,compute_uv=False) for c in C]
                    e2r=int(sum(SVD[2]>1e-11));rproj=rankmap[(lam,label,sign)]
                    assert e2r<=rproj
                    epass=bool(np.linalg.det(C[2])>0 and SVD[2][-1]>=1e-4)
                    apass=s['polar_domain'](after)['valid']
                    fp=float(np.linalg.norm(fixed(lam,after)-settled));change=float(np.linalg.norm(after-settled))
                    # Orthogonal decomposition of old fixed component and new nonfixed component.
                    orth=float(np.linalg.norm(after-fixed(lam,after)))
                    py=abs(np.linalg.norm(after)**2-np.linalg.norm(fixed(lam,after))**2-orth**2)
                    max_pyth=max(max_pyth,float(py))
                    if fp<1e-12:
                        unchanged_proj+=1;assert change<1e-12
                    if apass:allread_repair+=1
                    if epass:e2_repair+=1
                    if e2r==3:recover_rank+=1
                    if epass:assert fp>1e-12
                    pulses.append(dict(index=idx,kind=kind,lambda_=lam,source_label=label,sign=sign,projected_local_rank=rproj,edge2_rank=e2r,edge2_smallest_singular=float(SVD[2][-1]),edge2_proper_domain=epass,all_edge_proper_domain=apass,all_edge_min=float(min(v[-1] for v in SVD)),old_fixed_change=fp,state_change=change))
        # Direct old source schedules with true state, including λ changes.
        for seq in seqs:
            out=z;U=sum(u for l,u in seq);L=sum(l*u for l,u in seq)
            for lam,u in seq:out=channel(lam,u,out)
            sigma,b=check(out,U)
            comp_state_error=max(comp_state_error,float(np.max(abs(out-channel(L/U,U,z)))))
        records.append(rec)
assert col_error<1e-12 and maxbound<1e-12 and comp_state_error<1e-12 and orig_fail==2 and extended_fail==120
print(json.dumps(dict(source_blobs=HASHES,original_invalid=orig_fail,extended_fail=extended_fail,max_composition_pauli_error=compose,max_composition_state_error=comp_state_error,max_y_column_error=col_error,max_singular_bound_excess=maxbound,min_finite_density_eigenvalue=min_eig,max_pythagorean_error=max_pyth,pulse_projection_orbits=pulse_orbits,records=records,reentry_pulse_cases=pulses,full_rank_after_pulse=recover_rank,edge2_pass_after_pulse=e2_repair,all_edges_pass_after_pulse=allread_repair,unchanged_old_fixed_projection_count=unchanged_proj),sort_keys=True,indent=2))
