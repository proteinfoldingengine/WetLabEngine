"""Test whether a sharp record of mixer inactivity preserves the native response."""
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
I=np.eye(9)
_,sv,vh=np.linalg.svd(U-I)
basis=vh[sv<1e-10].conj().T
F=basis@basis.conj().T
A=I-F
errors=[]
def check(actual,expected):
    err=float(np.linalg.norm(np.asarray(actual)-expected))
    assert err<1e-10,err
    errors.append(err)

check(U@F,F)
check(F@U,F)
check(F@F,F)
check(U,F+U@A)
ranks=[]
for i in range(3):
    block=F[3*i:3*i+3,3*i:3*i+3]
    ranks.append(int(np.linalg.matrix_rank(block,tol=1e-10)))
check(ranks,[1,1,1])
def resolve(rho):
    return m.act(F,rho)+m.act(A,rho)
gate=np.kron(m.eye,m.p0)
k2=run.legs[2].conj().T@run.legs[2]
effects=[U.conj().T@effect@U for effect in (gate,k2)]
def weigh(effect,rho):
    return float(np.trace(effect@rho).real)
data={}
for name,source in run.conditions.items():
    joint=m.act(U,source)
    legs=[m.act(k,joint) for k in run.legs]
    live=sum(legs[i] for i in [0,1,3,4])
    mass=np.trace(live).real
    bins=[weigh(np.kron(m.proj(e),m.eye),live) for e in m.eye]
    tagged=resolve(live)
    check(np.trace(tagged),mass)
    # These histories differ only in whether the fixed-sector flag is resolved.
    orig=mass*np.array(run.rounds(live/mass,"repeat",4))
    marked=mass*np.array(run.rounds(tagged/mass,"repeat",4))
    pointer_blocks=[np.kron(m.proj(e),m.eye) for e in m.eye]
    pointer_dephased=sum(m.act(block,live) for block in pointer_blocks)
    check(orig,mass*np.array(run.rounds(pointer_dephased/mass,"repeat",4)))
    for block in pointer_blocks:
        check(U@block,block@U)
        for k in run.legs:
            check(k@block,block@k)
    for visibility in (0,.25,.5,.75,1):
        reduced=visibility*live+(1-visibility)*tagged
        check(weigh(effects[1],reduced),visibility*orig[0]+(1-visibility)*marked[0])
    check(orig,run.rounds(source,"repeat",5)[1:])
    check(orig[0]-marked[0],weigh(effects[1],live-tagged))
    data[name]=dict(survival=float(mass),pointer_weights=bins,
        fixed_sector_weight=weigh(F,live),gate_pair=[weigh(effects[0],v) for v in (live,tagged)],
        first_hit_pair=[orig.tolist(),marked.tolist()])
check(data["quiet_x"]["first_hit_pair"][0][0],0)
assert data["quiet_x"]["first_hit_pair"][1][0]>.11
print(json.dumps(dict(block_fixed_dimensions=ranks,actual=data,
    observable_offdiagonal_norms=[float(np.linalg.norm(F@e@A,2)) for e in effects],
    checks=len(errors),max_residual=max(errors)),indent=2))
