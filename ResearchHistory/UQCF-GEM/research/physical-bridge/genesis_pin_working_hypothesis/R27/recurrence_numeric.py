"""Independent 27-dimensional check. No reduced evolution used."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'R25'))
from four_arm import make_writer
import numpy as np
from scipy.linalg import expm
V,S,A,B=[np.array(m,dtype=complex) for m in make_writer()]
P=V@V.conj().T
W=[(S+i*1j*B+A)@V for i in (1,-1)]
def rho(m): return m@m.conj().T/3
def token(z): return np.trace(z.reshape(9,3,9,3),axis1=1,axis2=3)
def pointer(z): return np.trace(z.reshape(9,3,9,3),axis1=0,axis2=2)
def dist(z): return np.linalg.norm(z,ord='nuc')/2
R=rho(W[0])-rho(W[1])
u,v,w=8/9,1/24,5/72
r=np.sqrt(1-v)
res=[]
count=0
for a,b in [(1,1),(6,-11),(18,35),(9,-10),(16,-21),(1,2),(1,-1),(-3,2)]:
    K=a*P-b*A
    om=np.sqrt((a-b)**2+4*a*b*(1-v))
    for k in range(257):
        s=2*np.pi*k/(128*om)
        U=expm(-1j*s*K)
        D=U@R@U.conj().T
        res.extend([abs(np.trace(A@D)-4*a*v*w*np.sin(om*s)/om),dist(pointer(D))])
        if k%128==0:
            q=(-1)**(k//128)*np.exp(-1j*s*(a-b)/2)
            res.append(abs(np.trace(S@D)+4*u*w*q.imag/(u+w)))
        if k%128==64:
            q=(-1j)**(k//64)*np.exp(-1j*s*(a-b)/2)
            res.append(abs(np.trace(S@D)+4*u*w*(a+b)*q.imag/((u+w)*om)))
            if a==-b:
                res.append(dist(token(D)))
                res.append(abs(np.trace(A@(rho(U@W[0])-rho(W[0])))-2149/2592))
        if a==b==1:
            for z in W:
                assert dist(rho(U@U@z)-rho(z))<=8.1*r*dist(token(D))+1e-11
        count+=1
    # Exact partial reset, or a single-gap reset without a return.
    if (a,b) in [(1,1),(6,-11),(18,35),(9,-10)]:
        s={(1,1):np.pi/r,(6,-11):2*np.pi,(18,35):2*np.pi,(9,-10):2*np.pi}[a,b]
        U=expm(-1j*s*K)
        res.append(dist(token(U@R@U.conj().T)))
        for z in W:
            res.extend([abs(dist(token(rho(U@z)-rho(z)))-9440/42849),
                        np.linalg.norm(U@U@z-z)])
    if (a,b)==(16,-21):
        U=expm(-1j*np.pi*K)
        assert dist(token(U@R@U.conj().T))<1e-11
        res.append(np.linalg.norm(U@U@W[0]-W[0]))
    if (a,b)==(1,-1):
        U=expm(-1j*np.pi*K/om)
        residual=dist(token(rho(U@W[0])-rho(W[0])))
        doubled=dist(rho(U@U@W[0])-rho(W[0]))
        assert residual>0.88 and doubled>0.10
        print('exception: residual and doubled distance',residual,doubled)
    if (a,b)==(1,2):
        U=expm(-2j*np.pi*K/om)
        D=U@R@U.conj().T
        assert abs(np.trace(A@D))<1e-12
        print('single reset: token distance and doubled distance',
              dist(token(D)),dist(rho(U@U@W[0])-rho(W[0])))
        assert dist(token(D))>0.1 and dist(rho(U@U@W[0])-rho(W[0]))>0.1
assert max(res)<1e-11
print('PASS',count,'points, max absolute error',max(res))
