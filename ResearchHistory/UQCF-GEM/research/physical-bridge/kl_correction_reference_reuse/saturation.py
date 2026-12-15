"""Does the *same* second use distinguish correction from no correction?
Use the archived two-leaf completion with u=0,v=1. No readout gate between uses.
"""
import runpy
import numpy as np
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
with redirect_stdout(StringIO()):
    a=runpy.run_path(str(Path(__file__).with_name('repeat.py')))
U,G,M,ready,S,D,I,ket,same,hide,minimum=(a[key] for key in
    ('U','G','M','ready','S','D','I','ket','same','hide','minimal'))
def stack(states):return np.column_stack(states)
F=(1,1)
Q=stack([ket(F,e) for e in range(3)])
A=stack([ket(s,0) for s in ((3,1),(1,3))])
Y=Q[:,1:]
# For every completion, U^*P_AA U is already fixed on the entire space
# because all three outputs in AA have known and orthogonal preimages.
pre=stack([ket(F,0),*A.T])
same(U@pre,Q)
same(pre.T@Y,0)
for name,L in [('original',U),('hidden identity',hide),('minimum mean exit',minimum)]:
    same(L.T@Q@Q.T@L,pre@pre.T)
    same(L@L@Q[:,0],Q[:,0])
    same(Q.T@L@L@A,0)
    print(name,'AA stays AA on reuse: untouched 1, corrected x 0, corrected y 0')
# Controls with spare records. a second tag doublet transforms like (x,y).
# Embed the original 27 dimensions into 9*(3+2), then divert the output
# of U on the corrected pair into the spare AA records. Do the same for BB.
n=45
E=np.eye(n)
def state(s,e):return E[:,5*S.index(s)+e]
J=stack([state(s,e) for s,e in D])
UU=J@U@J.T+E-J@J.T
old=stack([state(s,0) for s in ((3,1),(1,3),(3,2),(2,3))])
extra=stack([state(s,e) for s in ((1,1),(2,2)) for e in (3,4)])
shift=E-(old-extra)@(old-extra).T
L=shift@UU
same(L.T@L,E)
same(L@J@ready,J@M)
states=[(s,e) for s in S for e in range(5)]
for action in [lambda s,e:(s[::-1],(0,2,1,4,3)[e]),
               lambda s,e:(tuple(3-i if i!=3 else 3 for i in s),e)]:
    g=stack([state(*action(s,e)) for s,e in states])
    same(L@g,g@L)
same(L@L@old,extra)
same(L@L@state(F,0),state(F,0))
same(L@L@L@old,old)
print('Two spare levels: same nine first-use columns, both symmetries preserved.')
print('AA stays AA on reuse: untouched 1, corrected x 1, corrected y 1.')
print('Third use on either corrected history restores the original input.')
# Relax the fixed blank hypothesis. Preserve the **visible channel**, both
# symmetries and the original dimension, rotating also the blank component.
e0,ex,ey=np.eye(3)
plus=(ex+ey)/np.sqrt(2)
c,s=1/np.sqrt(3),np.sqrt(2/3)
O=np.outer
R=np.eye(3)+(c-1)*(O(e0,e0)+O(plus,plus))+s*(O(plus,e0)-O(e0,plus))
relaxed=np.kron(np.eye(9),R)@U
same(relaxed.T@relaxed,I)
for g in G:same(relaxed@g,g@relaxed)
def channel(X):
    X=X.reshape(9,3,9)
    return np.einsum('ati,btj->abij',X,X.conj())
same(channel(relaxed@ready),channel(M))
pAA=np.sum(abs(Q.T@relaxed@relaxed@pre)**2,axis=0)
same(pAA,1/3)
print('Same visible channel, rotated blank: AA retention on reuse',pAA)
# A different rotation after the minimum-mean-exit extension removes all
# five second-use opportunities. The untouched blank is no longer fixed.
R90=np.eye(3)-O(e0,e0)-O(plus,plus)+O(plus,e0)-O(e0,plus)
L90=np.kron(np.eye(9),R90)@minimum
same(L90.T@L90,I)
same(channel(L90@ready),channel(M))
for g in G:same(L90@g,g@L90)
same(a['available_move']@L90@L90@a['P'],0)
print('Same visible channel, quarter-turn after minimum extension: no legal move on reuse for all five damaged inputs.')
print('PASS')
