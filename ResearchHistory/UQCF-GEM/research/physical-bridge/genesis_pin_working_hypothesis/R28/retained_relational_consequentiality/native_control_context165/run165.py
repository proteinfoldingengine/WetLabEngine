"""Actual original B2 instrument and context-dependent retention control."""
import hashlib,json,math
from pathlib import Path
import numpy as np
import event_sufficiency as es
p=es.prior
def blob(path):
 b=Path(path).read_bytes();return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
assert blob("event_sufficiency.py")=="0d6f625cc398ce1cd3e2edeac93156ad7b6c5f8e"
assert es.verify_baseline()==es.HASHES
def norm(x):return float(np.linalg.norm(x))
def tr(x):return float(np.trace(x).real)
def probs(effects,rho):return [tr(q@rho) for q in effects]
ctxs=[(name,f) for name,f in es.contexts().items() if set(f.done)=={'A1','A2','B1'}]
assert len(ctxs)==8
results=[];group={};maximum=0.;actual_min=1.
s=math.sin(1.2)**2;co=math.cos(.6)**2;overlap=math.cos(1.2)**2;comm=abs(math.sin(2.4))/math.sqrt(2)
for name,f in ctxs:
 w=es.sector(f);assert w.shape==(16,2) and p.enabled(f)==('B2',)
 R=dict(f.records);base_u=p.base.event_unitary('B2')
 base=[]
 for j in (0,1):
  k=w.conj().T@p.base.projector(3,j)@base_u@w;base.append(k.conj().T@k)
 adaptive=es.effects(f,'B2')
 actual=w.conj().T@f.rho@w
 ba=probs(base,actual);ad=probs(adaptive,actual);actual_min=min(actual_min,*ba,*ad)
 # Phase reflection is diagnostic on same original B2 sector; it is not proposed as a native operation.
 z=2*base[0]-np.eye(2);witnesses=[]
 for j,a in enumerate(adaptive):
  rho=a;other=z@rho@z
  base_a=probs(base,rho);base_b=probs(base,other);a_a=probs(adaptive,rho);a_b=probs(adaptive,other)
  err=max(abs(tr(a@base[j])-co),max(abs(x-y) for x,y in zip(base_a,base_b)),abs(a_a[j]-1),abs(a_a[1-j]),abs(a_b[j]-overlap),abs(a_b[1-j]-s))
  maximum=max(maximum,err);witnesses.append({"adaptive_outcome":j,"base_original":base_a,"base_reflected":base_b,"adaptive_original":a_a,"adaptive_reflected":a_b,"max_identity_error":err})
 group[(R['A1'],R['A2'],R['B1'])]=adaptive[0]
 results.append({"context":name,"records":R,"actual_original_fixture_base_probs":ba,"actual_original_fixture_adaptive_probs":ad,"witnesses":witnesses})
pairs=[];errs=[]
for a2 in (0,1):
 for b1 in (0,1):
  A=group[(0,a2,b1)];B=group[(1,a2,b1)]
  overlap_actual=tr(A@B);comm_actual=norm(A@B-B@A)
  # Single-basis dephasing does not preserve the other original control's read.
  pin=sum((q@B@q for q in [A,np.eye(2)-A]),np.zeros_like(B))
  err=norm(pin-B)
  pairs.append({"A2":a2,"B1":b1,"opposite_A1_overlap":overlap_actual,"commutator_frobenius":comm_actual,"other_effect_change_under_first_pinching":err})
  errs.extend([abs(overlap_actual-overlap),abs(comm_actual-comm)])
assert maximum<1e-10 and max(errs)<1e-10
assert actual_min>1e-10
print(json.dumps({"source_blob":blob("event_sufficiency.py"),"baseline":es.verify_baseline(),"analytic":{"same_control_vs_base_overlap":co,"reflected_adaptive_success":overlap,"reflected_rejection":s,"opposite_control_commutator":comm},"max_witness_error":maximum,"max_opposite_controller_error":max(errs),"minimum_actual_fixture_probability":actual_min,"contexts":results,"opposite_control_pairs":pairs},indent=2,sort_keys=True))
