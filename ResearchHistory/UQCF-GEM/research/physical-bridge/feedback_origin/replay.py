"""Locate feedback between a resolved projector failure and the next read."""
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
z,x=m.z,m.x
quiet=m.proj(z)+m.proj(x)
ys={3:z,4:x,1:(x+z)/np.sqrt(2)}
errors=[]
def check(a,b):
    e=float(np.linalg.norm(np.asarray(a)-b))
    assert e<1e-10,e
    errors.append(e)
for j,y in ys.items():
    k=m.legs[j]@quiet
    scale=np.vdot(y,k@x)
    check(k,scale*np.outer(y,x.conj()))
# Test a purification of each actually reached quiet state: old records need
# not be statistically independent of either the pointer or the carrier.
tested={}
recheck={}
gate=np.kron(m.eye,m.p0)
for name,target in (("quiet_in_plane",5/21),("quiet_perp",1/2)):
    source=run.conditions[name]
    arrived=m.act(U,source)
    projector=np.kron(m.eye,quiet)
    check(projector@arrived@projector,arrived)
    returned=m.act(run.legs[3],arrived)
    weight=float(np.trace(returned).real)
    assert weight>0
    stock=float(np.trace(gate@returned).real/weight)
    composed=float(np.trace(gate@m.act(U,returned)).real/weight)
    check(stock,0)
    check(composed,target)
    recheck[name]=dict(stock=stock,composed=composed,tag3_weight=weight)

for name,state in run.conditions.items():
    if not name.startswith("quiet"):
        continue
    arrived=m.act(U,state)
    eig,vec=np.linalg.eigh(arrived)
    cols=vec*np.sqrt(np.maximum(eig,0))
    pure=cols.T.flatten()
    pure=np.kron(np.eye(9),np.kron(m.eye,quiet))@pure
    common=None
    for j,y in ys.items():
        out=(np.kron(np.eye(9),run.legs[j])@pure).reshape(27,3)
        weight=np.linalg.norm(out)**2
        if weight<1e-10:
            continue
        env=out@out.conj().T/weight
        if common is None:
            common=env
        check(env,common)
        check(out,out@y.conj()[:,None]@y[None,:])
    if common is not None:
        tested[name]=float(np.trace(common).real)
# Branchwise composition, and full first-hit sequence versus stock feedback.
L=[U@k if j in (0,3) else k for j,k in enumerate(run.legs)]
for j,k in enumerate(run.legs):
    check(L[j].conj().T@L[j],k.conj().T@k)
    if j in (0,3):
        check(np.kron(m.eye,m.p0)@k,0)
for source in run.conditions.values():
    live=m.act(U,source)
    hits=[]
    for _ in range(8):
        branches=[m.act(k,live) for k in L]
        hits.append(float(np.trace(branches[2]).real))
        live=sum(branches[j] for j in (0,1,3,4))
    check(hits,run.rounds(source,'feedback',8))
print(json.dumps(dict(checks=len(errors),maximum_residual=max(errors),purified_inputs=tested,immediate_P0_recheck=recheck),indent=2))
