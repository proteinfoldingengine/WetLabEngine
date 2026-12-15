import numpy as np
from math import sqrt
from itertools import permutations
I=np.eye(3,dtype=complex); z,x,u=I
P=lambda a:np.outer(a,a.conj()); dg=lambda a:a.conj().T
F=[I/sqrt(3),np.diag([1,-1,0])/sqrt(2),np.diag([1,1,-2])/sqrt(6)]
for a,b in ((0,1),(0,2),(1,2)):
 H=np.outer(I[a],I[b]);F.extend([(H+dg(H))/sqrt(2),1j*(H-dg(H))/sqrt(2)])
F=np.array(F)
op=lambda M:np.einsum('aij,ij->a',F.conj(),M)
token=lambda q:op((2*P(q)-I/3)/sqrt(3))
Gs=[]
for k in range(3):
 a,b=[j for j in range(3) if j!=k]
 g=(np.kron(op(np.outer(I[a],I[k])),I[b])-np.kron(op(np.outer(I[b],I[k])),I[a]))/sqrt(2)
 Gs.append(P(g))
H=sum(np.kron(Gs[k],I-P(I[k])) for k in range(3));R=np.eye(81)-2*H
C0=np.array([[9,-sqrt(12)],[-sqrt(12),5]])/14
n=sum(I)/sqrt(3)
checks=0;err=0.
def ck(a,b):
 global checks,err
 e=float(np.max(np.abs(np.asarray(a)-np.asarray(b))));assert e<1e-10,e
 checks+=1;err=max(err,e)
ck(H@H,H);ck(dg(R)@R,np.eye(81))
trT=lambda r:np.einsum('aiaj->ij',r.reshape(9,9,9,9))
trTB=lambda r:np.einsum('aiaj->ij',r.reshape(27,3,27,3))
rng=np.random.default_rng(20261214)
for i,j,d in permutations(range(3)):
 B=np.column_stack([np.kron(I[i],n),np.kron(I[j],I[d])]); r=B@C0@dg(B)
 # Invariant subspace B-plane x,z x n plus all B x d.
 plane=I-P(I[j]); A=np.column_stack([np.kron(I[k],n) for k in (i,d)]+[np.kron(I[k],I[d]) for k in range(3)])
 for trial in range(8):
  t=.5 if trial==0 else rng.uniform(.01,.99);phi=0 if trial==0 else rng.uniform(0,2*np.pi)
  q=sqrt(t)*I[i]+np.exp(1j*phi)*sqrt(1-t)*I[d]
  K=(I+P(q))/sqrt(2); W=np.kron(token(q)[:,None],np.kron(K,I));Ri=np.kron(np.eye(27)-2*Gs[i],I)
  ck(dg(W)@W,np.kron(K@K,I))
  ck(R@W@A,Ri@W@A)
  # A single same-history reference retained through several new selected weak events.
  rcur=r.copy()
  for depth in range(1,5):
   before=W@rcur@dg(W); after=R@before@dg(R)
   ck(after,Ri@before@dg(Ri));ck(trTB(after),trTB(before))
   nxt=trT(after); Q=np.linalg.qr(A)[0];ck(nxt,Q@dg(Q)@nxt@Q@dg(Q))
   jpop=lambda a:np.trace(np.kron(P(I[j]),I)@a).real
   ck(jpop(nxt),jpop(rcur)*(.5)*(1-4*t*(1-t)/3))
   # quiet vs idle: same contact applies, no extra measurement on C.
   if i==1 and j==2 and d==0 and trial==0:
    prob=np.trace(before).real; gain=np.trace(np.kron(P(I[d]),I)@(nxt-trT(before))).real
    print('depth',depth,'cumulative ray density',prob,'j mass',jpop(nxt),'incremental conditional gain',gain/prob)
   rcur=nxt
print('checks',checks,'max residual',err)
