"""One-use support, stationary saturation, and static finite-dimensional obstruction."""
from shared import replay
import numpy as np
z=replay()
S,D,I,G,ready,ket,lift,same=[z[k] for k in ('S','D','I','G','ready','ket','lift','same')]
dag=lambda M:M.conj().T
project=lambda A:A@dag(A)
def trace(a):return float(np.trace(a).real)
def chart_product(M):
    return np.einsum('ati,btj->abij',M,M.conj())
def check_channel(u,v):
    M=lift(u,v)
    F=M.reshape(9,3,9)
    # Gram over the 81 chart-output and input pairs.
    X=F.transpose(0,2,1).reshape(81,3)
    J=project(X)/9
    same(chart_product(F).transpose(0,2,1,3).reshape(81,81)/9,J)
    small=dag(X)@X/9
    same(small,np.array([[4.,0,0],[0,2.5,.5],[0,.5,2.5]])/9)
    same(np.linalg.eigvalsh(J),np.r_[np.zeros(78),[2/9,3/9,4/9]])
    # An exact larger implementation with the same one-use chart channel.
    big=np.zeros((9,19,9))
    big[:,:3]=F
    same(chart_product(big),chart_product(F))
    # Equal inward / outward block size measured by squared Hilbert-Schmidt norm.
    U=I-project(ready-M)
    term=[i for i,(s,e) in enumerate(D) if 3 not in s]
    other=[i for i in range(len(D)) if i not in term]
    incoming=U[np.ix_(term,other)]
    outgoing=U[np.ix_(other,term)]
    for block in [incoming,outgoing]:
        same(np.linalg.svd(block,compute_uv=False),np.r_[np.ones(5),np.zeros(7)])
for u,v in [(1,0),(0,1),(3/5,4/5),(4/5,3/5),(2**-.5,2**-.5),(2**-.5,-2**-.5)]:
    check_channel(u,v)
print('All six archived parameters: normalized Choi spectrum (4,3,2)/9 plus zeros.')
print('Available tag dimensions 3 and 19: identical one-use chart channels, occupied dimension 3.')
print('Terminal cut of the archived reflection: five unit singular values in each direction.')
U=z['U']
# Use aligned, normalized vectors for the two damaged histories and their corrected images.
A=np.stack([ket(s,0) for s in ((3,1),(1,3))],axis=1)
Y=U@A
b=ket((1,1),0).reshape(-1,1)
B=np.column_stack([b,Y])
same(dag(A)@B,0)
same(U@b,b)
same(U@Y,A)
same(dag(B)@B,np.eye(3))
P=project(B)
# One stationary pure state per history and an incoherent control.
phi=(A+Y)/np.sqrt(2)
same(U@phi,phi)
same(dag(phi)@phi,np.eye(2))
rho=(project(b)+2*project(phi))/5
dephased=(project(b)+project(A)+project(Y))/5
for state in (rho,dephased):
    same(trace(state),1)
    assert np.min(np.linalg.eigvalsh(state))>-1e-12
    same(U@state@dag(U),state)
    same(dag(B)@state@B,np.eye(3)/5)
    same(trace(project(A)@state),2/5)
    same(trace(P@state),3/5)
assert np.linalg.matrix_rank(rho,tol=1e-10)==3
assert np.linalg.matrix_rank(dephased,tol=1e-10)==5
print('Stationary coherent and dephased examples: common AA weight 3/5; conditional tags I_3/3.')
print('Damaged input weight 2/5 = corrected nonblank weight 2/5.')
# A chart already fixed at AA with uniform tag is not the globally stationary example.
fixed_chart=P/3
same(trace(P@U@fixed_chart@dag(U)),1/3)
same(np.sum(np.abs(np.linalg.eigvalsh(U@fixed_chart@dag(U)-fixed_chart)))/2,2/3)
print('Wholly AA and uniform tags: trace distance to its unitary image 2/3.')
# Existing BB blank terminal is a fixed direction. This is a static code.
partner=ket((2,2),0).reshape(-1,1)
code=np.column_stack([(b+partner)/np.sqrt(2),phi])
same(dag(code)@code,np.eye(3))
same(U@code,code)
same(dag(B)@code,np.eye(3)/np.sqrt(2))
print('Stationary three-dimensional code: projection onto AA is I_3/sqrt(2).')
print('PASS')
