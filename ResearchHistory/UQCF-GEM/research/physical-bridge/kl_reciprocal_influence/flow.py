"""Test reciprocal and directed completions on the identical 27-dimensional stock space."""
from pathlib import Path
from contextlib import redirect_stdout
from hashlib import sha1
from io import StringIO
from itertools import product
import runpy
import numpy as np

if not __debug__:
    raise RuntimeError('Run with assertions enabled')
source = Path(__file__).resolve().parents[1]/'kl_correction_reference_reuse'/'response.py'
data = source.read_bytes()
assert sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest() == 'fc3623572f5104356d576b67b9bae53bce85b728'
with redirect_stdout(StringIO()):
    base = runpy.run_path(str(source))
I, D, S, G, ready, ket, lift, same = (base[k] for k in ('I','D','S','G','ready','ket','lift','same'))
A,B,C = [np.diag([int(s.count(3)==k) for s,e in D]) for k in (2,0,1)]
q = ket((3,3),0)
def sign(a): return (ket((3,3),1)+a*ket((3,3),2))/np.sqrt(2)
def p(a): return sum((1 if s[0]==3 else a)*ket(s,0) for s in S if s.count(3)==1)/2
def z(a): return sum(ket(s,1)+a*ket(s,2) for s in S if s.count(3)==1)/np.sqrt(8)
def swap(x,y): return I-np.outer(x-y,x-y)
def cycle(x,y,w): return I+np.outer(y-x,x)+np.outer(w-y,y)+np.outer(x-w,w)
def rank(X): return int(np.linalg.matrix_rank(X,1e-10))
def flows(L):
    # row = source, column = destination, Hilbert-Schmidt weight
    return np.array([[np.linalg.norm(j@L@i,'fro')**2 for j in (A,B,C)] for i in (A,B,C)])
def check(L,M,target,expected_rank,expected_leak):
    same(L@ready,M)
    same(L.T@L,I)
    assert rank(L-I)==5+rank(L@U.T-I)
    for g in G: same(L@g,g@L)
    F = flows(L)
    same(F,np.array(target))
    assert rank(L-I)==expected_rank
    for R in (A,B,C):
        same(np.linalg.svd((I-R)@L@R,compute_uv=False),np.linalg.svd(R@L@(I-R),compute_uv=False))
    assert rank(B@L@(I-B))==expected_leak
    same(np.linalg.svd(B@L@(I-B),compute_uv=False)[:expected_leak],1)
signs = list(product((1,-1),repeat=2))
projectors = [(I+a*G[0])@(I+b*G[1])/4 for a,b in signs]
for u,v in ((0,1),(1,0),(.6,.8),(.8,.6),(2**-.5,2**-.5),(2**-.5,-2**-.5)):
    M = lift(u,v)
    U = I-(ready-M)@(ready-M).T
    y = U@q
    R = B-M@M.T
    assert [rank(R@P) for P in projectors] == [0,1,1,1]
    residual = R@projectors[2]
    w = residual[:,np.argmax(np.linalg.norm(residual,axis=0))]
    w = w/np.linalg.norm(w)
    L = swap(q,z(1))@U
    H = cycle(sign(-1),w,z(-1))@L
    N = swap(p(1),sign(1))@U
    K = swap(p(-1),sign(-1))@N
    check(U,M,[[2,1,0],[1,7,4],[0,4,8]],5,5)
    check(L,M,[[2,1,0],[0,7,5],[1,4,7]],6,5)
    check(N,M,[[1,1,1],[2,7,3],[0,4,8]],6,5)
    check(H,M,[[1,2,0],[0,6,6],[2,4,6]],8,6)
    check(K,M,[[0,1,2],[3,7,2],[0,4,8]],7,5)
    for x,t in [(q,y),(y,z(1)),(z(1),q)]: same(L@x,t)
    same(np.linalg.matrix_power(L,6),I)
    assert rank(L-U)==1
    print('u,v %.6f %.6f   stock, directed, minus, high, low   currents'%(u,v),*[int(round(flows(V)[0,1]-flows(V)[1,0])) for V in (U,L,N,H,K)])
print('Signs (leaf,holder) ++,+-,-+,--. Free terminal dimensions 0,1,1,1.')
print('Rows are source and columns destination. Order 33, terminal, one duplicate.')
for label,V in [('stock',U),('directed',L),('minus',N),('high',H),('low',K)]:
    print(label,'rank(V-I)',rank(V-I),'terminal crossings',rank(B@V@(I-B)))
    print(np.rint(flows(V)).astype(int))
print('PASS. All nine ready columns, swaps, unitarity, cut singular spectra, full flow tables, cycle and ranks.')
