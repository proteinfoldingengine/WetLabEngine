"""OPENBLAS_NUM_THREADS=1 python token_lock.py"""
import contextlib,io,numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import relational as r
p=r.p
k=np.kron
I=np.eye(81)
V=k(r.V,r.I)
P=V@V.conj().T
D=r.H
M=sum(k(r.G[i],p.pr(r.I[i])) for i in range(3))
rng=np.random.default_rng(319)
checks=[]
def ck(a,b):
    e=np.linalg.norm(a-b)
    assert e<1e-10,e
    checks.append(e)
focus=p.unit(r.x+r.z)
for t in range(12):
    q=focus if t==0 else p.unit(rng.normal(size=3)+1j*rng.normal(size=3))
    B=k(p.token(q)[:,None],np.eye(9))
    T=V.conj().T@B
    ck(T,k(p.W.kraus(p.pr(q),.5),r.I)/3)
    ck(np.linalg.svd(T,compute_uv=False),np.repeat([np.sqrt(2)/3,1/(3*np.sqrt(2))],[3,6]))
    inv=np.linalg.inv(T)
    F=r.write(q)@r.axes(0,1,2)
    Y=r.act(F,r.M);Y/=p.tr(Y)
    ck(r.act(B@inv@V.conj().T,Y),Y)
    if t==0:
        a,b=[p.unit(v) for v in F.T]
        n=r.n;d=r.z
        L=np.column_stack([a,np.kron(a.reshape(27,3)@n.conj(),p.unit(d-n/np.sqrt(3))),np.kron(b.reshape(27,3)@d.conj(),n),np.kron(b.reshape(27,3)@d.conj(),p.unit(d-n/np.sqrt(3)))])
        ck(L.conj().T@L,np.eye(4))
        ck(165*L.conj().T@Y@L,np.array([[135,0,-6*np.sqrt(10),-12*np.sqrt(5)],[0,0,0,0],[-6*np.sqrt(10),0,10,10*np.sqrt(2)],[-12*np.sqrt(5),0,10*np.sqrt(2),20]]))
    for label,ops in [('idle',[I]),('stock',[k(p.J-2*r.G[1],r.I)]),('match',[I-2*M]),('differ',[I-2*D]),('pinch',list(p.A.minimal_face_path(D,1.))[::-1]),('decay',[])]:
        if label=='decay':
            # Nonunitary control returning one orthogonal ray to the writer.
            v=p.unit((I-P)[:,0])
            ops=[I-p.pr(v),np.outer(V[:,0],v.conj())]
        ck(sum(o.conj().T@o for o in ops),I)
        ck(ops[0]@V,V)
        for op in ops[1:]:ck(op@V,0)
        Y2=sum(r.act(o,Y) for o in ops)
        X=V.conj().T@(Y2-Y)@V
        assert np.linalg.eigvalsh(X).min()>-1e-11
        loss=1-p.tr(B.conj().T@Y2@B)
        if t==0:print(label,'token loss',round(loss,10),'joint distance',round(r.dist(Y2,Y),10))
        if abs(loss)<1e-12:ck(Y2,Y)
print('PASS',len(checks),'largest residual',max(checks))
