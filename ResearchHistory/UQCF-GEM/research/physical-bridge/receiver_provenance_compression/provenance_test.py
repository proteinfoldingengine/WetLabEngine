#!/usr/bin/env python3
"""Exact receipt compression audit of a conditional PR292 action-set policy.
Run with the original pinned v16.26 engine.py as first argument.
No external reviewer; no physical initiation claim.
"""
from itertools import product, combinations, permutations
from collections import Counter, defaultdict
from functools import lru_cache, reduce
import hashlib, importlib.util, json, pathlib, sys
PIN='c10ac57f988a439144e21898bd2b33ece0838a9b'
P=(-1,0,0,0,1,1); K=14

def load_engine(path):
    raw=pathlib.Path(path).read_bytes()
    assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==PIN
    spec=importlib.util.spec_from_file_location('frozen_v1626',path)
    e=importlib.util.module_from_spec(spec);spec.loader.exec_module(e)
    return e

def mask(y):return sum(1<<v for v in y)
def members(m):return tuple(v for v in range(6) if m&(1<<v))
def union(z):return reduce(int.__or__,z,0)
def legal(m):return bool(m&1) and all(v==0 or m&(1<<P[v]) for v in members(m))
V=tuple(m for m in range(1,64,2) if legal(m))
@lru_cache(None)
def tau(z,k):
    children=sum(1<<v for v in range(1,6) if P[v]==k)
    if not children:return 0
    return next(r for r in range(1,4) if any(union(S)&children==children for S in combinations(z,r)))
def profile(z):return tuple(tau(z,k) for k in range(6))
def policy(z,s,active):
    if not active:return ()
    deficits={j:K&~z[j] for j in range(3) if j!=s}
    d=min(m.bit_count() for m in deficits.values())
    return tuple((j,m) for j,m in deficits.items() if m.bit_count()==d)
def reduced(z,s):
    # The missing child's identity is recoverable in the active 1->2 branch.
    active=tau(z,0)==2 and (K&~z[s]).bit_count()==1
    return policy(z,s,active)
def fields(r,keys):return tuple(r[k] for k in keys)
def summarize(rows,keys,base):
    groups=defaultdict(list)
    for r in rows:groups[fields(r,base+keys)].append(r)
    bad=[rs for rs in groups.values() if len({r['response'] for r in rs})>1]
    return {'groups':len(groups),'conflicting_groups':len(bad),'events_in_conflicting_groups':sum(map(len,bad))}
def transport(z,vp,np):
    out=[0]*3
    for j,m in enumerate(z):out[vp[j]]=sum(1<<np[v] for v in members(m))
    return tuple(out)
def transported_response(resp,vp,np):
    return tuple(sorted((vp[j],sum(1<<np[v] for v in members(m))) for j,m in resp))
def main(path):
    e=load_engine(path); rows=[]; ids=set(); all_transitions=Counter()
    for a in product(V,repeat=3):
        if union(a)!=63:continue
        for s,c in product(range(3),range(1,4)):
            # Original module owns admission and receipt production.
            try:d=e.atomic(P,tuple(map(members,a)),s,c)
            except ValueError:continue
            z=tuple(map(mask,d['after']));qb,qa=profile(a),profile(z)
            assert d['tau_before']==qb[0] and d['tau_after']==qa[0]
            assert d['h_before']==max(qb) and d['h_after']==max(qa)
            assert d['trigger']==(qb[0]!=qa[0])
            assert d['index']==s and d['leaf']==c and d['parent']==0
            all_transitions[(qb[0],qa[0])]+=1
            ids.add((a,s,c,z))
            # 2->3 is OUTSIDE this proposed 1->2 / no-rise policy.
            if (qb[0],qa[0])==(2,3):continue
            active=(qb[0],qa[0])==(1,2)
            r=dict(before=a,after=z,source=s,leaf=c,trigger=d['trigger'],active=active,
                   old_profile=qb,global_delta=d['delta_h'],old_height=d['h_before'],response=policy(z,s,active))
            assert reduced(z,s)==r['response']
            rows.append(r)
    # Independent reverse enumeration from after states: add one incidence to reconstruct a legal loss.
    rev=set()
    for z in product(V,repeat=3):
        if union(z)!=63:continue
        for s,c in product(range(3),range(1,4)):
            if z[s]&(1<<c):continue
            a=list(z);a[s]|=1<<c;a=tuple(a)
            if not legal(a[s]) or any(P[v]==c for v in members(z[s])):continue
            rev.add((a,s,c,z))
    assert ids==rev
    assert len(ids)==11571 and len(rows)==11535
    base=('after',)
    keys=[(),('trigger',),('global_delta',),('old_profile',),('source',),('leaf',),('trigger','leaf'),('trigger','source')]
    field_audit={'+'.join(k) or 'none':summarize(rows,k,base) for k in keys}
    assert field_audit['source']['conflicting_groups']==0
    fibers=defaultdict(list)
    for r in rows:fibers[r['after']].append(r)
    classes=Counter(len({r['response'] for r in rs}) for rs in fibers.values())
    witness=fibers[(1,7,59)]
    assert len({r['response'] for r in witness})==3
    # Receiver-local controls. Even a supplied source + trigger with own membership
    # does not suffice to reproduce the full-table diagnostic policy.
    local=[]
    for r in rows:
        for j in range(3):
            local.append(dict(r,receiver=j,own=r['after'][j],response=dict(r['response']).get(j,0)))
    local_audit={'+'.join(k) or 'none':summarize(local,k,('receiver','own')) for k in [(),('source',),('source','trigger'),('source','trigger','leaf')]}
    g=defaultdict(list)
    for r in local:g[fields(r,('receiver','own','source','trigger','leaf'))].append(r)
    local_pair=next([a,b] for rs in g.values() for a,b in combinations(rs,2) if a['response']!=b['response'])
    # Check all view permutations and rooted-tree sibling automorphisms on the reduced selector.
    relabel=0
    for r in rows:
        for vp in permutations(range(3)):
            for a,b in product(permutations((2,3)),permutations((4,5))):
                np=(0,1,*a,*b)
                z=transport(r['after'],vp,np)
                assert reduced(z,vp[r['source']])==transported_response(r['response'],vp,np)
                relabel+=1
    assert classes and max(classes)==3
    assert local_audit['source+trigger+leaf']['conflicting_groups']>0
    return {'original_engine_blob':PIN,'legal_view_masks':len(V),'original_atomic_admitted_events':len(ids),
            'root_transitions':{f'{a}->{b}':n for (a,b),n in sorted(all_transitions.items())},
            'policy_scope_events':len(rows),'scope_excluded_2_to_3':all_transitions[(2,3)],
            'active_global_height_unchanged':sum(r['active'] and r['global_delta']==0 for r in rows),
            'field_audit_given_full_after':field_audit,'response_class_histogram':dict(sorted(classes.items())),
            'three_class_witness':witness,'receiver_local_field_audit':local_audit,'receiver_local_witness':local_pair,
            'relabeling_checks':relabel,'reverse_identity_check':True,
            'native_bridge_status':'NOT_DERIVED','policy':'CONDITIONAL_PR292_PRECOMMIT_ACTION_SET_NOT_INHERITED','gemini_called':False}
if __name__=='__main__':print(json.dumps(main(sys.argv[1]),sort_keys=True,indent=2))
