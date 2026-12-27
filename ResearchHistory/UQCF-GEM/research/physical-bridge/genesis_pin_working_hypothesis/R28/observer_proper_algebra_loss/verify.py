import itertools
import numpy as np
from collections import Counter
n=4; I=np.eye(n); rho=np.diag([6,3,2,1])/12
edges=list(itertools.combinations(range(n),2)); rng=np.random.default_rng(5501)
counts=Counter(); gaps=[]; ratio=[]; tol=2e-12
for bits in itertools.product((0,1),repeat=len(edges)):
    adj=np.zeros((n,n)); groups=[{i} for i in range(n)]
    for (i,j),b in zip(edges,bits):
        if b:
            adj[i,j]=adj[j,i]=1
            a=next(g for g in groups if i in g); c=next(g for g in groups if j in g)
            if a is not c: groups.remove(a); groups.remove(c); groups.append(a|c)
    B=(4*I+adj)/16
    L=np.zeros((n*n,n*n))
    for X in (rho,B):
        C=np.kron(I,X)-np.kron(X.T,I); L+=C.T@C
    ev=np.linalg.eigvalsh(L); gamma=max(0,ev[1]); null=sum(abs(ev)<tol)
    assert null==len(groups); counts['graphs']+=1
    if len(groups)==1: counts['connected']+=1; gaps.append(gamma)
    else: counts['disconnected']+=1; assert gamma<tol
    for r in (1,2,3):
        for _ in range(8):
            Q,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
            P=Q[:,:r]@Q[:,:r].conj().T
            loss=sum(np.linalg.norm(P@X-X@P,'fro')**2 for X in (rho,B))
            direct=sum(np.linalg.norm(X-P@X@P-(I-P)@X@(I-P),'fro')**2 for X in (rho,B))
            bound=gamma*r*(n-r)/n
            assert abs(loss-direct)<tol and loss+tol>=bound
            counts['projection_tests']+=1
            if gamma>tol: ratio.append(loss/bound)
    if len(groups)>1:
        P=np.diag([int(i in groups[0]) for i in range(n)])
        assert sum(np.linalg.norm(P@X-X@P,'fro')**2 for X in (rho,B))<tol
        counts['zero_loss_witnesses']+=1
print(dict(counts)); print('connected gap range',min(gaps),max(gaps)); print('minimum sampled loss/bound',min(ratio))
# Exact spectrum-derived lower bound for a local M2 tensor I approximation.
lam=np.array([6,3,2,1])/12
print('rho squared distance to nearest repeated-pair Hermitian spectrum',sum((lam[::2]-lam[1::2])**2)/2)
