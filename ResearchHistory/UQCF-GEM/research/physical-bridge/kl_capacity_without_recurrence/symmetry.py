"""One leaf, three holders, exact S3-covariant witness with dimension-4 complement."""
from itertools import permutations
from pathlib import Path
import sys
import numpy as np
if not __debug__:raise RuntimeError('Run without -O')
from shared import chart
sys.path.insert(0,str(chart))
import atomic
L=range(3); sets=[frozenset(i for i in L if m>>i&1) for m in range(1,8)]
e=np.eye(3); b=np.ones(3)
two=np.eye(2)
# Coordinates for the standard representation on the plane perpendicular to b.
R=np.column_stack([(e[0]-e[1])/np.sqrt(2),(e[0]+e[1]-2*e[2])/np.sqrt(6)])
V=np.zeros((12,7))
for a,X in enumerate(sets):
    for j in X:
        rows=[(0,1) if i in X else (0,) for i in L]
        for i in sorted(X-{j}):
            d=atomic.atomic((-1,0),rows,i,1)
            rows=d['after']
        assert {i for i,y in enumerate(rows) if 1 in y}=={j}
        if len(X)==2:
            i,=X-{j}; k,=set(L)-X
            w=(3*e[j]-b)/np.sqrt(6)
            v=(e[i]-e[k])/np.sqrt(2)
            tag=np.r_[0,0,R.T@(w+v)/np.sqrt(2)]
        else:tag=np.r_[two[int(len(X)==3)],0,0]
        V[4*j:4*(j+1),a]=tag/np.sqrt(len(X))
def check(x):assert np.max(abs(x))<1e-12
check(V.T@V-np.eye(7))
for perm in permutations(L):
    P=np.eye(3)[:,perm]
    G=np.eye(4);G[2:,2:]=R.T@P@R
    F=np.eye(7)[:,[sets.index({perm[i] for i in X}) for X in sets]]
    check(np.kron(P,G)@V-V@F)
print('One leaf with three holders. Legal descendants, 7 orthonormal columns, all 6 exchange symmetries, 4 auxiliary dimensions: PASS')
