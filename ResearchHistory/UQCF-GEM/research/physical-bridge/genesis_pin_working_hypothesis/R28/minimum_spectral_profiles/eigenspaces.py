"""Independent coordinate/eigenspace diagnostic, never the proof."""
import numpy as np
from itertools import combinations
assert __debug__
p=(13+np.sqrt(65))/26
s=1/(3*p)
A=np.array([[1,0,0],[2,1,0],[1,0,1],[1,1j,1j],[1,-1j,1j]]).T
A=A/np.linalg.norm(A,axis=0)
W=abs(A.conj().T@A)**2
tol=1e-9
def profiles(V,w):
    w=np.array(w,dtype=float)
    assert min(w)>0
    F=(V*(w/w.sum()))@V.conj().T
    l,U=np.linalg.eigh(F)
    prob=abs(U.conj().T@V)**2
    starts=np.r_[0,1+np.where(np.diff(l)>tol)[0]]
    return np.add.reduceat(prob,starts,axis=0)
def same(P):
    return {(i,j) for i,j in combinations(range(5),2) if max(abs(P[:,i]-P[:,j]))<tol}
for d in (3,4,5):
    if d==5:
        V=np.linalg.cholesky(np.sqrt(W)).T
        assert same(profiles(V,[1]*5))=={(3,4)}
    else:
        V=np.zeros((d,5),complex)
        V[0,:3]=np.sqrt(p)
        # Triangle sides 2,5,6 fix the phases independently.
        a=np.exp(1j*np.arccos((36-4-25)/20))
        V[1,:3]=np.sqrt(1-p)*np.array([1,a,-(2+5*a)/6])
        V[0,3:]=np.sqrt(s)
        if d==3:
            phase=np.arcsin(np.sqrt(2/(9*s*(1-s))))
            V[2,3:]=np.sqrt(1-s)*np.exp(1j*np.array([phase,-phase]))
        else:
            V[2,3:]=np.sqrt(2/3-s)
            V[3,3:]=np.array([1,-1])/np.sqrt(3)
        for t in (0.25,1.,10.5,23.):
            assert same(profiles(V,[2,5,6,t,t]))=={(0,1),(0,2),(1,2),(3,4)}
        assert (0,1) not in same(profiles(V,[3,5,6,1,1]))
    assert np.linalg.matrix_rank(V)==d
    assert abs(abs(V.conj().T@V)**2-W).max()<tol
    print("Eigenspace diagnostic: rank",d,"pass.")
# Reject individual eigenvectors as profiles for a twofold eigenvalue.
B=np.eye(2)[:,[0,1,0,1,0]]
assert len(same(profiles(B,[1,1,1,2,1])))==10 and len(same(B))<10
print("Repeated eigenvalue control: whole-block tie restored.")
