"""§173: finite receiver operational bounds on original geometry rays.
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



# Original Pauli-pair reads and channels, with alternate matched initial preparations.
def marginal_product(z):
    ab=np.trace(z.reshape(4,2,4,2),axis1=1,axis2=3)
    c=np.trace(z.reshape(4,2,4,2),axis1=0,axis2=2)
    return np.kron(ab,c)
def Dist(r,s):return float(np.sum(np.abs(np.linalg.eigvalsh(r-s)))/2)
def chi(delta,ref):return float(np.trace(delta@np.linalg.solve(ref,delta)).real)
def copybound(chi2,n):
    v=n*np.log1p(chi2)
    return min(1.,.5*np.sqrt(np.expm1(v))) if v<np.log(5.) else 1.
scales=[1.,.1,.01,.001]
maxgap=0.;maxrot=0.;maxcov=0.;maxdist=0.;maxchi=0.;maxprod=0.;minprod=1.;minstate=1.;maxproduct_formula=0.;minmargin=1.
valid=0;invalid_base=0;invalid_cutoff=0;extra_fail=0;readrows=[];diag=[];two=[]
for idx in a['EXPECTED']:
    rho=cand(idx);omega=marginal_product(rho)
    minprod=min(minprod,float(np.linalg.eigvalsh(omega).min()))
    for k in act:
        h=hidden[k];plus=rho+1e-4*h;minus=rho-1e-4*h
        assert np.max(abs(marginal_product(plus)-omega))<1e-12 and np.max(abs(marginal_product(minus)-omega))<1e-12
        D0=Dist(plus,minus);kap=chi(plus-minus,omega);bounds=[]
        # original raw pair read, sign of signed Pauli partner determined by original source cross function
        corr=np.array([np.trace(s['cross'](h)@p).real for p in M.PAIR]);j=int(np.argmax(np.abs(corr)));val=float(corr[j])
        assert abs(abs(val)-np.sqrt(8))<1e-12
        Fread=M.PAIR[j]
        for r in scales:
            p=r*plus+(1-r)*omega;q=r*minus+(1-r)*omega
            minstate=min(minstate,float(np.linalg.eigvalsh(p).min()),float(np.linalg.eigvalsh(q).min()))
            D=Dist(p,q);K=chi(p-q,q);maxdist=max(maxdist,abs(D-r*D0))
            assert D<=copybound(K,1)+1e-12
            if r<1:
                cap=r*r*kap/(1-r);maxchi=max(maxchi,K-cap)
                assert K<=cap+1e-12
                needed=int(np.ceil(np.log1p(4*.1**2)/np.log1p(cap)))
                bounds.append(dict(r=r,trace_distance=D,chi2=K,chi2_cap=cap,min_n_for_TV_0p1=needed))
            if k==act[0]:
                p2=np.kron(p,p);q2=np.kron(q,q);D2=Dist(p2,q2);K2=chi(p2-q2,q2)
                maxprod=max(maxprod,D2-min(1.,2*r*D0),D2-copybound(K,2))
                maxproduct_formula=max(maxproduct_formula,abs(K2-((1+K)**2-1)))
                assert D2<=min(1.,2*r*D0)+1e-12 and D2<=copybound(K,2)+1e-12
                two.append(dict(index=idx,r=r,D2=D2,chi2_product=K2,chi2_formula=(1+K)**2-1))
            for lam in s['LAMBDAS']:
                for n in s['DEPTHS']:
                    u=n*s['STRENGTH'];P=channel(lam,u,p);Q=channel(lam,u,q)
                    # Original raw expectation read, equivalent probability of +1
                    gap=float(np.trace(Fread@(P-Q)).real/2)
                    predicted=r*1e-4*s['retained_factor'](lam,u)*val
                    maxgap=max(maxgap,abs(gap-predicted))
                    assert abs(gap-predicted)<1e-12 and abs(gap)<=D+1e-12
                    refP=channel(lam,u,plus);refQ=channel(lam,u,minus)
                    for old,new in [(refP,P),(refQ,Q)]:
                        C0=np.array(M.correlations(old));C1=np.array(M.correlations(new))
                        target=C0*np.array([1,r,r])[:,None,None]
                        maxcov=max(maxcov,float(np.max(abs(target-C1))))
                        baseok=s['polar_domain'](old)['valid'];nowok=s['polar_domain'](new)['valid']
                        if not baseok:invalid_base+=1;continue
                        if not nowok:
                            invalid_cutoff+=1
                            # attenuation leaves proper orientation intact but may violate frozen singular floor.
                            if any(np.linalg.det(c)<=0 for c in C1):extra_fail+=1
                            continue
                        valid+=1;maxrot=max(maxrot,float(np.max(abs(rot(new)-rot(old)))))
                        if r==1:minmargin=min(minmargin,min(np.linalg.svd(v,compute_uv=False)[-1] for v in C0))
                    if idx==a['EXPECTED'][0] and k==act[0] and lam==.5 and n==1:
                        readrows.append(dict(index=idx,r=r,lambda_=lam,u=u,probability_gap=gap,source_predicted_gap=predicted,input_dist=D))
        diag.append(dict(index=idx,hidden_index=int(k),D0=D0,common_product_chi2_pair=kap,bounds=bounds))
assert maxgap<1e-12 and maxrot<1e-11 and maxcov<1e-12 and maxdist<1e-12 and maxproduct_formula<1e-12 and extra_fail==0 and minstate>0 and minprod>0
print(json.dumps(dict(source_blobs=HASHES,max_read_gap_error=maxgap,max_rotation_error=maxrot,max_connected_error=maxcov,max_input_distance_error=maxdist,max_chi2_bound_excess=maxchi,max_two_copy_bound_excess=maxprod,max_two_copy_chi2_formula_error=maxproduct_formula,min_common_product_eigenvalue=minprod,min_input_eigenvalue=minstate,min_original_valid_singular_margin=minmargin,valid_geometry_comparisons=valid,original_invalid_comparisons=invalid_base,attenuation_cutoff_exclusions=invalid_cutoff,extra_orientation_failures=extra_fail,example_read=readrows,pairs=diag,two_copy=two),sort_keys=True,indent=2))
