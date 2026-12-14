"""Unchanged joint record corrections before the second renewed contact."""
import contextlib
import io
import json
import sys
from pathlib import Path

import numpy as np

root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/"stopped_record_correction"))
with contextlib.redirect_stdout(io.StringIO()):
    import record_correction as rec
run=rec.previous
m,U=run.m,run.unitary
D=np.kron(m.p0,m.proj((m.x-m.u)/np.sqrt(2)))
C=np.eye(9)-D
laws=[U@(C+s*1j*D) for s in (1,-1)]
errors=[]
def check(a,b):
    e=float(np.linalg.norm(np.asarray(a)-b))
    assert e<1e-10,e
    errors.append(e)

def signed(name,rho,dephased):
    rows=rec.transition_rows(rec.corrections[name],dephased)
    first=m.act(U,rho)
    pair=sum(m.act(k,first) for row in rows for k in row)
    check(np.trace(pair),1)
    both=np.array([[np.trace(m.act(k@law,pair)).real for k in run.legs] for law in laws])
    check(both.sum(axis=1),np.ones(2))
    return both[0]-both[1]

T={}
for phi in (0.,np.pi/4,np.pi/2,-np.pi/2,np.pi):
    rho=run.posterior((m.x+np.exp(1j*phi)*m.u)/np.sqrt(2))
    T[str(phi)]={}
    for name in rec.corrections:
        T[str(phi)][name]=[signed(name,rho,b).tolist() for b in (False,True)]
# Diagnostic: rotate the record in its existing Fourier basis, then apply
# each pre-existing joint correction; discard the whole first record as above.
from record_dilation import fourier_matrix
F=fourier_matrix(5)
extra={}
rho=run.conditions["quiet_in_plane"]
first=m.act(U,rho)
for name,correction in rec.corrections.items():
    options=[]
    for basis in (F.conj().T,F.T,np.eye(5)):
        rows=rec.transition_rows(correction@np.kron(basis,m.eye),False)
        pair=sum(m.act(k,first) for row in rows for k in row)
        both=np.array([[np.trace(m.act(k@law,pair)).real for k in run.legs] for law in laws])
        options.append((both[0]-both[1]).tolist())
    extra[name]=options
# Preserve tag 2 exactly. A four-label Fourier read uses only miss labels.
miss=[0,1,3,4]
F4=np.eye(5,dtype=complex)
F4[np.ix_(miss,miss)]=fourier_matrix(4).conj().T
protected={}
for name,correction in rec.corrections.items():
    encoded=correction@np.kron(F4,m.eye)
    rows=rec.transition_rows(encoded,False)
    if name!="original_loss_transport":
        check(rows[2][0],run.legs[2])
    check(rows[2][0].conj().T@rows[2][0],run.legs[2].conj().T@run.legs[2])
    arms=[]
    for dephase in (False,True):
        rows=rec.transition_rows(encoded,dephase)
        pair=sum(m.act(k,first) for j,row in enumerate(rows) if j!=2 for k in row)
        check(np.trace(pair),1)
        outputs=[]
        for law in laws:
            second=[m.act(k@law,pair) for k in run.legs]
            surviving=sum(s for j,s in enumerate(second) if j!=2)
            third_hit=run.click(m.act(law,surviving))
            outputs.append([*[float(np.trace(s).real) for s in second],third_hit])
        arms.append(outputs)
    protected[name]=arms
# Source invariants for the all-depth null, including each retained output tag.
vac=np.kron(m.proj(rec.record[0]),m.eye)
for correction in rec.corrections.values():
    check(correction.imag,0)
    check(vac@correction,correction@vac)
for cases in T.values():
    for differences in cases.values():
        check(differences,np.zeros((2,5)))
co,de=protected['anchored']
check(np.asarray(de[0])-de[1],np.zeros(6))
assert abs(co[0][3]-co[1][3])>.002
assert co[0][5]-co[1][5]>.001
print(json.dumps(dict(protected=protected,fourier_control=extra,table=T,checks=len(errors),max_residual=max(errors)),indent=2))
