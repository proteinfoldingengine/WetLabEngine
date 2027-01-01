"""Actual v15.22 native prefix read-law intertwining controls."""
import json,itertools,hashlib
import numpy as np
from pathlib import Path
import event_sufficiency as es
p=es.prior
assert es.verify_baseline()==es.HASHES
def norm(x):return float(np.linalg.norm(x))
def effects(f):
 rem=tuple(e for e in p.EVENTS if e not in f.done)
 s=next(s for s in itertools.permutations(rem) if all(set(p.READS[e])<=set(f.done)|set(s[:i]) for i,e in enumerate(s)))
 w=es.sector(f);out={}
 for bits in itertools.product((0,1),repeat=len(rem)):
  assigned=dict(zip(rem,bits));record=dict(f.records);k=w.copy()
  for e in s:
   u=p.instrument(e,{a:record[a] for a in p.READS[e]});k=p.base.projector(p.EVENTS.index(e),assigned[e])@u@k;record[e]=assigned[e]
  out[tuple(sorted(assigned.items()))]=k.conj().T@k
 return out
ctxs=es.contexts();cached={key:effects(f) for key,f in ctxs.items()}
edges=flags=0;pull=choi=0.;data=[]
for key,f in ctxs.items():
 w=es.sector(f);old=cached[key]
 for e in p.enabled(f):
  for bit in (0,1):
   g=p.advance(f,e,bit);key2=es.context_key(g);new=cached[key2];w2=es.sector(g)
   k=w2.conj().T@w@es.kraus(f,e)[bit];edges+=1
   for j,F in new.items():
    z=tuple(sorted([*j,(e,bit)]));E=old[z];flags+=1
    pull=max(pull,norm(k.conj().T@F@k-E))
   c=norm(es.choi([F@k for F in new.values()])-es.choi([k@E for E in old.values()]));choi=max(choi,c)
   data.append({"context":key,"event":e,"outcome":bit,"descendant":key2,"descendant_flags":len(new),"intertwining_choi_error":c})
assert edges==72 and pull<1e-9 and choi<1e-9
f=p.start();old=list(cached['ROOT'].values());v,labels,_=es.joint_basis(f)
x=v[:,labels.index((0,0))];y=v[:,labels.index((1,0))]
plus=(x+y)/np.sqrt(2);minus=(x-y)/np.sqrt(2)
a=np.outer(plus,plus.conj());b=np.outer(minus,minus.conj())
def D(X):return sum((E@X@E for E in old),np.zeros_like(X))
controls=[]
for t in (0.,.25,.5,.75,1.):
 A=t*a+(1-t)*D(a);B=t*b+(1-t)*D(b)
 err=max(abs(np.trace(E@(A-B))) for E in old)
 dist=p.base.distance(A,B)
 assert abs(dist-t)<1e-9 and err<1e-9
 controls.append({"t":t,"distance":dist,"max_read_gap":float(err)})
phases=np.exp(1j*np.arange(16)*.31)
U=sum((z*E for z,E in zip(phases,old)),np.zeros_like(old[0]))
phase_error=max(norm(U.conj().T@E@U-E) for E in old)
assert phase_error<1e-9 and norm(U.conj().T@U-np.eye(16))<1e-9
print(json.dumps({"edges":edges,"descendant_flags":flags,"max_pullback_error":pull,"max_intertwining_choi_error":choi,"attenuation_controls":controls,"phase_unitary_read_error":phase_error,"phase_unitary_distance_to_identity_frobenius":norm(U-np.eye(16)),"cases":data},indent=2,sort_keys=True))
