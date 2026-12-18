import numpy as np
from scipy.optimize import least_squares
p=np.sqrt([64/72,3/72,5/72])
V=p*np.array([[1,1,1],[1,1,-1],[1,1j,1],[1,1j,-1]])
G=V.conj()@V.T
b,a,r=abs(G[:3,3])
A0=abs(b-r*np.exp(-1j*np.angle(G[0,2])))**2*12
B0=(a-b)**2*72/20
d=np.sqrt([1-A0-B0,A0,B0])
rng=np.random.default_rng(2724)
def state(x,k,l):
 i,j=[m for m in range(3) if m!=k]
 Q=np.zeros_like(V);Q[i]=p;Q[j]=p;Q[3]=d
 Q[k,l]=p[l]; Q[k,[m for m in range(3) if m!=l]]=np.sqrt(1-p[l]**2)*np.array([np.cos(x[6]),np.sin(x[6])])
 Q[[j,k,3],1:]*=np.exp(1j*x[:6].reshape(3,2))
 return Q
pairs=np.triu_indices(4,1)
def fun(x,k,l):
 Q=state(x,k,l)
 H=Q.conj()@Q.T
 return np.r_[abs(H[pairs])**2-abs(G[pairs])**2,(H[0,1]*H[1,2]*H[2,0]+H[0,2]*H[2,3]*H[3,0]).imag]*100
from itertools import combinations
def angle(Q):
 H=Q.conj()@Q.T
 return np.angle([H[i,j]*H[j,k]*H[k,i] for i,j,k in combinations(range(4),3)])
for k in (2,0,1):
 for l in range(3):
  best=0
  for it in range(65):
   x=rng.uniform(-np.pi,np.pi,7)
   if it%2:x[6]=np.arccos(np.delete(p,l)[0]/np.sqrt(1-p[l]**2))
   f=least_squares(fun,x,args=(k,l),gtol=1e-12,xtol=1e-14,max_nfev=140)
   h=state(f.x,k,l); ang=angle(h)
   if f.cost>1e-20 or ang[0]*ang[1]>=0:continue
   sv=np.linalg.svd(f.jac,compute_uv=False)[-1]
   if sv>best:best=sv;y=f.x
   if best>.02:break
  if best:print(k,l,best,repr(y.tolist()),flush=True)
