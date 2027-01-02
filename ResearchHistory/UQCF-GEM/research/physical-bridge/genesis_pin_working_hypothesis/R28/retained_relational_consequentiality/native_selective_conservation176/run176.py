"""§176: source fixed-algebra and selective IX multiplex conservation screens.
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
I=np.eye(8);B=F.op(0,1,0)
g=[F.op(1,1,0),F.op(2,1,0),F.op(3,0,0)]
protected=[F.op(0,1,0),F.op(3,3,0),F.op(0,0,1),F.op(0,0,3)]
comm=lambda a,b:np.linalg.norm(a@b-b@a)
anticomm=lambda a,b:np.linalg.norm(a@b+b@a)
assert all(comm(a,b)<1e-12 for a in g for b in protected)
assert anticomm(protected[0],protected[1])<1e-12 and anticomm(protected[2],protected[3])<1e-12
assert all(comm(a,b)<1e-12 for a in protected[:2] for b in protected[2:])
assert all(np.linalg.norm(g[j]@g[(j+1)%3]-1j*g[(j+2)%3])<1e-12 for j in range(3))
assert np.max(abs(g[0]@B-F.op(1,0,0)))<1e-12 and np.max(abs(g[1]@B-F.op(2,0,0)))<1e-12
# Products of protected generators span the complete fixed algebra.
products=[]
for bits in itertools.product(range(2),repeat=4):
    p=I.copy()
    for bit,S0 in zip(bits,protected):
        if bit:p=p@S0
    products.append(p/np.sqrt(8))
products=np.array(products).reshape(16,64).T
assert np.linalg.matrix_rank(products,tol=1e-12)==16
proj=matrix(lambda X:fixed(0.,X))
# Gram projection in vectorized matrix space
V=full.reshape(64,64).T
logical_projection=V.conj().T@products@products.conj().T@V
algebra_err=float(np.max(abs(logical_projection-proj)))
assert algebra_err<1e-12
# One-input-only counterexample. A supplied replacement diagnostic, not native mechanism.
eps=.01
replacement=(I+eps*(F.op(1,0,1)+F.op(2,0,2)+F.op(3,0,3)))/8
spectrum_rep=np.linalg.eigvalsh(replacement)
assert np.max(abs(fixed(0.,replacement)-I/8))<1e-12
assert np.max(abs(M.correlations(replacement)[2]-eps*np.eye(3)))<1e-12
assert positive(replacement)>0
def traceA(z):return np.trace(z.reshape(2,2,2,2),axis1=0,axis2=2)
def traceB(z):return np.trace(z.reshape(2,2,2,2,2,2),axis1=1,axis2=4).reshape(4,4)
def vec(R,m):return np.array([np.trace(F.P[c]@R).real for c in range(1,4)])-m*np.trace(R).real
def block(z,b,lam):
    Pb=(I+b*B)/2
    ac=traceB(Pb@z@Pb);R=traceA(ac)
    if abs(lam)==1:
        n=(F.P[3]+lam*b*F.P[1])/np.sqrt(2)
        S=traceA(np.kron(n,np.eye(2))@ac)
        exact=(np.kron(np.eye(2),R)+np.kron(n,S))/2
    else:S=np.zeros((2,2),complex);exact=np.kron(np.eye(2),R)/2
    return R,S,float(np.max(abs(ac-exact)))
def obsrow(z):
    raw=M.moments(z,np.array([F.op(0,1,c) for c in range(1,4)]))
    mB=float(np.trace(z@B).real);m=M.moments(z,np.array([F.op(0,0,c) for c in range(1,4)]))
    return mB,raw,raw-mB*m
def ranks(a):
    sv=np.linalg.svd(a,compute_uv=False)
    return [int(sum(sv>tol*max(sv[0],1e-12))) for tol in s['THRESHOLDS']],sv
cases=[];pulses=[];blockerr=0.;verr=0.;cov_identity=0.;interior_force=0.;unital_bound=0.
for idx in a['EXPECTED']:
    rho=cand(idx)
    hcoeff=np.array([(-1)**k*(k+1) for k in range(27)],float);hcoeff*=1e-4/np.linalg.norm(hcoeff)
    for kind,z in [('archived',rho),('probe',rho+sum(v*h for v,h in zip(hcoeff,hidden)))]:
        for lam in s['LAMBDAS']:
            stationary=fixed(lam,z);assert positive(stationary)>0
            mB,raw,v=obsrow(stationary);m=M.moments(stationary,np.array([F.op(0,0,c) for c in range(1,4)]))
            Rp,Sp,errp=block(stationary,1,lam);Rm,Sm,errm=block(stationary,-1,lam)
            blockerr=max(blockerr,errp,errm)
            verr=max(verr,float(np.max(abs(2*vec(Rp,m)-v))),float(np.max(abs(2*vec(Rm,m)+v))))
            svp=vec(Sp,m);svm=vec(Sm,m);mat=np.array([v,svp,svm]).T
            rnk,ss=ranks(mat)
            if abs(lam)<1:assert rnk==[1]*3
            else:
                # exact present endpoint covariance from two old conditional site0 axes (prior to any pulse).
                wp=np.array([lam,0,1])/np.sqrt(2);wm=np.array([-lam,0,1])/np.sqrt(2)
                C=np.outer(svp,wp)+np.outer(svm,wm)
                cov_identity=max(cov_identity,float(np.max(abs(C-M.correlations(stationary)[2]))))
            cases.append(dict(index=idx,kind=kind,lambda_=lam,spectator_basis_rank=rnk,singular_values=ss.tolist(),v_norm=float(np.linalg.norm(v)),Splus_norm=float(np.linalg.norm(svp)),Sminus_norm=float(np.linalg.norm(svm))))
            for label in p_labels:
                for sign in [-1,1]:
                    W=v73unit['unitary'](F.op(*label),sign*v73unit['S'])
                    after=v73unit['channel'](W,stationary)
                    m1,raw1,v1=obsrow(after)
                    opdiff=float(np.linalg.norm(Ad(W.conj().T,B)-B))
                    C=M.correlations(after)[2]
                    rank=int(np.linalg.matrix_rank(C,tol=1e-11))
                    if opdiff<1e-12:
                        if abs(lam)<1:
                            interior_force=max(interior_force,float(np.linalg.norm(C)))
                            assert rank==0
                        else:assert rank<=2
                    pulse=dict(index=idx,kind=kind,lambda_=lam,label=label,sign=sign,IX_operator_delta=opdiff,IX_mean_delta=float(abs(m1-mB)),raw_row_delta=float(np.linalg.norm(raw1-raw)),centered_row_delta=float(np.linalg.norm(v1-v)),edge2_rank=rank,edge2_svmin=float(np.linalg.svd(C,compute_uv=False)[-1]),proper_domain=s['polar_domain'](after)['valid'])
                    pulses.append(pulse)
assert blockerr<1e-12 and verr<1e-12 and cov_identity<1e-12
print(json.dumps(dict(source_blobs=HASHES,logical_fixed_algebra_error=algebra_err,replacement_eigenvalues=spectrum_rep.tolist(),replacement_edge2_matrix=M.correlations(replacement)[2].tolist(),max_conditional_block_error=blockerr,max_sector_covariance_formula_error=verr,max_endpoint_covariance_formula_error=cov_identity,max_IX_preserving_interior_covariance=interior_force,stationary_spectator_basis=cases,old_pulse_selective_conservation=pulses),sort_keys=True,indent=2))
