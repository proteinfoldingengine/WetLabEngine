import numpy as np
from itertools import permutations
rng=np.random.default_rng(815)
N=0; err=0.
def ck(a,b):
 global N,err
 e=float(np.max(np.abs(np.asarray(a)-np.asarray(b)))); N+=1; err=max(err,e)
 assert e<2e-10,e
def yes(x):
 global N
 N+=1; assert x

def check(X,H,r):
 m=len(X); d,V=np.linalg.eigh(X); S=(V*np.sqrt(np.maximum(d,0)))@V.conj().T
 # Remove harmless eigensolver noise at exact singular endpoints.
 S=(V*np.sqrt(np.where(d>1e-12,d,0)))@V.conj().T
 a=np.trace(S).real/m; L=V[:,d>1e-12]; PL=L@L.conj().T
 ck(np.diag(X),np.ones(m)/m); ck(np.diag(S),np.ones(m)*a)
 C=np.column_stack([np.kron(S[:,j],np.eye(m)[:,j]) for j in range(m)])
 ck(C.conj().T@C,np.eye(m)/m)
 Y=C@H@C.conj().T; T=Y.reshape(m,m,m,m)
 ck(np.einsum('ajbj->ab',T),X); ck(np.einsum('ajak->jk',T),np.eye(m)/m)
 ck(sum(T[j,j,j,j] for j in range(m)),m*a*a)
 yes(np.linalg.eigvalsh(Y)[0]>-2e-10); yes(np.linalg.matrix_rank(Y,tol=1e-9)==r)
 for j in range(m):
  B=a*S-np.outer(S[:,j],S[:,j].conj()); b=L.conj().T@B@L
  yes(np.linalg.eigvalsh(b)[0]>-2e-10); ck(B@PL[:,j],0)
  yes(np.linalg.matrix_rank(b,tol=1e-9)==L.shape[1]-1)
 PT=T.transpose(0,3,2,1).reshape(m*m,m*m)
 for j in range(m):
  for k in range(j+1,m):
   if abs(H[j,k])>1e-9:
    ck(X[j,k],0)
    f=np.kron(np.sqrt(m)*S[:,j],np.eye(m)[:,k]); g=np.kron(np.sqrt(m)*S[:,k],np.eye(m)[:,j])
    C2=np.column_stack([f,g]); block=C2.conj().T@PT@C2
    ck(np.linalg.eigvalsh(block),[-abs(H[j,k])/m,abs(H[j,k])/m])
    yes(np.linalg.eigvalsh(PT)[0]<-1e-9)
 W=np.diag([(-1)**(j+k) for j in range(m) for k in range(m)])
 ck(W@W,np.eye(m*m)); ck(W@(W@Y@W)@W,Y)
 ck(np.eye(m*m)@Y,Y)
 # Same-marginal alternative, not generally optimal.
 Z=np.kron(X,np.eye(m)/m); ck(sum(Z[j*m+j,j*m+j] for j in range(m)),1/m)
 yes(1/m<=m*a*a+1e-10)
 return m*a*a
for m in range(2,7):
 for s in (0.,.25,.5,.75,1.):
  X=((1-s)*np.eye(m)+s*np.ones((m,m)))/m
  q=check(X,np.eye(m),m)
  ck(q,(np.sqrt(1+(m-1)*s)+(m-1)*np.sqrt(1-s))**2/m**2)
  if s==0: check(X,np.ones((m,m)),1)
  else:
   # An attempted cross-memory coherence on an occupied edge violates sigma.
   yes(abs(X[0,1])>0)
 for _ in range(6):
  F=np.exp(2j*np.pi*np.outer(np.arange(m),np.arange(m))/m)/np.sqrt(m)
  p=rng.random(m); p[0]=0; p/=p.sum(); X=(F*p)@F.conj().T
  check(X,np.eye(m),m)
for b in (2,3):
 m=2*b
 for s in (.5,1.):
  X=np.kron(np.eye(2),((1-s)*np.eye(b)+s*np.ones((b,b)))/m)
  H=np.kron(np.ones((2,2)),np.eye(b)); check(X,H,b)
  for perm in (list(permutations(range(m))) if m==4 else [rng.permutation(m) for _ in range(12)]):
   perm=list(perm); phase=np.exp(2j*np.pi*rng.random(m))
   A=X[np.ix_(perm,perm)]*phase[:,None]*phase[None,:].conj()
   check(A,H[np.ix_(perm,perm)],b)
print(f'{N} checks passed; maximum equality residual {err:.3e}')
