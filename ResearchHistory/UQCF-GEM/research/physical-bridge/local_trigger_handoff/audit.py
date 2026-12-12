#!/usr/bin/env python3
"""Original-source receipt handoff audit. No new event mechanism."""
from collections import Counter
from itertools import product
from pathlib import Path
import hashlib, importlib.util, json

ROOT=Path(__file__).resolve().parent
PINS={
 'v16.26-consistency-increment-law/engine.py':'c10ac57f988a439144e21898bd2b33ece0838a9b',
 'v16.26-consistency-increment-law/verify.py':'91cd1e507e955683e744fbdbb0745cac19d66cb3',
 'v16.27-increment-attribution-closure/engine.py':'48f132d141167d9cd85ff79ec41720b5dca4f8bb',
 'v16.27-increment-attribution-closure/verify.py':'f87d85f5882408af2e6725f0cc8802747e69a4a4'}
for name,pin in PINS.items():
    raw=(ROOT/name).read_bytes()
    assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==pin,name

def load(name,path):
    spec=importlib.util.spec_from_file_location(name,ROOT/path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod

e=load('v26','v16.26-consistency-increment-law/engine.py')
v=load('verify26','v16.26-consistency-increment-law/verify.py')
a=load('v27','v16.27-increment-attribution-closure/engine.py')
w=load('verify27','v16.27-increment-attribution-closure/verify.py')
p=(-1,0,0,0,1,1)
L=e.legal(p)
full=set(range(len(p)))
C=Counter(); transitions=Counter(); masked=Counter()

def tup(d):return tuple(map(tuple,d))
def reject(fn,*args):
    try:fn(*args)
    except (ValueError,KeyError):return True
    return False

def masks(views):return [sum(1<<x for x in row) for row in views]
def views(ms):return tuple(tuple(x for x in full if m>>x&1) for m in ms)

def audit_one(before,s,k):
    d=e.atomic(p,before,s,k);after=tup(d['after'])
    assert v.verify_atomic(d)==(d['delta_h'],d['trigger'])
    f=e.factor(p,before,after)
    assert f['steps']==[d] and v.verify_factor(f) is True
    paths=a.paths(p,before,after)
    assert paths==[[d]]
    expected={(s,k):d['delta_h']}
    assert a.event_map(paths[0])==w.verify_path(p,before,after,paths[0])==expected
    assert all(before[j]==after[j] for j in range(3) if j!=s)
    assert d['trigger']==(d['tau_after']>d['tau_before'])
    flip=dict(d,trigger=not d['trigger'])
    omitted={k:x for k,x in d.items() if k!='trigger'}
    bad_delta=dict(d,delta_h=1-d['delta_h'])
    assert reject(v.verify_atomic,flip)
    assert reject(v.verify_atomic,omitted)
    assert reject(v.verify_factor,dict(f,steps=[flip]))
    for altered in (flip,omitted):
        assert a.event_map([altered])==expected
        assert w.verify_path(p,before,after,[altered])==expected
    assert reject(w.verify_path,p,before,after,[bad_delta])
    C.update(['actual_receipts','exact_factor_single_step','original_path_single_step','unchanged_nonsource_views','atomic_trigger_flip_rejected','atomic_trigger_omission_rejected','factor_trigger_flip_rejected','path_trigger_flip_accepted','path_trigger_omission_accepted','path_delta_flip_rejected'])
    transitions[f"{d['tau_before']}->{d['tau_after']}"]+=1
    if d['trigger'] and d['delta_h']==0:masked[f"{d['tau_before']}->{d['tau_after']}"]+=1
    return d

for before in product(L,repeat=3):
    if set().union(*map(set,before))!=full:continue
    for s in range(3):
        for k in (1,2,3):
            try:e.atomic(p,before,s,k)
            except ValueError:continue
            audit_one(before,s,k)

fixed=[]
for name,ms,s in [('active',[1,23,47],2),('quiet',[5,23,43],0)]:
    before=views(ms);d=e.atomic(p,before,s,2);after=tup(d['after'])
    fixed.append(dict(name=name,before=ms,after=masks(after),source=s,leaf=2,trigger=d['trigger'],delta_h=d['delta_h'],local_cover=[d['tau_before'],d['tau_after']],receiver1=ms[1],factor_steps=len(e.factor(p,before,after)['steps']),factor_valid=v.verify_factor(e.factor(p,before,after)),event_map_value=a.event_map([d])[(s,2)]))
assert fixed[0]['trigger'] and not fixed[1]['trigger']
assert fixed[0]['after']==fixed[1]['after']==[1,23,43]
assert transitions=={'1->1':6684,'1->2':2721,'2->2':2130,'2->3':36}
print(json.dumps(dict(source_pins=PINS,counts=dict(C),transitions=dict(transitions),masked_local_trigger=dict(masked),fixed=fixed,scope='fixed six-vertex tree; all covered ordered triples and admitted root-child losses; original modules executed, supplied raw endpoint; local trigger is checked by v16.26, outside v16.27 path-verification contract',native_bridge_status='NOT_DERIVED',gemini_called=False),sort_keys=True,indent=2))
