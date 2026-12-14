"""Threshold for the next gate, using the original return effect on the pointer."""
import contextlib
import io
import json
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"repeated_quiet_receiver"))
with contextlib.redirect_stdout(io.StringIO()):
    import two_rounds as run
m,U=run.m,run.unitary
z,x,u=m.z,m.x,m.u
n=(z+x)/np.sqrt(2)
gate=np.kron(m.eye,m.p0)
embed=np.kron(m.eye,z[:,None])
H=embed.conj().T@U.conj().T@gate@U@embed
errors=[]
def check(a,b):
    err=float(np.linalg.norm(np.asarray(a)-b))
    assert err<1e-10,err
    errors.append(err)
check(H,np.diag([.5,2/3,0]))
rng=np.random.default_rng(2021)
R=np.diag([1.,0.])
P=np.eye(2)-R
for d in [2/3,.8,1.]:
    F=np.kron(gate,np.eye(2))+np.kron(np.kron(H/d,m.proj(z)),P)
    assert np.linalg.eigvalsh(F)[0]>-1e-12 and np.linalg.eigvalsh(F)[-1]<1+1e-12
    v=np.sqrt([1-d,d])
    for A in (m.proj(v),np.diag([1-d,d])):
        for _ in range(12):
            a=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
            ptr=a@a.conj().T
            ptr/=np.trace(ptr)
            for y,flag,target in [(z,A,np.trace(H@ptr)),(x,R,1),(n,R,.5)]:
                check(np.trace(F@np.kron(np.kron(ptr,m.proj(y)),flag)),target)
rows={}
for name,source in run.conditions.items():
    if name.startswith("quiet"):
        first=m.act(U,source)
        block=m.act(run.legs[3],first)
        prob=np.trace(block).real
        if prob>1e-10:
            ptr=m.pointer(block)/prob
            g=float(np.trace(H@ptr).real)
            check(g,np.trace(gate@m.act(U,block))/prob)
            rows[name]=g
print(json.dumps(dict(required_one_sided_weight=rows,all_pointer_threshold=2/3,
        checks=len(errors),max_residual=max(errors)),indent=2))
