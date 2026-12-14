"""Replay two coherent writes; compare resolved receiver phases and joint read."""
import contextlib
import io
import json
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"stopped_record_correction"))
with contextlib.redirect_stdout(io.StringIO()):
    import record_correction as src
z,x=src.z,src.x
V=src.writer
a=(src.record[1]-src.record[3])/np.sqrt(2)
b=src.b
occupied=np.diag([0,1,0,1,1])
swap=np.eye(25).reshape(5,5,25).swapaxes(0,1).reshape(25,25)
anti=(np.eye(25)-swap)/2
errors=[]
def check(v,t):
    e=float(np.linalg.norm(np.asarray(v)-t))
    assert e<1e-10,e
    errors.append(e)
rng=np.random.default_rng(2020)
for it in range(42):
    phases=rng.uniform(-np.pi,np.pi,5)
    phases[2]=0
    if it==0: phases[:]=0
    if it==1: phases[4]=phases[1]
    if it==2: phases[4]=phases[1]+2*np.pi/3
    d=np.diag(np.exp(1j*phases))
    legs=[d[j,j]*k for j,k in enumerate(src.m.legs)]
    V2=src.isometry_from_kraus(tuple(legs))
    for k,k2 in zip(src.m.legs,legs):
        check(np.kron(k.conj(),k),np.kron(k2.conj(),k2))
    pair=(np.kron(np.eye(5),V2)@V@x).reshape(25,3)
    pair=np.kron(occupied,occupied)@pair
    settled,continued=pair@z,pair@x
    check(settled,np.kron(b,d@a)/2)
    check(continued,np.kron(b,d@b)/2)
    for col,rate in [(settled,3/8),(continued,np.sin((phases[4]-phases[1])/2)**2/2)]:
        check(np.vdot(col,col),.25)
        check(4*np.linalg.norm(anti@col)**2,rate)
    # Anchor-return miss class {0,3} already computed in rounds().
    anchor=np.kron(np.eye(5),np.diag([1,0,0,1,0]))
    check(np.linalg.norm(anchor@settled)**2,1/8)
    check(np.linalg.norm(anchor@continued)**2,0)
print(json.dumps(dict(checks=len(errors),max_residual=max(errors),both_occupied=.5,
   antisymmetric_given_settled=.375,settled_and_anchor_class_per_input=.125),indent=2))
