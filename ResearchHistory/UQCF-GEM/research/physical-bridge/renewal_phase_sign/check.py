"""Phase-sign observability on resolved versus coherent first records."""
import contextlib
import io
import json
import sys
from pathlib import Path

import numpy as np

root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/"repeated_quiet_receiver"))
sys.path.insert(0,str(root/"joint_opening_continuation"))
with contextlib.redirect_stdout(io.StringIO()):
    import two_rounds as run
import record_dilation as rd

m,U=run.m,run.unitary
D=np.kron(m.p0,m.proj((m.x-m.u)/np.sqrt(2)))
C=np.eye(9)-D
plus=U@(C+1j*D)
minus=U@(C-1j*D)
legs=run.legs
F=rd.fourier_matrix(5)
errors=[]
def check(a,b):
    e=float(np.linalg.norm(np.asarray(a)-b))
    assert e<1e-10,e
    errors.append(e)

def weights(state,op):
    return np.array([np.trace(m.act(k@op,state)).real for k in legs])
rng=np.random.default_rng(1905)
support=np.column_stack([np.kron(e,v) for e in m.eye for v in (m.n2,m.n0)])
for _ in range(20):
    h=rng.normal(size=(6,3))+1j*rng.normal(size=(6,3))
    z=support@h
    rho=z@z.conj().T
    rho/=np.trace(rho)
    first=m.act(U,rho)
    check(m.act(plus,rho),first)
    for k in legs:
        resolved=m.act(k,first)
        for i in (1,2):
            block=resolved[3*i:3*i+3,3*i:3*i+3]
            check(block.imag,0)
        check(weights(resolved,plus),weights(resolved,minus))

modes=[sum(F[j,l].conj()*k for j,k in enumerate(legs)) for l in range(5)]
check(sum(k.conj().T@k for k in modes),np.eye(9))
results={}
for name,rho in run.conditions.items():
    first=m.act(U,rho)
    coherent=[m.act(k,first) for k in modes]
    pooled=sum(m.act(k,first) for k in legs)
    check(sum(coherent),pooled)
    tables=[np.array([weights(state,op) for state in coherent]) for op in (plus,minus)]
    diff=tables[0]-tables[1]
    check(diff.sum(axis=0),np.zeros(5))
    check(diff.sum(axis=1),np.zeros(5))
    check(tables[0].sum(),1)
    check(tables[1].sum(),1)
    # All five first outcomes are kept, including the formerly distinguished K2 leg.
    results[name]=dict(tv=float(np.abs(diff).sum()/2),
                       plus=tables[0].tolist(),minus=tables[1].tolist())
# Resolve only one pair in a coherent quadrature. All other first tags stay native.
first=m.act(U,run.conditions["quiet_in_plane"])
pairs={}
for a in range(5):
    for b in range(a+1,5):
        outcomes=[(legs[a]+1j*legs[b])/np.sqrt(2),(legs[a]-1j*legs[b])/np.sqrt(2)]
        outcomes.extend(legs[i] for i in range(5) if i not in (a,b))
        check(sum(k.conj().T@k for k in outcomes),np.eye(9))
        table=np.array([weights(m.act(k,first),plus)-weights(m.act(k,first),minus) for k in outcomes])
        check(table.sum(axis=0),np.zeros(5))
        pairs[f"{a},{b}"]=float(np.abs(table).sum()/2)
# Optimize over all supplied measurements of the coherent first record.
hit_effects=[plus.conj().T@k.conj().T@k@plus-minus.conj().T@k.conj().T@k@minus for k in legs]
for i in (0,1,2):
    check(hit_effects[i],0)
check(hit_effects[3]+hit_effects[4],0)
witness=np.array([[np.trace(hit_effects[3]@left@first@right.conj().T) for right in legs] for left in legs])
check(witness,witness.conj().T)
values,axes=np.linalg.eigh(witness)
optimal=float(np.abs(values).sum())
optimal_ops=[sum(axes[j,i].conj()*k for j,k in enumerate(legs)) for i in range(5)]
table=np.array([weights(m.act(k,first),plus)-weights(m.act(k,first),minus) for k in optimal_ops])
check(np.abs(table).sum()/2,optimal)
assert optimal>.01
print(json.dumps(dict(optimal_tv=optimal,witness_eigenvalues=values.tolist(),pair_tv=pairs,results=results,checks=len(errors),max_residual=max(errors)),indent=2))
