"""Follow-up to repeat.py. Assertions must be enabled."""
import numpy as np
import reversible as r
from reversible import S,T,D,root,ready,err,G,lift
from contextlib import redirect_stdout
from io import StringIO
with redirect_stdout(StringIO()):
    from repeat import count
J=np.kron(np.eye(9),np.eye(4)[:,0:1])
A=J[:,S.index((3,3))]
I=np.eye(36)
E=np.array([0,1,1,0])/root
z=np.eye(4)[3]
H=np.eye(4)-np.outer(E-z,E-z)
M=lift(1/root,1/root)
old=np.pad(M.reshape(9,3,9),((0,0),(0,1),(0,0))).reshape(36,9)
V=old.copy()
for j,s in enumerate(S):
    if count(s)==2: V[:,j]=np.kron(np.eye(9),H)@old[:,j]
def kraus(v): return v.reshape(9,4,9).transpose(1,0,2).reshape(4,81)
def rank(x): return np.linalg.matrix_rank(x,tol=1e-10)
def channel(v):
    k=kraus(v)
    return (k.T@k).reshape(9,9,9,9).transpose(1,3,0,2)
def support(v): return {S[i] for i,u in enumerate(v.reshape(9,4)) if np.linalg.norm(u)>1e-10}
def law(v): return np.array([sum(row@row for row,s in zip(v.reshape(9,4),S) if count(s)==n) for n in (0,2,4)])
assert rank(kraus(old))==3 and rank(kraus(V))==4
assert err(old[:,-1]-V[:,-1])<1e-12
assert err(V.T@V-np.eye(9))<1e-12
for j,s in enumerate(S): assert support(V[:,j])==r.legal[s]
delta=channel(V)-channel(old)
assert all(err(delta[i,i])<1e-12 for i in range(9))
changed=[(i,j) for i in range(9) for j in range(9) if err(delta[i,j])>1e-12]
assert changed
print('ranks old/new',rank(kraus(old)),rank(kraus(V)),'changed matrix units',len(changed),'changed diagonal units',sum(i==j for i,j in changed))
P4=[np.kron(ready.T@g@ready,np.eye(4)[[0,2,1,3]] if i==0 else np.eye(4)) for i,g in enumerate(G)]
P=(I+P4[0])@(I+P4[1])/4
terminal=np.diag(np.repeat([s in T for s in S],4).astype(float))
print('invariant terminal rank, occupied, spare',rank(terminal@P),rank(P@V),rank(terminal@P-P@V@V.T))
Q=I-(J-V)@(J-V).T
t=np.kron(np.array([s in T for s in S],float)/2,z)
assert err(t@V)<1e-12
y=V[:,-1]
assert err(y.reshape(9,4)@y.reshape(9,4).T-t.reshape(9,4)@t.reshape(9,4).T)<1e-12
F=np.stack([A,t],axis=1)
def verify(U):
    return max(err(U.T@U-I),err(U@J-V),*(err(g@U-U@g) for g in P4))
worst=0
for angle in (0,np.pi/6,np.pi/4,np.pi/3,np.pi/2):
    c,s=np.cos(angle),np.sin(angle)
    U=(I+F@(np.array([[c,-s],[s,c]])-np.eye(2))@F.T)@Q
    worst=max(worst,verify(U))
    assert verify(U)<1e-12
    assert err(U@y-c*A-s*t)<1e-12 and abs(y@U@y)<1e-12
    assert err(law(U@y)-np.array([s*s,0,c*c]))<1e-12
    print('rotation/pi %.6f second weights 0/2/4'% (angle/np.pi),law(U@y).round(9))
W=(I-np.outer(A-t,A-t))@Q
assert verify(W)<1e-12 and err(W@y-t)<1e-12
assert verify(I)>.1 and verify(Q*.9)>.1
assert err(Q@y-A)<1e-12
print('swap and reflection verified, controls rejected. worst rotation residual %.4g'%worst)
# Post-hoc invariant probe of the off-diagonal differences.
a=np.array([s==(3,3) for s in S],float)
b=np.array([count(s)==2 for s in S],float)/2
same=np.array([s in T and s[0]==s[1] for s in S],float)
def chart(v,x):
    f=(v@x).reshape(9,4)
    return f@f.T
for sign in (1,-1):
    x=(a+sign*b)/root
    for g in G: assert err(ready.T@g@ready@x-x)<1e-12
    p,q=chart(old,x),chart(V,x)
    d=sum(abs(np.linalg.eigvalsh(p-q)))/2
    assert abs(same@p.diagonal()-(1+sign)/2)<1e-12
    assert abs(same@q.diagonal()-.5)<1e-12 and abs(d-.5)<1e-12
    print('input sign',sign,'same holder old/new %.2f %.2f distance %.2f'%(same@p.diagonal(),same@q.diagonal(),d))
