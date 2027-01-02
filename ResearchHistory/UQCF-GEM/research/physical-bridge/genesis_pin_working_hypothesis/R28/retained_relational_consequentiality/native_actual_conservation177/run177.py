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



def slices(z):
    return np.array([np.trace((np.kron(np.eye(4),F.P[c])@z).reshape(4,2,4,2),axis1=1,axis2=3) for c in range(4)])
B4=np.kron(np.eye(2),F.P[1])
def embed_real(H):return np.concatenate([H.real.ravel(),H.imag.ravel()])
def matrix_columns(H):return np.array([embed_real(h) for h in H]).T
def off(H):return (H-B4@H@B4)/2

# Exact AB Pauli basis for anticommuting (off-diagonal relative to B) directions.
ab_basis=np.array([np.kron(F.P[i],F.P[j])/2 for i,j in itertools.product(range(4),repeat=2)])
off_basis=np.array([q for q in ab_basis if np.linalg.norm(B4@q+q@B4)<1e-12])
assert len(off_basis)==8
def mapH(H,q):return np.einsum('cij,kji->ck',H,np.array(q)).real
def rankdata(M):
    sv=np.linalg.svd(M,compute_uv=False)
    return sv,[int(sum(sv>tt*max(sv[0],1e-12))) for tt in s['THRESHOLDS']]
def support(H,t):
    return (np.einsum('c,cij->ij',t,H))
def calcE(H,D):
    # D=-B R strictly inward in both B eigenspaces, offdiag K solves remaining constraints.
    A=mapH(H,off_basis);rhs=-np.einsum('cij,ji->c',H,D).real
    v=np.linalg.lstsq(A,rhs,rcond=1e-10)[0]
    K=np.einsum('a,aij->ij',v,off_basis);err=float(np.linalg.norm(A@v-rhs))
    R=-B4@D;R=(R+R.conj().T)/2
    mu=float(np.linalg.eigvalsh(R).min())
    assert mu>0
    d=D+K;dn=float(np.linalg.norm(d,2));epsilon=min(.5,mu/(dn*dn))
    E=B4+epsilon*d;ev=np.linalg.eigvalsh(E)
    assert np.max(abs(ev))<1
    assert err<1e-10
    res=float(np.max(abs(np.einsum('cij,ji->c',H,E-B4))))
    assert res<1e-12
    return dict(epsilon=epsilon,min_inward_eig=mu,direction_norm=dn,offdiag_solve_residual=err,max_moment_residual=res,contraction_margin=float(1-np.max(abs(ev))),operator_change=float(np.linalg.norm(E-B4,2)),E_real=E.real.tolist(),E_imag=E.imag.tolist())
rows=[]
for idx in a['EXPECTED']:
    rho=cand(idx);hcoeff=np.array([(-1)**k*(k+1) for k in range(27)],float);hcoeff*=1e-4/np.linalg.norm(hcoeff)
    for kind,z in [('archived',rho),('probe',rho+sum(v*h for v,h in zip(hcoeff,hidden)))]:
        for lam in s['LAMBDAS']:
            H=slices(fixed(lam,z))
            M=matrix_columns(H);offM=matrix_columns([off(h) for h in H])
            sv,ranks=rankdata(M);os,ors=rankdata(offM)
            t=np.linalg.lstsq(M,embed_real(B4),rcond=1e-10)[0]
            Berr=float(np.linalg.norm(M@t-embed_real(B4)))
            row=dict(index=idx,kind=kind,lambda_=lam,slice_singular_values=sv.tolist(),slice_ranks=ranks,offdiag_singular_values=os.tolist(),offdiag_ranks=ors,B_span_residual=Berr)
            if abs(lam)<1:
                if kind=='archived':
                    # Independent structural witness: c>0 projections contain only I and B.
                    u=np.array([np.trace(h).real for h in H[1:]])
                    w=np.array([np.trace(h@B4).real for h in H[1:]])
                    R=np.array([u,w])
                    rs,rr=rankdata(R)
                    assert rr==[2]*3
                    t=np.r_[0.,np.linalg.lstsq(R,np.array([0.,4.]),rcond=1e-10)[0]]
                    row['structural_local_slice_rank']=rr
                    row['structural_local_slice_sv']=rs.tolist()
                else:assert ranks==[4]*3
                witness=support(H,t)
                margin=float(np.linalg.eigvalsh((B4@witness+witness@B4)/2).min())
                err=float(np.linalg.norm(witness-B4))
                assert err<1e-9 and margin>.999999
                row.update(status='strict witness',witness_coefficients=t.tolist(),witness_min_eig_BH=margin,max_witness_residual=err)
            elif kind=='probe':
                assert ors==[4]*3
                row.update(status='strict alternate',alternate=calcE(H,-B4))
            else:
                assert ors==[3]*3
                # For raw-zero-hidden archived refs, endpoint projection commutes with B
                # and the three spectator slices have only two off-B local directions IY,IZ,
                # so rank upper bound 3 is exact.
                _,_,vh=np.linalg.svd(offM,full_matrices=True);t=vh[-1]
                witness=support(H,t)
                W=(B4@witness+witness@B4)/2
                if np.trace(W).real<0:
                    t=-t;witness=-witness;W=-W
                eig,V=np.linalg.eigh(W)
                err=float(np.linalg.norm(off(witness)))
                assert err<1e-12
                row.update(witness_coefficients=t.tolist(),witness_eigs_BH=eig.tolist(),max_witness_offdiag=err)
                if eig[0]>1e-10:
                    row.update(status='strict witness',witness_min_eig_BH=float(eig[0]))
                else:
                    assert eig[0]<-1e-10 and eig[-1]>1e-10
                    pos=sum(eig[eig>0]);neg=-sum(eig[eig<0])
                    weight=np.where(eig>0,neg/pos,1.)
                    weight/=max(weight)
                    R=(V*weight[None,:])@V.conj().T
                    R=(R+B4@R@B4)/2
                    D=-B4@R
                    row.update(status='strict alternate',alternate=calcE(H,D))
            rows.append(row)
print(json.dumps(dict(source_blobs=HASHES,cases=rows),sort_keys=True,indent=2))
