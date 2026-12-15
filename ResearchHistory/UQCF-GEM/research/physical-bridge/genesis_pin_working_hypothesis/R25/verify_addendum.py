"""Independent checks of a proposed addendum to Genesis Pin R24.
Python 3, NumPy, SciPy, SymPy. Does not import the reviewed script.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.linalg import expm
import sympy as sp
from itertools import product
if not __debug__: raise RuntimeError('Enable assertions')
def ck(x,y=0):
    np.testing.assert_allclose(x,y,rtol=0,atol=2e-12)
# On token A (row-major), pointer r: contractions (Ar)_z and Tr(A)r_z.
eye=np.eye(3)
z,x,u=eye
U=np.eye(27).reshape(3,3,3,27)
w=sum(U[0,j,j]-11*U[j,j,0]/3 for j in range(3))
V=np.vstack([(np.outer(eye[j],eye[i])+7*(i==j)*eye/3)/np.sqrt(24)
             for i,j in product(range(3),repeat=2)])
ck(w@V,-np.sqrt(24)*z)
P=V@V.T
T=np.kron(np.eye(9)-np.outer(eye.flatten(),eye.flatten())/3,eye)
D=T@(np.eye(27)-P)
ck(V.T@T@V,eye/9)
ck(w@(U[2,1,0]-U[0,1,2]))
# Exact rank over Gaussian rationals via characteristic-zero elimination.
cols=[]
for raw in product([0,1,sp.I,-1],repeat=3):
    if not any(raw):continue
    q=sp.Matrix(raw)
    n=(q.H*q)[0]
    A=6*q*q.H-n*sp.eye(3)
    K=n*sp.eye(3)+q*q.H
    for j in [1,2]:
        cols.append(sp.kronecker_product(A.reshape(9,1),K[:,j]))
M=sp.Matrix.hstack(*cols)
W=sp.Matrix([int(round(3*v)) for v in w])
assert W.T*M==sp.zeros(1,M.cols)
rank=M.to_DM().rank()
assert rank==26
ck(np.linalg.norm(P@w)**2,24)
ck(np.linalg.norm(w)**2,36)
print('Exact resolved span rank:',rank,'squared intact fraction of missing line: 2/3')
# Test the entire map after a click on all matrix units.
def mapcheck(A,prob):
    ck(A.conj().T@A,prob*eye)
    for r,s in product(eye,repeat=2):
        X=np.outer(r,s)
        y=(A@X@A.conj().T).reshape(9,3,9,3)
        ck(np.einsum('aiaj->ij',y),prob*(3*np.trace(X)*eye-X)/8)
    ck(np.trace(A.reshape(9,3,3),axis1=1,axis2=2))
for t in np.linspace(0,6*np.pi,41):
    mapcheck(D@expm(1j*t*T)@V,256/729*np.sin(t/2)**2)
    # New model with fixed, jointly present terms. Read only at final s=t.
    A=D@expm(-1j*t*(P+T))@V
    ck(A,-3j*np.exp(-1j*t)*np.sin(t/3)*D@T@V)
    mapcheck(A,64/81*np.sin(t/3)**2)
print('All nine input matrix units, 41 parameter values, two protocols: PASS')
ck(np.einsum("aibi->ab",P.reshape(9,3,9,3)),8/3*np.outer(eye.flatten(),eye.flatten())/3+T[::3,::3]/24)
for t in np.linspace(0,3*np.pi,25):
    c,s=np.cos(t/3),np.sin(t/3)
    for phi in [np.pi/2,np.pi/4,1.2]:
        states=[]
        for sign in [1,-1]:
            delta=np.exp(1j*sign*phi)-1
            Wphi=V+delta*T@V
            psi=Wphi.reshape(9,9)/np.sqrt(3)
            states.append([psi@psi.conj().T,psi.conj().T@psi])
            A=D@expm(-1j*t*(P+T))@Wphi
            coeff=delta*c-3j*s
            ck(A,np.exp(-1j*t)*coeff*D@T@V)
            mapcheck(A,64/729*abs(coeff)**2)
        ck(states[0],states[1])
        diff=64/729*(abs((np.exp(1j*phi)-1)*c-3j*s)**2-abs((np.exp(-1j*phi)-1)*c-3j*s)**2)
        ck(diff,-128/243*np.sin(2*t/3)*np.sin(phi))
print('Opposite-phase contrast and matched initial marginals: PASS')
print('At s=3pi/4, phase +/- pi/2:',160/729,544/729,'gap',128/243)
