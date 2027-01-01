"""Author-side audit of all native future record read laws, v15.22 source pinned."""
from __future__ import annotations
import hashlib,itertools,json
from pathlib import Path
import numpy as np
import event_sufficiency as es
p=es.prior
def blob(path):
    b=Path(path).read_bytes()
    return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
assert blob("event_sufficiency.py")=="0d6f625cc398ce1cd3e2edeac93156ad7b6c5f8e"
assert es.verify_baseline()==es.HASHES

def schedules(f):
    remaining=tuple(e for e in p.EVENTS if e not in f.done)
    return remaining,[s for s in itertools.permutations(remaining) if all(set(p.READS[e])<=set(f.done)|set(s[:i]) for i,e in enumerate(s))]
def prefix_maps(f,s,bits):
    seen=dict(f.records);w=es.sector(f);k=w.copy();rows=[]
    for e in s:
        u=p.instrument(e,{a:seen[a] for a in p.READS[e]})
        k=p.base.projector(p.EVENTS.index(e),bits[e])@u@k
        seen[e]=bits[e];rows.append(k)
    return rows
def effect(k): return k.conj().T@k
def norm(a):return float(np.linalg.norm(a))
def pin(a,ps): return sum((q@a@q for q in ps),np.zeros_like(a))
def distance(a,b):return float(p.base.distance(a,b))
stats=dict(contexts=0,complete_maps=0,prefixes=0,schedules=0,orthogonality=0.,completeness=0.,projector=0.,trace=0.,schedule_map=0.,schedule_effect=0.,prefix_sum=0.,prefix_pin=0.,complete_map_pin=0.,intermediate_map_pin_max=0.,intermediate_map_changed=0)
rows=[];root_effects=None
for name,f in es.contexts().items():
    rem,ss=schedules(f);d=es.sector(f).shape[1]
    assignments=list(itertools.product((0,1),repeat=len(rem)));assert len(assignments)==d
    stats["contexts"]+=1;stats["schedules"]+=len(ss)
    if not rem:
        rows.append({"context":name,"d":d,"ready":0,"schedules":len(ss),"minimal_probability_algebra_dim":1});continue
    full={}
    for bits in assignments:
        maps=prefix_maps(f,ss[0],dict(zip(rem,bits)))
        full[bits]=maps[-1]
    ps=[effect(k) for k in full.values()]
    stats["completeness"]=max(stats["completeness"],norm(sum(ps)-np.eye(d)))
    for i,a in enumerate(ps):
        stats["projector"]=max(stats["projector"],norm(a@a-a))
        stats["trace"]=max(stats["trace"],abs(float(np.trace(a).real)-1))
        for j,b in enumerate(ps):
            if i!=j:stats["orthogonality"]=max(stats["orthogonality"],norm(a@b))
    mx=0.
    for s in ss:
        for bits in assignments:
            maps=prefix_maps(f,s,dict(zip(rem,bits)))
            k=maps[-1];stats["complete_maps"]+=1
            stats["schedule_map"]=max(stats["schedule_map"],norm(k-full[bits]))
            stats["schedule_effect"]=max(stats["schedule_effect"],norm(effect(k)-effect(full[bits])))
            for i,m in enumerate(maps,1):
                stats["prefixes"]+=1
                h=effect(m);condition=dict(zip(rem,bits));sub=[effect(k0) for bt,k0 in full.items() if all(dict(zip(rem,bt))[e]==condition[e] for e in s[:i])]
                stats["prefix_sum"]=max(stats["prefix_sum"],norm(h-sum(sub)))
                stats["prefix_pin"]=max(stats["prefix_pin"],norm(pin(h,ps)-h))
                # CP map equality checked via Choi; do not confuse with outcome-effect equality.
                err=norm(es.choi([m@q for q in ps])-es.choi([m]))
                if i==len(s):stats["complete_map_pin"]=max(stats["complete_map_pin"],err)
                else:
                    mx=max(mx,err);stats["intermediate_map_pin_max"]=max(stats["intermediate_map_pin_max"],err)
                    if err>1e-9:stats["intermediate_map_changed"]+=1
    rows.append({"context":name,"d":d,"ready":len(p.enabled(f)),"schedules":len(ss),"minimal_probability_algebra_dim":d,"full_operator_dim":d*d,"max_intermediate_map_change":mx})
    if name=="ROOT":root_effects=ps
f=p.start();v,labels,_=es.joint_basis(f)
xx=v[:,labels.index((0,0))];yy=v[:,labels.index((1,0))]
plus=(xx+yy)/np.sqrt(2);minus=(xx-yy)/np.sqrt(2)
rho=np.outer(plus,plus.conj());other=np.outer(minus,minus.conj())
ready=p.enabled(f);kb=es.kraus(f,ready[1])[0]
a=kb@rho@kb.conj().T;b=kb@other@kb.conj().T
a/=np.trace(a);b/=np.trace(b)
pp=[float(np.trace(q@rho).real) for q in root_effects];pm=[float(np.trace(q@other).real) for q in root_effects]
root={"source_pair_distance":distance(rho,other),"after_other_event_distance":distance(a,b),"native_complete_history_probability_max_gap":max(abs(x-y) for x,y in zip(pp,pm)),"native_complete_history_total_variation":sum(abs(x-y) for x,y in zip(pp,pm))/2,"pinch_pair_distance":distance(pin(rho,root_effects),pin(other,root_effects)),"root_probability_algebra_dim":len(root_effects),"old_root_full_algebra_dim":16**2}
for k in ("orthogonality","completeness","projector","trace","schedule_map","schedule_effect","prefix_sum","prefix_pin","complete_map_pin"):assert stats[k]<1e-9,(k,stats[k])
assert root["native_complete_history_probability_max_gap"]<1e-9 and root["after_other_event_distance"]>1-1e-9 and stats["intermediate_map_changed"]>0
print(json.dumps({"source":es.verify_baseline(),"source_model_blob":blob("event_sufficiency.py"),"stats":stats,"root_control":root,"contexts":rows},indent=2,sort_keys=True))
