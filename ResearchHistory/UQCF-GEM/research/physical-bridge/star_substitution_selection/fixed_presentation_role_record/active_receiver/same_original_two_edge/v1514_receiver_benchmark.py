"""Use pinned v15.14 stock operations with a prepared product receiver control."""
import json, math, subprocess, sys
from pathlib import Path
import numpy as np
root=Path(sys.argv[1]).resolve()
for name,sha in {'adaptive.py':'44a87e4cc5bcf531ef7798aadab5d9dbba3482cb','vendor/v1513.py':'95d0303d617422d74e61ae017f0354233ec9454b'}.items():
    assert subprocess.check_output(['git','hash-object',str(root/name)],text=True).strip()==sha
sys.path.insert(0,str(root))
from adaptive import Snapshot,advance,base,enabled,MissingRecord
from adaptive import verify_vendor,instrument
verify_vendor()

# Prepare B so that U_B2_old sends the common ready B state to |0,+>.
target=np.kron(np.array([1.,0.]),np.array([1.,1.])/math.sqrt(2.))
desired=np.kron(np.eye(4)/4.,np.outer(target,target.conj()))
U1=base.event_unitary('B1'); U2=base.event_unitary('B2')
V=U2@U1
seed=V.conj().T@desired@V
s=Snapshot((),seed,seed,1.,1.)
b1=advance(s,'B1',0)
assert abs(b1.conditional_weight-1.)<1e-12
assert 'B2' not in enabled(b1)
try: advance(b1,'B2',0)
except MissingRecord: pass
else: raise AssertionError('B1 alone bound the control')
red=lambda r: np.trace(r.reshape(4,4,4,4),axis1=0,axis2=2)
out=[]
for a in (0,1):
    p=advance(b1,'A1',a)
    assert abs(p.conditional_weight-.5)<1e-12
    unmeasured=red(p.rho)
    assert np.max(np.abs(unmeasured-red(b1.rho)))<1e-12
    event=advance(p,'B2',0)
    sub=red(event.rho)
    assert event.control_bit==a
    expected=(1-(-1)**a*math.sin(1.2))/2
    assert abs(event.conditional_weight-expected)<1e-12
    controls=[]
    for other in (0,1):
        pp=advance(p,'A2',other)
        assert pp.conditional_weight>1e-9
        q=advance(pp,'B2',0)
        assert np.max(np.abs(red(pp.rho)-unmeasured))<1e-12
        assert np.max(np.abs(red(q.rho)-sub))<1e-12
        assert abs(q.conditional_weight-event.conditional_weight)<1e-12
        controls.append(q.conditional_weight)
    out.append({'A1':a,'pB2_0':event.conditional_weight,'vary_A2':controls})
E=[]
for a in (0,1):
    u=instrument('B2',{'A1':a,'B1':0})
    E.append(u.conj().T@base.projector(3,0)@u)
P=base.projector(2,0)
D=P@(E[1]-E[0])@P
assert abs(np.linalg.norm(D,2)-math.sin(1.2))<1e-12
print(json.dumps({'arms':out,'max_probability_gap':float(np.linalg.norm(D,2)),
    'B1_only_blocked':True,'same_B_marginal_before_decision':True},sort_keys=True))
