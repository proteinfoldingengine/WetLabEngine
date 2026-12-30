"""Direct 27D floating-point control adapted from ../silence_discrepancy/crosscheck.py."""
if not __debug__: raise RuntimeError("Enable assertions")
import numpy as np
from itertools import combinations
from numpy import sqrt,kron
import numpy.linalg as la
a,b=9/14,5/14
eta=1/sqrt(3);k=1.5/eta;tau=2*eta*sqrt(a*b);z=.026771585230204;h=-.123212149625631;y=.005748243824637;s=sqrt(z);r=sqrt(a-z)
t=k*z/r; w=sqrt(b-k*k*z-t*t)
O=sqrt(1+y*y); T=tau+(s/2-y*(r+eta*t))*h
E=(t+eta*r+(k-eta)*s*y)/O; d=w*w+E*E
p=sqrt(d*(1-O*O*h*h)-T*T)
q=(w*T-E*p)/d; l=(E*T+w*p)/(d*O)
g,j2=y*h,-y*l
k12=(r+eta*t)*g+(eta-k)*s*j2+w*q
f=2*a-41*z-22*t*t-h*h-q*q-j2*j2;c=sqrt((a-f)/(1-2*f));m=sqrt((b-f)/(1-2*f))
b1,b2,b3=np.eye(3)
v0=np.array([1j*sqrt(f)*m,sqrt(1-f)*c]);v3=np.array([1j*sqrt(f)*c,-sqrt(1-f)*m]);n=1.5*w;j=(eta-1.5*k)*s
rows=np.array([np.outer(b2,v0.conj()),[[r,0],[0,s],[0,0]],[[0,g],[h,0],[0,0]],np.outer((n*b2-j*b3)/sqrt(n*n+j*j),v3.conj()),[[0,l],[j2,0],[q,0]],[[t,0],[0,-k*s],[0,w]]])@np.diag([1/sqrt(a),1/sqrt(b)])
# Reorder pointer basis z to front
M=rows[:,[2,0,1],:].transpose(0,2,1).reshape(6,6)
I=np.eye(3)
basis=[I/sqrt(3),np.diag([1,-1,0])/sqrt(2),np.diag([1,1,-2])/sqrt(6)]
rays=list(I)
for v,u in combinations(I,2):
 B=np.outer(v,u);basis.extend([(B+B.T)/sqrt(2),1j*(B-B.T)/sqrt(2)])
 rays.extend((v+ph*u)/sqrt(2) for ph in (1,-1,1j,-1j))
ops=np.array([sqrt(8/3)*basis[0]]+[f/sqrt(24) for f in basis[1:]])
V=np.stack([kron(ops[:,y,x],np.ones(3)/sqrt(3) if x==1 else I[0]) for x in (1,2) for y in range(3)],axis=1)
def pull(m,H):return np.einsum('abcb->ac',(m.conj().T@H@m).reshape(2,3,2,3))
def effect(v):
 x=np.einsum('kij,ij->k',np.array(basis).conj(),6*np.outer(v,v.conj())-I)/(3*sqrt(3));return 18*V.conj().T@kron(np.outer(x,x.conj()),I)@V
G=V.conj().T@V
assert la.matrix_rank(M)==6 and la.norm(pull(M,G)-np.eye(2))<1e-12
H=np.array([effect(v)for v in rays])
assert len(H)==15
for b0 in (-sqrt(3)/7,-3/7):
 B=np.array([[a,b0],[b0,b]])
 assert max(abs(np.trace(B@(pull(M,Hj)-pull(np.eye(6),Hj)))) for Hj in H)<1e-12
 assert abs(np.trace(G[:3,:3]@(M@kron(B,np.diag([1,0,0]))@M.conj().T)[:3,:3]))<1e-12
for ix in (3,7):
 for i in (ix,ix+2):
  assert la.norm(pull(M,H[i]-H[i+1]))<1e-12
K=(pull(M,H[11]-H[12])-1j*pull(M,H[13]-H[14]))/3
assert la.norm(K-np.array([[0,k12],[tau-k12,0]])/sqrt(a*b))<1e-12
print('NumPy 27D cross-check passed at 1e-12 for 30 comparisons, Gram, nulls, full signed matrix prediction and zero response. Rank six.')
