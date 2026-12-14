import numpy as np
from scipy.optimize import root
rng=np.random.default_rng(44)
t=-np.arctan(np.sqrt(2))/(2*np.pi);s=-.125
def mat(v):
 d,x,y=v;k=x+1j*y
 return np.array([[a+d,f+k,g,0],[f+k.conjugate(),b+S-d,h,0],[g,h,c+d,k],[0,0,k.conjugate(),w+S-d]])
def fun(v):return (np.linalg.eigvalsh(mat(v))-Z)[:3]
def draw(n):return np.sort(rng.choice(np.arange(-4,5),n,replace=False))
for _ in range(30000):
 P=draw(3);X=draw(3)+t;M=draw(2);N=draw(2)-t
 D=N.sum()-M.sum();d1=X.sum()-P.sum()-D;d2=D-d1
 if abs(d2-d1)>min(np.ptp(P)+np.ptp(X),np.ptp(M)+np.ptp(N)):continue
 u=(np.sum((N-d1)**2)-M@M-(d2-d1)**2)/(2*(d2-d1));v=M.sum()-u;u,v=v,u
 m2=u*v-np.prod(M)
 if m2<=0:continue
 q=-np.array([np.prod(p-X+d1)/np.prod(p-P[P!=p]) for p in P])/(d2-d1)
 if min(q)<=0:continue
 r=np.sqrt(q);j=np.cross(r,[1,0,0]);j/=np.linalg.norm(j);l=np.cross(r,j)
 ang=rng.random()*6.28
 R=np.array([j*np.cos(ang)+l*np.sin(ang),r,l*np.cos(ang)-j*np.sin(ang)])
 (a,f,g),(_,b,h),(_,_,c)=(R*P)@R.T
 for zz in range(8):
  Z=draw(4)+s;J=draw(2)-s;S=J.sum()-M.sum();w=Z.sum()-P.sum()-2*S
  sol=root(fun,[S/2+rng.normal(),rng.normal(),rng.normal()])
  if max(abs(fun(sol.x)))>1e-8:continue
  d,x,y=sol.x;k=abs(x+1j*y);m=np.sqrt(m2)
  n2=(u+d)*(v+S-d)-np.prod(J)
  if (m-k)**2+1e-5<n2<(m+k)**2-1e-5:
   print(P,X-t,M,N+t,Z-s,J+s,ang,sol.x,u,v,m,n2,mat(sol.x));quit()
