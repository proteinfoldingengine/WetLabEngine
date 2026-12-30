"""FGPCO: frozen coordinate verification; NumPy, no dynamics."""
import numpy as np
from numpy.linalg import cholesky, eigvalsh, norm, qr
from math import sqrt
from itertools import product
EPS=1e-9
W=np.array([[1,.8,.5,1/3,1/3],[.8,1,.4,1/3,1/3],
 [ .5,.4,1,1/3,1/3],[1/3,1/3,1/3,1,1/9],[1/3,1/3,1/3,1/9,1]])
GS=(1j/3,-1j/3,(3+4j)/15,(3-4j)/15,
 (-1+1j*sqrt(99))/30,(-1-1j*sqrt(99))/30)
ZS=(1,-1,1j,-1j,(3+4j)/5,(3-4j)/5,(-4+3j)/5,(-4-3j)/5)
def adj(x): return x.conj().T
def outer(x,y): return np.outer(x,y.conj())
def close(a,b): assert np.max(np.abs(a-b))<EPS
def proj(x): return outer(x,x)
def check(g,z,swap):
 G=np.sqrt(W).astype(complex); G[3,4]=g; G[4,3]=g.conjugate()
 close(abs(G)**2,W); assert eigvalsh(G)[0]>EPS
 X=adj(cholesky(G)); close(adj(X)@X,G)
 a=qr(X[:,:3])[0]; A=a@adj(a); H=np.eye(5)-A
 pair=X[:,[4,3] if swap else [3,4]]
 rb=A@pair[:,0]; close(rb,A@pair[:,1])
 q=norm(rb)**2; r=rb/sqrt(q)
 hb,hz=(H@pair).T; d=hb-hz; v=hb-d*np.vdot(d,hb)/np.vdot(d,d)
 v=v/norm(v)
 U=A+z.conjugate()*H
 close(adj(U)@U,np.eye(5)); Y=U@X
 close(adj(Y)@Y,G); close(Y[:,:3],X[:,:3]); close(U@r,r)
 # all internal cyclic projector traces follow from complex Gram; check triples
 for i,j,k in product(range(5),repeat=3):
  close(np.trace(proj(Y[:,i])@proj(Y[:,j])@proj(Y[:,k])),
        np.trace(proj(X[:,i])@proj(X[:,j])@proj(X[:,k])))
 E=proj((r+v)/sqrt(2)); F=proj((r+1j*v)/sqrt(2))
 for x in pair.T:
  h=H@x; y=U@x
  close(proj(y),q*proj(r)+proj(h)+sqrt(q)*(z*outer(r,h)+z.conjugate()*outer(h,r)))
  close(np.vdot(y,A@y),q)
  close(np.vdot(y,E@y)-np.vdot(x,E@x),sqrt(q)*np.real((z-1)*np.vdot(h,v)))
  close(np.vdot(y, U@E@adj(U)@y),np.vdot(x,E@x))
  close((proj(y)+proj((A-z.conjugate()*H)@x))/2,q*proj(r)+proj(h))
  if abs(z-1)>EPS:
   assert max(abs(np.vdot(y,E@y)-np.vdot(x,E@x)),abs(np.vdot(y,F@y)-np.vdot(x,F@x)))>EPS
   assert norm(proj(y)-proj(x))>EPS
  # a fixed block-diagonal effect is phase blind
  close(np.vdot(y,A@y),np.vdot(x,A@x))
 # both fixed quadratures answer neutral across all phase choices
 for E0 in (E,F):
  close(np.vdot(U@pair[:,0],E0@U@pair[:,0]),np.vdot(U@pair[:,1],E0@U@pair[:,1]))
for g,z,s in product(GS,ZS,range(2)): check(g,z,s)
print("six strict original Gram completions; eight phases; two label orders")
print("96 cases; 192 target checks; 12000 cyclic trace checks")
print("fixed-A, full complex Gram, neutral quadratures, co-rotation and opposite phase mixture PASS")
