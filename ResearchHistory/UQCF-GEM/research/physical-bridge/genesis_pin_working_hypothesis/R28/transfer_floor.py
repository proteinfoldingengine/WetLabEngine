"""Author replay. Python 3 + NumPy. Labels are pointer first. Exact checks: exact_receiver_certificate.py."""
import numpy as np
from numpy.linalg import eigh, eigvalsh, norm
J=np.eye(3); z,x,u=J
k=np.kron
P=lambda v: np.outer(v,v.conj())
a=(z+x)/np.sqrt(2); b=(z+x+u)/np.sqrt(3)
C=np.column_stack([k(z,a),k(x,b),k(u,z)])
Y=k(J,z[:,None])
rows=np.array([[1/np.sqrt(2),0],[0,1/np.sqrt(3)],[-.5,-1/3]])
Q=np.linalg.qr(rows)[0]
E=C@Q
pre=E@E.T/2
A=k(J-P(z),J)@E
raw=A@A.T/np.trace(A@A.T)
old=np.einsum('aiaj->ij',raw.reshape(3,3,3,3))
W=7*raw/8+k(J,old)/24
K=k((J+P(a))/np.sqrt(2),J)
focus=K@raw@K.T
focus/=np.trace(focus)
B=k(J,P(u))
def ck(actual,target):
    assert norm(actual-target)<1e-12
def rest(A): return np.linalg.qr(A,mode='complete')[0][:,A.shape[1]:]
def unit(src,dst,L):
    H=np.column_stack([src,L])
    G=np.column_stack([dst,k(J,u[:,None])])
    U=G@H.T+rest(G)@rest(H).T
    ck(U.T@U,np.eye(9))
    ck(U@src,dst)
    ck(U.T@B@U,L@L.T)
    return U
p=lambda U,s: np.trace(B@U@s@U.T)/3
N=rest(C)
ck(eigvalsh(N.T@W@N)*24,np.array([0,0,5/28,3/14,5/21,3/7]))
h=(x-u)/np.sqrt(2)
L=np.column_stack([k(x,h),k(u,h),k(z,(z-x)/np.sqrt(2))])
U=unit(C,Y,L)
for s in [pre,raw,focus]: ck(p(U,s),0.)
ck(p(U,W),5/2016)
# Erase just the third bright output, preserving the entire original transfer.
r=k(u,u); l0=(np.eye(9)-P(r))@U; l1=np.outer(k(u,z),r)@U
ck(l0.T@l0+l1.T@l1,np.eye(9))
ck(l0@C,Y); ck(l1@C,0.0)
ck(p(l0,W)+p(l1,W),0.)
# Test the simple missing code direction first, then optimize the contrast.
v=np.sqrt([3,2,6])/np.sqrt(11)
V0=unit(E,Y@Q,np.column_stack([L[:,:2],C@v]))
print('simple direction: baseline %.12f unread %.12f'%(p(V0,raw),p(V0,W)))
N=rest(E)
vals,vecs=eigh(N.T@(W-raw)@N)
V=unit(E,Y@Q,N@vecs[:,:3])
ck(p(V,pre),0.)
assert p(V,raw)>p(V,W)>0
print('sharp unread minimum 5/2016; selected focus and no-writer zero')
print('encoded-only witness: baseline %.12f unread %.12f'%(p(V,raw),p(V,W)))
print('trace-two damping: complete silence; three original transfers intact')
# Analytic witness. Replace only n1 by 2h since <n1,2h>=1.
g=C@v+v[0]*k(z,2*h-a)
g/=norm(g)
Va=unit(E,Y@Q,np.column_stack([L[:,:2],g]))
ck(p(Va,raw),1/35)
print('explicit code-only witness: baseline %.12f unread %.12f'%(p(Va,raw),p(Va,W)))
assert p(Va,raw)>p(Va,W)
ck(p(Va,raw)-p(Va,W),1/7560)
