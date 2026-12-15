"""Run with Python 3.10+ and assertions enabled."""
from itertools import permutations, product
from collections import Counter
from functools import cache
from hashlib import sha1
from pathlib import Path
import importlib.util
path=Path(__file__).resolve().parents[1]/'kl_leaf_access/stock/atomic.py'
raw=path.read_bytes()
assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='c10ac57f988a439144e21898bd2b33ece0838a9b'
spec=importlib.util.spec_from_file_location('atomic',path)
a=importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)
import numpy as np
from itertools import product
S=list(product(range(1,4),repeat=2))
T=[s for s in S if 3 not in s]
def rows(s): return tuple((0,)+tuple(i+1 for i,v in enumerate(s) if v & bit) for bit in [1,2])
def reach(s):
    r=rows(s)
    out={r}
    for i in (0,1):
        for x in r[i][1:]:
            try: d=a.atomic((-1,0,0),r,i,x)
            except ValueError as e:
                assert str(e)=='same union'
                continue
            z=d['after']
            out.update(reach(tuple(sum(1<<j for j in (0,1) if l in z[j]) for l in (1,2))))
    return out
legal={s:{t for t in T if rows(t) in reach(s)} for s in S}
assert all(legal[s]=={t for t in T if all(i&j for i,j in zip(s,t))} for s in S)
h=np.array([a.h((-1,0,0),rows(t)) for t in T])
assert list(h)==[1,2,2,1]
D=list(product(S,range(3)))
I=np.eye(len(D))
def ket(s,e): return I[:,D.index((s,e))]
ready=np.stack([ket(s,0) for s in S],axis=1)
root=np.sqrt(2)
def lift(u,v):
    M=np.zeros_like(ready)
    for j,s in enumerate(S):
        for t in legal[s]:
            same=t[0]==t[1]
            if s in T: M[:,j]+=ket(t,0)
            elif s==(3,3):
                M[:,j]+=(u if same else v)*(ket(t,1)+ket(t,2))/2
            else: M[:,j]+=(v if same else -u)*ket(t,s.index(3)+1)
    return M
def swap(f): return np.stack([ket(*f(s,e)) for s,e in D],axis=1)
G=[swap(lambda s,e:(s[::-1],3-e if e else 0)),
   swap(lambda s,e:(tuple(3-i if i!=3 else 3 for i in s),e))]
def err(x): return np.max(np.abs(x))
def gram(M): return err(M.T@M-np.eye(9))
same=(np.array([1,0,0,1]))/root
split=np.array([0,1,1,0])/root
B=np.stack([same,split],axis=1)
H=np.eye(4)+B@(np.array([[1,1],[1,-1]])/root-np.eye(2))@B.T
assert err(H.T@H-np.eye(4))<1e-12
Z=np.stack([ket(t,e) for t in T for e in range(3)],axis=1)
W=I+Z@np.kron(H-np.eye(4),np.eye(3))@Z.T
assert err(W.T@W-I)<1e-12 and all(err(W@g-g@W)<1e-12 for g in G)
worst=0
phase=[]
for u,v in [(1,0),(0,1),(.6,.8),(.8,.6),(1/root,1/root),(1/root,-1/root)]:
    M=lift(u,v)
    for j,s in enumerate(S):
        assert all(t in legal[s] for (t,e),z in zip(D,M[:,j]) if z!=0)
    diff=ready-M
    U=I-diff@diff.T
    errors=[gram(M),err(U@U-I),err(U@ready-M),err(U.T@U-I)]+[err(U@g-g@U) for g in G]
    worst=max(worst,*errors)
    assert max(errors)<1e-12
    y=M[:,S.index((3,3))]
    P=(Z.T@y).reshape(4,3)
    prob=(P**2).sum(1)
    prob2=((H@P)**2).sum(1)
    assert abs(prob@h-(2-u*u))<1e-12
    assert abs(prob2@h-(2-(u+v)**2/2))<1e-12
    print('a,b %.6f %.6f cover before/after comparator %.6f %.6f'%(u,v,prob@h,prob2@h))
    if abs(u)==abs(v):
        phase.append(y)
        for j in (0,1):
            A=np.zeros((4,4,3))
            for (s,e),amp in zip(D,y):
                l,r=[sum(1<<(k-1) for k in row[1:]) for row in rows(s)]
                A[l,r,e]=amp
            F=A.swapaxes(0,j).reshape(4,-1)
            assert err(F@F.T-np.eye(4)/4)<1e-12
        assert err(P.T@P-np.outer([0,1,1],[0,1,1])/2)<1e-12
assert abs(phase[0]@phase[1])<1e-12
bad=lift(.6,.8)
bad[:,0]=bad[:,1]
assert gram(bad)>.9
bad=lift(.6,.8)
for s in S:
    bad[D.index((s,0))]+=bad[D.index((s,1))]
    bad[D.index((s,1))]=0
assert gram(bad)>.5
print('both controls rejected, worst identity residual %.3g'%worst)
# Post-hoc diagnostic using a single fixed inverse on both alternatives.
R=ready-lift(1/root,1/root)
inverse=I-R@R.T
for y,goal in zip(phase,[4,2]):
    z=inverse@y
    outcomes=[]
    for (s,e),amp in zip(D,z):
        if abs(amp)<1e-12: continue
        assert e==0
        r=rows(s)
        count=0
        for i in (0,1):
            for x in r[i][1:]:
                try: a.atomic((-1,0,0),r,i,x)
                except ValueError as exc:
                    assert str(exc)=='same union'
                else: count+=1
        assert count==goal
        outcomes.append((s,count,round(float(amp**2),6)))
    assert len(outcomes)==(1 if goal==4 else 4)
    print('fixed inverse (holders, legal count, probability)',outcomes)
