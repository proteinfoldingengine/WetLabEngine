"""Test relative signs on two scheduled renewals using the stock receiver."""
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
D=np.kron(m.p0,m.proj((m.x-m.u)/np.sqrt(2)))
C=np.eye(9)-D
def renewal(angle):
    return U@(C+np.exp(1j*angle)*D)
def legs(op,state):
    return [m.act(k@op,state) for k in run.legs]
def miss(branches):
    return sum(branches[j] for j in (0,1,3,4))
def probabilities(branches):
    return np.array([np.trace(v).real for v in branches])
errors=[]
def check(a,b):
    err=float(np.linalg.norm(np.asarray(a)-b))
    assert err<1e-10,err
    errors.append(err)

data={}
for name,source in run.conditions.items():
    live=miss(legs(U,source))
    arms={}
    for s in (1,-1):
        branches=legs(renewal(s*np.pi/2),live)
        mid=miss(branches)
        for t in (1,-1):
            outs=legs(renewal(t*np.pi/2),mid)
            hit4=run.click(m.act(U,miss(outs)))
            arms[str((s,t))]=[*probabilities(outs),hit4]
    data[name]=arms
# Identify the record on the actual pair that reaches the second signed contact.
live=miss(legs(U,run.conditions['quiet_in_plane']))
p2x=np.kron(m.proj(m.u),m.proj(m.x))
def pinch(rho):
    return m.act(p2x,rho)+m.act(np.eye(9)-p2x,rho)
def read(branches,angle):
    outs=legs(renewal(angle),branches)
    return np.r_[probabilities(outs),run.click(m.act(U,miss(outs)))]
expected=np.array([0,0,0,1/348,-1/348,-1/696])
for alpha in (0,np.pi/6,np.pi/2,-np.pi/3,np.pi):
    bs=legs(renewal(alpha),live)
    mid=miss(bs)
    for b,k in enumerate(bs):
        for i in range(3):
            block=k[3*i:3*i+3,3*i:3*i+3]
            target=np.zeros((3,3))
            if i==2 and b==4:
                target[1,2]=np.sin(alpha)/232
                target[2,1]=-target[1,2]
            check(block.imag,target)
    for beta in (-np.pi/2,0,np.pi/5,np.pi/2,np.pi):
        check(read(mid,beta)-read(mid,-beta),expected*np.sin(alpha)*np.sin(beta))
        check(read(pinch(mid),beta),read(pinch(mid),-beta))
        # No explicit read of tag 4: the carrier retains the contrast after pooling.
        check(read(mid-bs[4],beta),read(mid-bs[4],-beta))
        check(read(mid,beta),read(miss(legs(renewal(-alpha),live)),-beta))
for v in data.values():
    check(v['(1, 1)'],v['(-1, -1)'])
    check(v['(1, -1)'],v['(-1, 1)'])
# The original real mixer is recovered when both angles vanish.
check(read(miss(legs(U,live)),0)[[2,5]],run.rounds(run.conditions['quiet_in_plane'],"repeat",4)[2:])
print(json.dumps(dict(results=data,checks=len(errors),max_residual=max(errors)),indent=2))
