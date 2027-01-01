import numpy as np
from itertools import permutations
rng=np.random.default_rng(814)
count=0; worst=0.
def ck(a,b):
    global count,worst
    err=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    assert err<2e-10,err
    count+=1; worst=max(worst,err)
def pos(a):
    global count
    assert np.linalg.eigvalsh(a).min()>-2e-10
    count+=1
def le(a,b):
    global count
    assert a<=b+2e-10,(a,b)
    count+=1
def dag(a):return a.conj().T
def pr(a):return np.outer(a,a.conj())
def audit(X,S,random_controls=True):
    m=len(X);I=np.eye(m);a=np.trace(S).real/m;q=m*a*a
    ck(S@S,X);ck(S.diagonal(),a);ck(X.diagonal(),1/m)
    blocks=[pr(S[:,j]) for j in range(m)]
    dual=a*S
    for B in blocks:pos(dual-B);ck(np.trace(B),1/m)
    ck(sum(blocks),X);ck(np.trace(dual),q)
    T=sum(np.kron(B,pr(I[:,j])) for j,B in enumerate(blocks))
    C=np.column_stack([np.kron(I[:,j],I[:,j]) for j in range(m)])
    P=C@dag(C)
    def check_state(Y):
        pos(Y);ck(np.trace(Y),1)
        Y4=Y.reshape(m,m,m,m)
        ck(np.einsum('ijkj->ik',Y4),X)
        ck(np.einsum('ijil->jl',Y4),I/m)
        le(np.trace(P@Y).real,q)
    check_state(T);ck(np.trace(P@T),q)
    product=np.kron(X,I/m);check_state(product);ck(np.trace(P@product),1/m)
    signs=np.where(np.arange(m)%2, -1.,1.)
    W=np.diag(np.outer(signs,signs).ravel());ck(W@C,C);ck(dag(W)@W,np.eye(m*m))
    ck(dag(W)@(W@T@dag(W))@W,T)
    if random_controls:
        for _ in range(4):
            U=np.linalg.qr(rng.normal(size=(m,m))+1j*rng.normal(size=(m,m)))[0]
            V=np.kron(I,U);check_state(V@T@dag(V))
    return q
for m in (2,3,4,5,7):
    J=np.ones((m,m))/m;I=np.eye(m)
    for s in np.linspace(0,1,21):
        X=(1-s)*I/m+s*J
        S=np.sqrt((1-s)/m)*(I-J)+np.sqrt((1+(m-1)*s)/m)*J
        q=audit(X,S)
        ck(q,(np.sqrt(1+(m-1)*s)+(m-1)*np.sqrt(1-s))**2/m**2)
    F=np.exp(2j*np.pi*np.outer(np.arange(m),np.arange(m))/m)/np.sqrt(m)
    for r in (1,2,m):
        w=rng.uniform(.1,1,r);w/=sum(w);w=np.pad(w,(0,m-r))
        X=(F*w)@dag(F);S=(F*np.sqrt(w))@dag(F)
        audit(X,S)
# Simultaneous relabeling and source phases preserve both marginal constraints and optimal code weight.
m=4;I=np.eye(m);J=np.ones((m,m))/m;s=.5
X=(1-s)*I/m+s*J;S=np.sqrt((1-s)/m)*(I-J)+np.sqrt((1+3*s)/m)*J
for perm in permutations(range(m)):
    U=I[:,perm]@np.diag(np.exp(1j*rng.uniform(-np.pi,np.pi,m)))
    ck(audit(U@X@dag(U),U@S@dag(U),False),(7+3*np.sqrt(5))/16)
# Coherent fixed-code state has exactly same uniform marginals as classical fixed-code mixture.
C=np.column_stack([np.kron(I[:,j],I[:,j]) for j in range(m)])
W=np.diag(np.outer([1,-1,1,-1],[1,-1,1,-1]).ravel())
for t in np.linspace(0,1,11):
    rho=C@((1-t)*I/m+t*J)@dag(C)
    ck(W@rho@dag(W),rho);ck(np.trace(C@dag(C)@rho),1)
    ck(np.einsum('ijkj->ik',rho.reshape(m,m,m,m)),I/m)
    ck(np.einsum('ijil->jl',rho.reshape(m,m,m,m)),I/m)
print(f'{count} assertions PASS; max equality residual {worst:.3e}')
