"""§169 source-specific exact predictive retention diagnostics.
Execute original V15.81 channel functions and V15.58 candidate function via AST;
no full historical geometry/CI replay. Original files fetched at archived pin.
"""
import ast, hashlib, itertools, json, pathlib, numpy as np
import fixture as F
from types import SimpleNamespace
ROOT=pathlib.Path(__file__).parent
HASHES={'original_gate.py':'7efaa4a04579f7f568e417d211d9ec83be83f5cf',
        'fixture.py':'9a1580fe431a202caecb817545aae0cf894a51e4',
        'old_candidate.py':'21801ef517a4755e6ac0c72899c06d3a16ed1e45'}
for path,sha in HASHES.items():
    b=(ROOT/path).read_bytes()
    assert hashlib.sha1(('blob %d\0'%len(b)).encode()+b).hexdigest()==sha
def select(path,g,names,assign):
    tree=ast.parse((ROOT/path).read_text())
    ns=[n for n in tree.body if (isinstance(n,ast.FunctionDef) and n.name in names) or
        (isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id in assign for t in n.targets))]
    exec(compile(ast.Module(body=ns,type_ignores=[]),str(ROOT/path),'exec'),g)
g={'np':np,'M':SimpleNamespace(F=F)}
select('original_gate.py',g,{'dissipator','cross','generator','weights','retained_factor','channel'},
       {'PP','QQ','AP','AM','UNITARIES','LAMBDAS','DEPTHS','STRENGTH'})
cg={'np':np,'F':F}
select('old_candidate.py',cg,{'candidate'},{'SEED','EDGES'})
labels=list(itertools.product(range(4),repeat=3)); lab=lambda i:''.join('IXYZ'[x] for x in labels[i])
wt=np.array([sum(x!=0 for x in a) for a in labels])
B=np.array([F.op(*p) for p in labels]); R=np.where(wt<3)[0]; H=np.where(wt==3)[0]
ptm=lambda phi:np.einsum('aij,bji->ab',B,np.array([phi(b) for b in B]))/8
# Independent signed Pauli checker, not based on numeric channel matrices.
def mul(a,b):
    if a==0:return 1,b
    if b==0:return 1,a
    if a==b:return 1,0
    return (1j if (a,b) in [(1,2),(2,3),(3,1)] else -1j),6-a-b
def prod(a,b):
    z=[mul(x,y) for x,y in zip(a,b)]
    return np.prod([x[0] for x in z]),tuple(x[1] for x in z)
def triple(a,b,c):
    s,d=prod(a,b);t,e=prod(d,c);return s*t,e
p,q=(3,0,0),(1,1,0)
C=np.zeros((64,64));D=C.copy()
for j,h in enumerate(labels):
    for a,b in [(p,q),(q,p)]:
        s,z=triple(a,h,b); # imaginary contributions cancel when they occur
        if s.real:C[labels.index(z),j]+=s.real/2
    D[j,j]=sum((triple(a,h,a)[0].real-1)/2 for a in (p,q))
rc=ptm(g['cross']);rd=ptm(lambda z:g['generator'](0,z))
assert np.max(abs(rc-C))<1e-13 and np.max(abs(rd-D))<1e-13
pairs=[]
for i in R:
    for j in H:
        if C[j,i]:
            s=int(C[j,i]);assert C[i,j]==s and C[:,i].nonzero()[0].tolist()==[j] and C[:,j].nonzero()[0].tolist()==[i]
            assert D[i,i]==D[j,j]==-1
            pairs.append((int(i),int(j),s))
assert len(pairs)==12 and len({j for i,j,s in pairs})==12
K=np.array(sorted(set(R)|{j for i,j,s in pairs}));N=np.array(sorted(set(H)-set(K)))
assert len(K)==49 and len(N)==15 and not np.any(C[np.ix_(K,N)]) and not np.any(D[np.ix_(K,N)])
def rank(x):return int(np.linalg.matrix_rank(x,tol=1e-11))
err=0.;generr=0.;closure=0.;mins=[];rows=[];geometry_effects=[]
I=np.eye(8); eps=.0001
refs=[13,16,22,25,27,29,37,39,46,50,66,77]
for lam in g['LAMBDAS']:
    G=ptm(lambda z:g['generator'](lam,z));generr=max(generr,float(np.max(abs(G-D-lam*C))))
    for n in g['DEPTHS']:
        u=n*g['STRENGTH'];T=ptm(lambda z:g['channel'](lam,u,z)); b=np.exp(-u)*np.sinh(lam*u);a=np.exp(-u)*np.cosh(lam*u)
        assert rank(np.concatenate([np.eye(64)[R],T[R]],axis=0))==(37 if lam==0 else 49)
        closure=max(closure,float(np.max(abs(T[np.ix_(K,N)]))))
        for i,j,s in pairs:
            err=max(err,float(np.max(abs(T[np.ix_([i,j],[i,j])]-np.array([[a,s*b],[s*b,a]])))))
        rows.append({'lambda':lam,'u':u,'dimension':rank(np.concatenate([np.eye(64)[R],T[R]],axis=0)),
                     'a':float(a),'b':float(b)})
        # Actual historical center function, original candidate indices; fresh positive perturbations.
        for idx in refs:
            rho=cg['candidate'](idx)
            center=g['channel'](lam,u,rho)
            for i,j,s in pairs:
                h=s*B[j]; plus=rho+eps*h/8;minus=rho-eps*h/8
                mins.extend([np.linalg.eigvalsh(x).min() for x in (plus,minus)])
                assert np.max(abs(np.einsum('aij,ji->a',B[R],plus-minus)))<1e-13
                delta=g['channel'](lam,u,plus)-g['channel'](lam,u,minus)
                assert abs(np.trace(B[i]@delta)-2*eps*b)<1e-13
                # Existing connected correlation: neither local factor changes under hidden transfer.
                site=[k for k,x in enumerate(labels[i]) if x]
                assert len(site)==2
                cp=F.corr(g['channel'](lam,u,plus),*site)
                cm=F.corr(g['channel'](lam,u,minus),*site)
                aa,bb=[labels[i][k]-1 for k in site]
                assert abs(cp[aa,bb]-cm[aa,bb]-2*eps*b)<1e-13
            for j in N:
                # Positivity and complete single-shot read blindness on the residual 15.
                plus=I/8+eps*B[j]/8;minus=I/8-eps*B[j]/8
                delta=g['channel'](lam,u,plus)-g['channel'](lam,u,minus)
                assert np.max(abs(np.einsum('aij,ji->a',B[R],delta)))<1e-13
        assert np.max(abs(T[0]-np.eye(64)[0]))<1e-13
assert err<1e-13 and generr<1e-13 and closure<1e-13 and min(mins)>0
# Noncommuting source parameter changes are not needed; invariant spaces close under all sequences.
rng=np.random.default_rng(169);seq_error=0.
for t in range(100):
    X=np.eye(64)
    for _ in range(8):
        l=float(rng.uniform(-1,1));u=float(rng.uniform(0,.8))
        X=ptm(lambda z:g['channel'](l,u,z))@X
    seq_error=max(seq_error,float(np.max(abs(X[np.ix_(R,N)]))))
assert seq_error<1e-13
print(json.dumps(dict(source_blobs=HASHES,source_replay='AST-selected original channel and candidate functions, exact original fixture; not full geometry suite',
    retained_dimension=len(R),minimal_predictive_dimension=len(K),hidden_invisible_dimension=len(N),
    reciprocal_pairs=[dict(retained=lab(i),hidden=lab(j),sign=s) for i,j,s in pairs],
    invisible=[lab(i) for i in N],max_generator_error=generr,max_block_error=err,max_closure_error=closure,
    max_mixed_sequence_null_error=seq_error,minimum_actual_center_probe_eigenvalue=float(min(mins)),
    original_reference_probe_cases=len(refs)*len(pairs)*len(rows),rows=rows),indent=2,sort_keys=True))
