import numpy as np
from scipy.optimize import least_squares
p=np.sqrt([64/72,3/72,5/72])
V=p*np.array([[1,1,1],[1,1,-1],[1,1j,1],[1,1j,-1]])
G=V.conj()@V.T
b,a,r=abs(G[:3,3])
A0=abs(b-r*np.exp(-1j*np.angle(G[0,2])))**2*12
B0=(a-b)**2*72/20
d=np.sqrt([1-A0-B0,A0,B0])
rng=np.random.default_rng(2721)
for k in range(3):
 i,j=[l for l in range(3) if l!=k]
 def f(x):
    u=p*np.exp(1j*np.r_[0,x[:2]]);v=d*np.exp(1j*np.r_[0,x[2:]])
    m=np.vdot(p,u);n=np.vdot(p,v)
    return np.array([abs(m)**2-abs(G[i,j])**2,abs(n)**2-abs(G[i,3])**2,*[(z.real if r==0 else z.imag) for r in (0,1) for z in [np.vdot(u,v)*m*n.conjugate()-G[j,3]*G[i,j]*G[3,i]]]])*100
 best=100
 for _ in range(60):
    res=least_squares(f,rng.uniform(-np.pi,np.pi,4),gtol=1e-13,ftol=1e-14,xtol=1e-14)
    if res.cost<best: best=res.cost;y=np.angle(np.exp(1j*res.x))
    if best<1e-24:break
 Q=np.zeros_like(V)
 Q[i]=p
 Q[j]=p*np.exp(1j*np.r_[0,y[:2]])
 Q[3]=d*np.exp(1j*np.r_[0,y[2:]])
 for l in (j,3):
    Q[l]*=np.exp(1j*np.angle(G[i,l]/np.vdot(Q[i],Q[l])))
 signs=np.array([1,-1,-1,1])
 Q[k]=-signs[k]*(signs@Q)
 T=np.linalg.solve(V[[i,j,3]],Q[[i,j,3]])
 error=np.max(abs(Q.conj()@Q.T-G))
 assert error<1e-12 and np.max(abs(T.conj().T@T-np.eye(3)))<1e-11
 assert np.max(abs(V@T-Q))<1e-12
 assert np.max(abs(abs(Q[[i,j,3]])**2-[p**2,p**2,d**2]))<1e-14
 print('released',k,'Gram error',error,'populations',abs(Q[k])**2,'target',abs(Q[3])**2)
