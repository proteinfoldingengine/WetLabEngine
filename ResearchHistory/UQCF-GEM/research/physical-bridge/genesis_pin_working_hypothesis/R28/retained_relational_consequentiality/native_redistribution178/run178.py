"""§177: realized conservation witness in old stationary state.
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
rows=[];max_derivative_error=0.
for idx in a['EXPECTED']:
    rho=cand(idx);hcoeff=np.array([(-1)**k*(k+1) for k in range(27)],float);hcoeff*=1e-4/np.linalg.norm(hcoeff)
    probe=rho+sum(v*h for v,h in zip(hcoeff,hidden))
    for lam in [-1,1]:
        z=fixed(lam,probe);C=cov(z);target=moments(z)
        u,sv,vh=np.linalg.svd(C[2]);assert sv[-1]<1e-12 and sv[-2]>1e-8
        l=u[:,-1];r=vh[-1]
        hs=np.array([-.5j*(p@z-z@p) for p in ps])
        D=np.array([moments(h) for h in hs]).T
        dc=np.array([deltaC(z,h) for h in hs])
        U,ds,Vh=np.linalg.svd(D,full_matrices=True)
        ranks=[int(sum(ds>t*ds[0])) for t in s['THRESHOLDS']]
        N=Vh[4:].T;R=Vh[:4].T
        g=np.array([l@d[2]@r for d in dc])
        ng=N@(N.T@g);norm=float(np.linalg.norm(ng));ratio=norm/np.linalg.norm(g) if np.linalg.norm(g)>0 else 0.
        # determinant derivative direct cofactors; sign for positive C20 branch
        base=C[2];cofac=np.cross(base[:,0],base[:,2]) # derivative w.r.t y column = -cross(x,z)
        dg=np.array([-cofac@d[2][:,1] for d in dc]);nd=N@(N.T@dg)
        # independent centered finite differences at 1e-6
        for j in range(8):
            b=np.zeros(8);b[j]=1e-6
            zh1=apply(z,b);zh2=apply(z,-b)
            max_derivative_error=max(max_derivative_error,float(np.max(abs((moments(zh1)-moments(zh2))/(2e-6)-D[:,j]))),float(np.max(abs((cov(zh1)-cov(zh2))/(2e-6)-dc[j]))))
        row=dict(index=idx,lambda_=lam,statistic_jacobian_rank=ranks,jacobian_sv=ds.tolist(),projected_transverse_derivative=norm,projected_ratio=ratio,projected_determinant_derivative=float(np.linalg.norm(nd)),old_edge_determinants=[float(np.linalg.det(c)) for c in C],old_edge_singular_values=[np.linalg.svd(c,compute_uv=False).tolist() for c in C],finite=[])

        row['rowspace_leakage']=float(np.linalg.norm(g-ng))
        assert ranks==[4]*3 and norm>1e-8 and np.linalg.norm(nd)>1e-9
        v=nd/np.linalg.norm(nd)
        correction=np.zeros(4)
        for alpha in [.00001,.0001,.001,.003,.01,.03,.1]:
            def fun(c):return moments(apply(z,alpha*v+R@c))-target
            sol=root(fun,correction,method='hybr',options={'xtol':1e-11})
            candidate=sol.x
            st=apply(z,alpha*v+R@candidate);error=float(np.max(abs(moments(st)-target)));cc=cov(st)
            eig=float(np.linalg.eigvalsh(st).min());dets=[float(np.linalg.det(c)) for c in cc];svals=[np.linalg.svd(c,compute_uv=False).tolist() for c in cc]
            accepted=error<1e-11 and eig>0
            if accepted:correction=candidate
            row['finite'].append(dict(alpha=alpha,solver_success=bool(sol.success),accepted=accepted,raw_moment_error=error,angles=(alpha*v+R@candidate).tolist(),correction_norm=float(np.linalg.norm(candidate)),IX_operator_change=float(np.linalg.norm(Ad(compose(alpha*v+R@candidate).conj().T,B)-B)),state_change=float(np.linalg.norm(st-z)),old_fixed_projection_change=float(np.linalg.norm(fixed(lam,st)-z)),min_density_eigenvalue=eig,determinants=dets,singular_values=svals,edge2_proper=bool(dets[2]>0 and svals[2][-1]>=1e-4),all_geometry_proper=s['polar_domain'](st)['valid']))
        rows.append(row)
print(json.dumps(dict(source_blobs=HASHES,original_labels=labels,max_derivative_error=max_derivative_error,cases=rows),sort_keys=True,indent=2))

