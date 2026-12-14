"""Check which repeat assumptions identify the response on a newly occupied subspace."""
import contextlib
import io
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"repeated_quiet_receiver"))
with contextlib.redirect_stdout(io.StringIO()):
    import two_rounds as run

m,U,cal=run.m,run.unitary,run.previous
I=np.eye(9)
t=(m.x-m.u)/np.sqrt(2)
D=np.kron(m.p0,m.proj(t))
C=I-D
bright=cal.bright
errors=[]
def check(actual,expected):
    e=float(np.linalg.norm(np.asarray(actual)-expected))
    assert e<1e-10,e
    errors.append(e)

check(D@D,D)
check(np.trace(D),2)
check(D@cal.encoded,0)
for tag,ray in zip(m.eye,m.source.rays):
    check(D@np.kron(tag,ray),0)
# Prior to pointer-local instruments, only two old-carrier rays occur.
for e in m.eye:
    for old in (m.n2,m.n0):
        check(D@np.kron(e,old),0)
for label,ray in m.rays:
    check(D@run.posterior(ray),0)
check(cal.must_bright@D,D)
check(D@bright@D,D/2)
def effect(ops):
    return sum(k.conj().T@bright@k for k in ops)
def channel(ops,rho):
    return sum(m.act(k,rho) for k in ops)
def firsts(ops,rho,depth=4):
    out=[]
    for _ in range(depth):
        arrival=channel(ops,rho)
        out.append(run.click(arrival))
        rho=sum(m.act(run.legs[i],arrival) for i in (0,1,3,4))
    return out

# All alternatives are fixed channels on the pair. None receives a round counter.
def guard(p):
    return [U@C,np.sqrt(p)*U@D,np.sqrt(1-p)*D]
def phase(angle):
    return [U@(C+np.exp(1j*angle)*D)]
data={}
for name,rho in run.conditions.items():
    first=m.act(U,rho)
    live=sum(m.act(run.legs[i],first) for i in (0,1,3,4))
    mass=float(np.trace(D@live).real)
    baseline=run.rounds(rho,"repeat",4)
    row=dict(D_weight=mass,stock=baseline,guard={},phase={})
    for p in (0.,.25,.5,.75,1.):
        ops=guard(p)
        check(sum(k.conj().T@k for k in ops),I)
        check(effect(ops),cal.must_bright-(1-p)*D/2)
        check(channel(ops,rho),first)
        hits=firsts(ops,rho)
        check(hits[:2],[baseline[0],baseline[1]-(1-p)*mass/6])
        row["guard"][str(p)]=hits
    for angle in (0.,np.pi/2,np.pi):
        ops=phase(angle)
        check(ops[0].conj().T@ops[0],I)
        check(ops[0]@cal.encoded,cal.target)
        check(effect(ops),cal.must_bright)
        check(channel(ops,rho),first)
        hits=firsts(ops,rho)
        check(hits[:2],baseline[:2])
        row["phase"][str(angle)]=hits
    data[name]=row
row=data['quiet_in_plane']
check(row['D_weight'],7/348)
h0=row['phase']['0.0'][2]
hpi=row['phase'][str(np.pi)][2]
assert h0-hpi>.004
for angle in np.linspace(-np.pi,np.pi,17):
    hit=firsts(phase(angle),run.conditions['quiet_in_plane'],3)[2]
    check(hit,(h0+hpi+(h0-hpi)*np.cos(angle))/2)
print(json.dumps(dict(results=data,checks=len(errors),max_residual=max(errors)),indent=2))
