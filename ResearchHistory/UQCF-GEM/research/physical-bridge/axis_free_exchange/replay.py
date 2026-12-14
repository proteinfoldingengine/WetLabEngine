"""Remove the supplied exchange axis using the span of its full unitary orbit."""
import contextlib
import io
import json
import runpy
from pathlib import Path

import numpy as np

root=Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(io.StringIO()):
    old=runpy.run_path(str(root/'token_orientation_delivery'/'check.py'))
stock,m=old['stock'],old['m']
mass=old['mass']
I=np.eye(27)
# Polarization basis for Sym^2 of the conjugate fundamental.
def line(q):
    _,_,vh=np.linalg.svd(q.conj().reshape(1,3),full_matrices=True)
    u,z=vh.conj().T[:,1:].T
    return stock.exchanged(q,u,z)[2]
qs=[*m.eye,*[(m.eye[i]+m.eye[j])/np.sqrt(2) for i,j in [(0,1),(0,2),(1,2)]]]
cols=np.column_stack([line(q) for q in qs])
frame=np.linalg.qr(cols)[0]
P=frame@frame.conj().T
def marginal(j):
    return np.einsum('apibqi->apbq',j.reshape(9,3,3,9,3,3)).reshape(27,27)
def pointer(j):
    return np.einsum('aiaj->ij',j.reshape(9,3,9,3))
def apply(op,state):
    return op@state@op.conj().T
J=marginal(old['joint'])/mass
K=marginal(old['reverse'])/mass
delta=J-K
R=I-2*P
def moved(op,delta):
    return pointer(apply(op,delta))
dp=moved(R,delta)
errors=[]
def check(a,b):
    err=float(np.linalg.norm(np.asarray(a)-b))
    assert err<1e-10,err
    errors.append(err)
def local_hit(j,op):
    pair=old['trace_record'](apply(np.kron(op,m.eye),j))/mass
    return float(old['run'].click(apply(old['U'],pair)))
def disturbance(q,y,op):
    initial=np.kron(stock.token(q),y)
    return float(1-np.vdot(y,pointer(m.proj(op@initial))@y).real)
check(P@P,P)
check(np.trace(P),6)
check(R@R,I)
rng=np.random.default_rng(1906)
for _ in range(32):
    W=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
    rep=np.einsum('aij,bij->ab',stock.F.conj(),W@stock.F@W.conj().T)
    action=np.kron(rep,W)
    check(action@P@action.conj().T,P)
    check(P@line(W[:,0]),line(W[:,0]))
for eta in (0,.25,.5,.75,1):
    check(R@stock.writer(eta),stock.writer(eta))
hits={}
for phase in (0.,np.pi/2,np.pi):
    op=I+(np.exp(1j*phase)-1)*P
    check(op.conj().T@op,I)
    check(op@stock.writer(.5),stock.writer(.5))
    hits[str(phase)]=[local_hit(old[name],op) for name in ('joint','reverse')]
check(hits['0.0'][0],hits['0.0'][1])
check(dp,dp.conj().T)
check(np.trace(dp),0)
eigs=np.linalg.eigvalsh(dp)
assert eigs[0]<0<eigs[1]
a=-eigs[0]
tv=.5*a**3/((a+eigs[1])*(a+eigs[2]))
single=I-2*m.proj(stock.exchanged(m.x,m.u,m.z)[2])
quiet=[]
for q in [m.u,m.z]:
    for y in m.eye:
        check(disturbance(q,y,single),0)
        quiet.append([int(np.argmax(q)),int(np.argmax(y)),disturbance(q,y,R)])
print(json.dumps(dict(rank=int(np.linalg.matrix_rank(cols)),pointer_eigs=eigs.tolist(),
    conditional_next_weak_tv=float(tv),conditional_first_K2=hits,quiet_controls=quiet,
    sector_weights=[np.trace(P@v).real for v in (J,K)],
    checks=len(errors),maximum_residual=max(errors)),indent=2))
