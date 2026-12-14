"""Compare actually reached ready and tag-1 histories under the next stopped read."""
import contextlib
import io
import json
import sys
from pathlib import Path
import numpy as np

root = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/"repeated_quiet_receiver"))
with contextlib.redirect_stdout(io.StringIO()):
    import two_rounds as run

m = run.m
z,x,u = m.eye
v,y = (z-x)/np.sqrt(2),(z+x)/np.sqrt(2)
checks = []
def check(a,b):
    err = float(np.linalg.norm(np.asarray(a)-b))
    assert err < 1e-10, err
    checks.append(err)

initial = m.act(run.unitary,run.conditions["opening_focus"])
first = [m.act(k,initial) for k in run.legs]
contact = m.act(run.unitary,first[0]+first[3])+first[1]+first[4]
second = [m.act(k,contact) for k in run.legs]
select = np.kron(z[None,:].conj(),m.eye)
rows = {}
for label, branch, state in (("ready", second[0]+second[3], z),
                              ("tag1",second[1],y),("tag4",second[4],None)):
    state_block = m.act(select,branch)
    weight = np.trace(state_block).real
    assert weight > 1e-10
    rows[label] = float(weight)
    if state is not None:
        check(state_block/weight,m.proj(state))
    else:
        check(np.linalg.matrix_rank(state_block,tol=1e-10),2)
        tag4 = state_block/weight
check(run.unitary@np.kron(z,z),np.kron(z,v))
check(np.vdot(v,y),0)
writer = np.vstack(m.legs)
a = writer@z
other = writer@x
check(np.vdot(a,other),0)
check(np.linalg.norm(other),1)
check(a.reshape(5,3)[0],z)
check(other.reshape(5,3)[0],0)
for eta in (0,.25,.75,.99,1):
    cross = np.outer(a,other.conj())
    output_y = (m.proj(a)+m.proj(other)+eta*(cross+cross.conj().T))/2
    floor = (1-eta**2)/2
    residual = output_y-floor*m.proj(a)
    check(residual,np.outer(other+eta*a,(other+eta*a).conj())/2)
    if eta < 1:
        assert np.linalg.eigvalsh(residual-1e-4*m.proj(a))[0]<0
# Refine the readout completely: the record-0 term still has half weight.
check(m.act(m.legs[0],m.proj(y)),m.proj(z)/2)
# Repeat mode applies the calibrated U even without the previous class.
mix = select @ run.unitary @ select.conj().T
check(mix.conj().T @ mix,m.eye)
check(m.act(mix,m.proj(x)),m.proj(y))
minima = []
for k in m.legs:
    good = m.act(k@mix,m.proj(z))
    check(good,m.act(k@mix,m.proj(x)))
    if np.trace(good).real < 1e-12:
        continue
    competing = m.act(k@mix,tag4)
    vals,vec = np.linalg.eigh(competing)
    frame = vec[:,vals>1e-12]
    check(frame@frame.conj().T@good,good)
    invroot = (frame/np.sqrt(vals[vals>1e-12]))@frame.conj().T
    minima.append(1/np.linalg.eigvalsh(invroot@good@invroot)[-1])
repeat_floor = float(min(minima))
assert repeat_floor>0.01
print(json.dumps(dict(source_weights=rows,checks=len(checks),max_residual=max(checks),
    repeat_tag4_domination=repeat_floor,resolved_wrong_weight_per_ready_success=0.5),indent=2))
