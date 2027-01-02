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
results=[];invalid=[];fdmax=0.;fdhalf=0.;sylmax=0.;nullmax=0.;qdiff=0.;normdiff=0.;min_probe=1.;exact_examples=[]
for idx in a['EXPECTED']:
    rho=cand(idx); assert s['polar_domain'](rho)['valid']
    for lam in s['LAMBDAS']:
        qs=[];es=[];fixed=[];depthrows=[];qactual=[];actuals=[]
        for n in s['DEPTHS']:
            u=s['STRENGTH']*n;center=channel(lam,u,rho);ys=np.array([channel(lam,u,h) for h in hidden])
            domain=s['polar_domain'](center)
            if not domain['valid']:
                invalid.append(dict(index=idx,lam=lam,depth=n,domain=domain))
                continue
            q,e,sy=extract(center,ys);sf,_,_=extract(rho,ys)
            qdiff=max(qdiff,float(np.max(abs(q-geom_independent(center,ys)))))
            sylmax=max(sylmax,sy);nullmax=max(nullmax,float(np.max(abs(q[:,null]))),float(np.max(abs(e[:,null]))))
            if lam!=0:assert rank(q[:,act])==[6]*3 and rank(e[:,act])==[6]*3
            else:assert np.linalg.norm(q)<1e-12 and np.linalg.norm(e)<1e-12
            qd=spectrum(q[:,act]);ed=spectrum(e[:,act])
            O=rot(center)
            for k in act:
                y=ys[k];d=[]
                for step in [1e-4,5e-5]:
                    p=center+step*y;m=center-step*y
                    min_probe=min(min_probe,float(np.linalg.eigvalsh(p).min()),float(np.linalg.eigvalsh(m).min()))
                    delta=(rot(p)-rot(m))/(2*step)
                    ec=np.concatenate([skew_coords(o.T@d_o) for o,d_o in zip(O,delta)])
                    d.append(float(np.max(abs(ec-e[:,k]))))
                fdmax=max(fdmax,d[0]);fdhalf=max(fdhalf,d[1])
            qs.append(q[:,act]);es.append(e[:,act]);fixed.append(sf[:,act]);qactual.append(q);actuals.append((n,u,center,ys))
            depthrows.append(dict(n=n,u=u,Q=qd,E=ed,stack_Q=spectrum(np.vstack(qs)),stack_E=spectrum(np.vstack(es)),fixed_Q=rank(np.vstack(fixed)),
                    edge_Q=[rank(np.vstack([x[3*j:3*j+3] for x in qs])) for j in range(3)]))
        # Exact finite uniqueness or positive indistinguishable perturbation construction
        Q=np.vstack(qs);U,sv,Vh=np.linalg.svd(Q,full_matrices=False);r=rank(Q)[1]
        # certify identical rotation for a nontrivial kernel direction, when rank deficient.
        if lam!=0 and r<12:
            v=Vh[r];delta=sum(v[k]*hidden[act[k]] for k in range(12));eps=1e-4
            diffs=[]
            for n,u,center,ys in actuals:
                alt=channel(lam,u,rho+eps*delta)
                assert s['polar_domain'](alt)['valid']
                diffs.append(float(np.max(abs(rot(alt)-rot(center)))))
            exact_examples.append(dict(index=idx,lam=lam,rank=r,rotation_gap=max(diffs),state_distance=float(np.linalg.norm(eps*delta)),min_eigenvalue=float(np.linalg.eigvalsh(rho+eps*delta).min())))
        results.append(dict(index=idx,lam=lam,depths=depthrows))
assert len(invalid)==1 and invalid[0]['index']==46 and invalid[0]['lam']==-1 and invalid[0]['depth']==8
assert all(r['depths'][-1]['fixed_Q']==([0]*3 if r['lam']==0 else [6]*3) for r in results)
assert qdiff<1e-12 and nullmax<1e-12 and sylmax<1e-11 and min_probe>0
assert fdmax<.01 and fdhalf<.003

# Secondary finite inverse, beyond tangent-rank screen: exact polar symmetry equations.
# Only original geometry rotations, known original visible fixture and supplied λ/depths.
# 15 invisible directions varied independently; inverse must recover only 12 accessible coefficients.
inverse_rows=[];one_depth_rows=[]
rng=np.random.default_rng(170)
for idx in a['EXPECTED']:
    rho=cand(idx)
    for lam in [l for l in s['LAMBDAS'] if l!=0]:
        us=[.1,.2]
        # one-depth rank-six null witness, exact polar invariance for small positive change.
        base=channel(lam,us[0],rho)
        ys=np.array([channel(lam,us[0],h) for h in hidden])
        q,e,_=extract(base,ys)
        _,_,vh=np.linalg.svd(q[:,act],full_matrices=True)
        v=vh[6];delta=sum(v[k]*hidden[act[k]] for k in range(12))
        z=rho+1e-4*delta
        assert np.linalg.eigvalsh(z).min()>0
        one_gap=np.max(abs(rot(channel(lam,us[0],z))-rot(base)))
        next_gap=np.max(abs(rot(channel(lam,us[1],z))-rot(channel(lam,us[1],rho))))
        assert one_gap<1e-12 and next_gap>1e-10
        one_depth_rows.append(dict(index=idx,lam=lam,first_rotation_gap=float(one_gap),second_rotation_gap=float(next_gap)))
        for _ in range(5):
            hcoeff=rng.normal(size=27);hcoeff*=1e-4/np.linalg.norm(hcoeff)
            sigma=rho+sum(hcoeff[k]*hidden[k] for k in range(27))
            assert np.linalg.eigvalsh(sigma).min()>0
            equations=[];rhs=[]
            for u in us:
                z0=channel(lam,u,rho);z1=channel(lam,u,sigma)
                assert s['polar_domain'](z1)['valid']
                O=rot(z1);c0=np.array(M.correlations(z0))
                rhs.extend(-np.concatenate([skew_coords(o.T@c-c.T@o) for o,c in zip(O,c0)]))
                cols=[]
                for k in act:
                    y=channel(lam,u,hidden[k])
                    d=(np.array(M.correlations(z0+y))-np.array(M.correlations(z0-y)))/2
                    cols.append(np.concatenate([skew_coords(o.T@c-c.T@o) for o,c in zip(O,d)]))
                equations.append(np.array(cols).T)
            A=np.vstack(equations);b=np.array(rhs);assert rank(A)==[12]*3
            x=np.linalg.lstsq(A,b,rcond=None)[0]
            singular=np.linalg.svd(A,compute_uv=False)
            err=np.max(abs(x-hcoeff[act]))
            assert err<1e-9
            inverse_rows.append(dict(index=idx,lam=lam,error=float(err),min_singular=float(singular[-1]),condition=float(singular[0]/singular[-1]),residual=float(np.max(abs(A@x-b)))))

print(json.dumps(dict(inverse_rows=inverse_rows,one_depth_rows=one_depth_rows,source_blobs=HASHES,active_hidden=[list(a['LABELS'][k]) for k in act],invisible=[list(a['LABELS'][k]) for k in null],
  original_domain_exclusions=invalid,max_independent_Q_error=qdiff,max_sylvester_error=sylmax,max_invisible_error=nullmax,max_fd_E_error=fdmax,max_half_step_E_error=fdhalf,min_probe_eigenvalue=min_probe,
  cases=results,rank_deficient_witnesses=exact_examples),sort_keys=True,indent=2))
