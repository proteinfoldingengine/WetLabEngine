"""One native feedback probability, on reached branches with the same pointer."""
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
gate=np.kron(m.eye,m.p0)
errors=[]
def check(a,b):
    err=float(np.linalg.norm(np.asarray(a)-b))
    assert err<1e-10,err
    errors.append(err)
def weight(effect,state):
    return float(np.trace(effect@state).real)
rows={}
for name,source in run.conditions.items():
    if not name.startswith("quiet"):
        continue
    pre=m.act(U,source)
    check(run.click(pre),0)
    pieces=[m.act(k,pre) for k in run.legs]
    weights=[float(np.trace(t).real) for t in pieces]
    if weights[3]<1e-12:
        continue
    ptr=m.pointer(pieces[3])/weights[3]
    n=(m.z+m.x)/np.sqrt(2)
    for j,v in [(3,m.z),(4,m.x),(1,n)]:
        check(pieces[j]/weights[j],np.kron(ptr,m.proj(v)))
    g=weight(gate,m.act(U,pieces[3]))/weights[3]
    check(weight(gate,pieces[4])/weights[4],1)
    check(weight(gate,pieces[1])/weights[1],.5)
    eps=g*g/(2*(1+g+np.sqrt(1+2*g-2*g*g)))
    a=g-eps
    c=1-eps
    b=-np.sqrt((1-a)*eps)
    F=np.array([[a,b],[b,c]])
    assert np.linalg.eigvalsh(F)[0]>=-1e-12
    assert np.linalg.eigvalsh(np.eye(2)-F)[0]>=-1e-12
    check([a,c,(a+c+2*b)/2],[g-eps,1-eps,.5+eps])
    rows[name]=dict(branch_probabilities=[weights[j] for j in (3,4,1)],gate_given_3=g,
                    best_max_conditional_error=eps)
print(json.dumps(dict(results=rows,checks=len(errors),max_residual=max(errors)),indent=2))
