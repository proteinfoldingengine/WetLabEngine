"""Direct finite matrix tests of the stationary and moving controls."""
from pathlib import Path
from io import StringIO
from contextlib import redirect_stdout
import runpy
import numpy as np
if not __debug__:
    raise RuntimeError("Use assertions")
with redirect_stdout(StringIO()):
    z=runpy.run_path(str(Path(__file__).with_name("audit.py")))
cases,child,pred,label,leafset=(z[k] for k in ("cases","child","pred","label","leafset"))
def same(x,y):
    assert np.max(np.abs(x-y))<1e-12
def basis(p,r,record):
    return p,r,record
def test(mode,prob):
    src=[]
    outputs=[]
    for p,r,m in cases:
        src.append(basis(p,r,'blank'))
        dest=[]
        for edge in m:
            t=child(edge)
            collision=len(pred[p,t])==2
            if mode=='leaf' and edge['leaf'] not in leafset(p):continue
            if mode=='inert' and collision:continue
            tags={'inert':[1],'pair':[label(p,r)] if collision else [0,1],
                  'receipt':[(edge['index'],edge['leaf'])],'leaf':[]}[mode]
            dest.extend(basis(p,t,b) for b in tags)
        outputs.append(dest)
    rows=src+[y for col in outputs for y in col]
    assert len(set(rows))==len(rows)
    I=np.eye(len(rows))
    B=I[:,:20]
    U=I.copy()
    for i,col in enumerate(outputs):
        if not col:continue
        y=I[:,[rows.index(t) for t in col]].sum(axis=1)/np.sqrt(len(col))
        x=B[:,i]
        U+=(np.sqrt(1-prob)-1)*(np.outer(x,x)+np.outer(y,y))
        U+=np.sqrt(prob)*(np.outer(y,x)-np.outer(x,y))
    same(U.T@U,I)
    A=U@B
    same(A.T@A,np.eye(20))
    retain=B.T@A
    expected=np.array([prob if col else 0 for col in outputs])
    same(1-np.diag(retain)**2,expected)
    same(A[20:].T@A[20:],np.diag(expected))
    for i,(p,r,m) in enumerate(cases):
        h=m[0]['h_before']
        higher=np.array([int(z['a']['h'](q,t)>h) for q,t,_ in rows])
        same(higher@abs(A[:,i])**2,expected[i])
    fixed=sum(expected==0)
    if fixed: same(A[:,expected==0],B[:,expected==0])
    print(mode,prob,int(fixed),int(sum(expected>0)))
    return fixed
print("rule | probability on enabled inputs | fixed full blank columns | changed")
assert test("leaf",1.)==20
assert test("inert",1.)==8
assert test("pair",1.)==0
for p in (0.,.0001,.25,.5,1.):
    assert test("receipt",p)==(20 if p==0 else 0)
# Same reversible block, distinct preparations, equal populations.
# The first two coordinates describe the source with two internal states.
# Third is a normalized superposition of legal tagged outputs.
e0,e1,y=np.eye(3)
bright=(e0+e1)/np.sqrt(2)
dark=(e0-e1)/np.sqrt(2)
U=np.eye(3)-np.outer(bright-y,bright-y)
same(U.T@U,np.eye(3))
same(U@dark,dark)
same(U@bright,y)
same(abs(dark)**2,abs(bright)**2)
same(abs(U[2,:2])**2,np.array([.5,.5]))
print("Extra two-mode control: same source and same populations, departure probabilities 0 and 1.")
print("PASS")
