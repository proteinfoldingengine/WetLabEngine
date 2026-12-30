"""Numerical cross-check for F16 participation frontier. Python 3 + NumPy."""
import numpy as np
from itertools import product
assert __debug__
rng=np.random.default_rng(198)
angles=np.arctan2([0,5,3,4,12,1],[1,12,4,3,5,0])
tests=0
for k in (1,2,3,4):
    n,C=6+2*k,8+2*k
    V=np.zeros((n,6))
    V[:3]=np.array([np.cos(angles),np.sin(angles),np.ones(6)])/np.sqrt(2)
    for a,x in product([0,.25,.5,1],np.arange(1,33)/32):
        for mode in ('sharp','random','high'):
            T=np.zeros((n,n))
            prev=x
            for i in range(k):
                coupling=prev*(a if i==k-1 else 1)
                v=coupling**2
                if mode=='random':
                    v+=rng.random()*(x-v)
                if mode=='high':
                    v=x
                idx=5+2*i
                T[idx:idx+2,idx:idx+2]=[[1,coupling],[coupling,v]]
                prev=v
            T[:5,:5]=np.diag([1+x,1+2*x-v,1,x-v,1-x])
            T[-1,-1]=C-np.trace(T)
            T/=C
            assert abs(np.trace(T)-1)<1e-13 and np.linalg.eigvalsh(T)[0]>-1e-13
            scores=np.diag(V.T@T@V)-1/C
            assert abs(min(scores)-x/(2*C))<1e-13
            ratio=max(scores)/min(scores)
            limit=2-a*a*x**(2**k-1)
            assert 1-1e-11<=ratio<=limit+1e-11
            if mode=='sharp':
                assert abs(ratio-limit)<1e-11
            if mode=='high':
                assert abs(ratio-1)<1e-11
            tests+=1
print(tests,'full matrix eigenvalue, trace, projected score and ratio checks passed')
