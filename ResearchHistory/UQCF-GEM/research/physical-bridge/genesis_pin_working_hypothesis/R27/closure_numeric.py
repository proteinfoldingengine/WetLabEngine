"""Full-space replay of the balanced generator and matched controls."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'R25'))
from four_arm import make_writer
import numpy as np
from scipy.linalg import expm
V,S,A,B=[np.array(m,dtype=complex) for m in make_writer()]
P=V@V.conj().T
def f(z): return -1j*(P@z-z@P)
def g(z): return 1j*(A@z-z@A)
def l(z): return f(z)+g(z)
def pop(z): return np.trace(A@z)
def phase(z): return np.trace(origin@z)
def back(z): return l(g(l(z)))
def mixed(z): return l(l(l(z)))-f(f(f(z)))
start=[m@m.conj().T/3 for m in ((S+A+sign*1j*B)@V for sign in (1,-1))]
origin=start[0]-start[1]
res=[]
eps=1/8
for theta in list(np.arange(128)*np.pi/64)+[2*np.arctan(1/7)]:
    U=expm(-1j*(P-A)*theta/np.sqrt(23/24))
    plus,minus=[U@m@U.conj().T for m in start]
    d=plus-minus
    X=np.kron(np.trace(d.reshape(9,3,9,3),axis1=1,axis2=3),np.eye(3)/3)
    c=pop(d)
    res.extend([phase(g(d))+5*c/54,pop(f(g(d)))+23*c/12,
                pop(l(l(d)))+23*c/6,phase(back(d))-115*c/324,
                pop(l(back(d)))-529*c/72])
    sig=[(1-eps)*np.eye(27)/27+eps*m for m in (plus,minus)]
    tau=[sig[0]-eps*X/2,sig[1]+eps*X/2]
    for m in sig+tau:
        assert np.linalg.eigvalsh(m)[0]>0
    ctrl=tau[0]-tau[1]
    res += [phase(g(ctrl))-eps*phase(g(d)),pop(f(g(ctrl)))-eps*pop(f(g(d))),
            phase(back(ctrl))-eps*(phase(back(d))-phase(back(X)))]
    if abs(np.sin(theta))>1e-8:
        assert abs(phase(back(X)))>1e-10
    if theta==np.pi/2:
        res.append(phase(back(d)))
        assert np.linalg.norm(X)>1e-5 and abs(phase(back(ctrl)))>1e-7
    if theta==2*np.arctan(1/7):
        res.append(phase(mixed(d)))
        assert abs(phase(mixed(X)))>1e-7
assert max(map(abs,res))<1e-12
print("PASS 129 phases, max absolute residual",max(map(abs,res)))
