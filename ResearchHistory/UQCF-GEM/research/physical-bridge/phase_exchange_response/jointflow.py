"""OPENBLAS_NUM_THREADS=1 python jointflow.py. Keep assertions enabled."""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    import relational as r
import numpy as np
p=r.p
I=np.eye(81)
k=np.kron
checks=[]
def check(a,b):
    d=np.linalg.norm(a-b)
    assert d<1e-10,d
    checks.append(d)
def negativity(Y):
    pt=Y.reshape(27,3,27,3).transpose(0,3,2,1).reshape(81,81)
    return -np.minimum(np.linalg.eigvalsh(pt),0).sum()
def top(M):
    return np.linalg.eigh(M)[1][:,-1]
def run(q,M,label):
    F=r.write(q)@r.axes(0,1,2)
    Y=r.act(F,M)
    Y/=p.tr(Y)
    A,B=r.tr_old(Y),r.tr_pair(Y)
    b=top(B)
    for _ in range(40):
        J=k(np.eye(27),b[:,None])
        a=top(J.conj().T@Y@J)
        L=k(a[:,None],np.eye(3))
        b=top(L.conj().T@Y@L)
    v=k(a,b)
    H=p.pr(v)
    w=Y@v-p.expect(Y,v)*v
    check(k(p.pr(a),np.eye(3))@w,0)
    check(k(np.eye(27),p.pr(b))@w,0)
    print(label,'product expectation',p.expect(Y,v),'residual norm',np.linalg.norm(w))
    print('commutator norm',np.linalg.norm(H@Y-Y@H))
    for s in np.linspace(0,2*np.pi,33):
        U=I+(np.exp(-1j*s)-1)*H
        Z=r.act(U,Y)
        check(r.tr_old(Z),A)
        check(r.tr_pair(Z),B)
        check(r.dist(Z,Y),2*abs(np.sin(s/2))*np.linalg.norm(w))
        if s==np.pi:
            print('pi distance',r.dist(Z,Y),'negativity before, after',negativity(Y),negativity(Z))
            if label=='original focus':
                assert abs(negativity(Y)-negativity(Z))>1e-4
    if label=='original focus':
        local=k(A,np.eye(3))+k(np.eye(27),B)
        print('local commutator norm',np.linalg.norm(local@Y-Y@local))
        # Local flow reference
        from scipy.linalg import expm
        Z=r.act(expm(-1j*local),Y)
        check(negativity(Z),negativity(Y))
        check(r.tr_old(Z),A);check(r.tr_pair(Z),B)
        print('local distance at unit parameter',r.dist(Z,Y))
        prod=k(A,B)
        check(local@prod-prod@local,0)
    return np.linalg.norm(w)
focus=p.unit(r.x+r.z)
for q,label in [(focus,'original focus'),(r.x,'in-plane quiet'),(r.z,'perpendicular quiet')]:
    assert run(q,r.M,label)>1e-6
check(run(focus,np.diag(np.diag(r.M)),'diagonal control'),0)
# Can the SAME operation preserve both marginals for every state on this code?
F=r.write(focus)@r.axes(0,1,2)
a,b=[p.unit(v) for v in F.T]
check(np.vdot(a,b),0)
cross=np.outer(a,b.conj())
check(np.linalg.norm(r.tr_old(cross)),1/np.sqrt(3))
check(np.linalg.norm(r.tr_pair(cross)),0)
Y=r.act(F,r.M);Y/=p.tr(Y)
# Numerical stationary projector from run, repeated on separate pure inputs.
t=top(r.tr_pair(Y))
for _ in range(40):
    J=k(np.eye(27),t[:,None])
    h=top(J.conj().T@Y@J)
    L=k(h[:,None],np.eye(3))
    t=top(L.conj().T@Y@L)
U=I-2*p.pr(k(h,t))
for col in (a,b):
    before=p.pr(col)
    after=r.act(U,before)
    print('fixed focus reflection on column: local distances',r.dist(r.tr_old(before),r.tr_old(after)),r.dist(r.tr_pair(before),r.tr_pair(after)))
print('PASS',len(checks),'max residual',max(checks))
