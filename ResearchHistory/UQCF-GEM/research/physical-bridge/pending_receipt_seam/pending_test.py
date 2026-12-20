#!/usr/bin/env python3
"""Standalone audit of original v16.26 receipt and v16.34 exact-profile semantics.
No original module imported; this explicitly reimplements the pinned functions.
An EXPLICIT NEW transaction is distinguished from unchanged inherited code.
"""
from itertools import product,combinations,permutations
from collections import Counter
import json
p=(-1,0,0,0,1,1)
N=6

def members(mask): return frozenset(v for v in range(N) if mask&(1<<v))
def legal(mask):
    a=members(mask)
    return 0 in a and all(v==0 or p[v] in a for v in a)
V=tuple(m for m in range(1,1<<N,2) if legal(m))
def union(z): return frozenset().union(*(members(x) for x in z))
def root_kids(z,parent):return {v for v in union(z) if v and p[v]==parent}
def tau(z,parent):
    K=root_kids(z,parent)
    if not K:return 0
    return next(r for r in range(1,len(z)+1) if any(K <= set().union(*(members(z[i]) for i in S)) for S in combinations(range(len(z)),r)))
def q(z):return tuple(tau(z,v) for v in range(N))
def h(z):return max((1,*q(z)))
def original_atomic(z,s,c):
    assert legal(z[s]) and (z[s]&(1<<c)) and c!=0
    assert not any(p[v]==c and (z[s]&(1<<v)) for v in range(1,N))
    zz=list(z);zz[s]&=~(1<<c);zz=tuple(zz)
    if union(zz)!=union(z):return None
    k=p[c];old=tau(z,k);new=tau(zz,k); K=root_kids(z,k)
    covers=[S for S in combinations(range(len(z)),old) if K<=set().union(*(members(z[i]) for i in S))]
    trig=bool(covers) and all(not K<=set().union(*(members(zz[i]) for i in S)) for S in covers)
    return {'before':z,'after':zz,'index':s,'leaf':c,'parent':k,'tau_before':old,'tau_after':new,'h_before':h(z),'h_after':h(zz),'trigger':trig}
def adj(a,b):return sum((x^y).bit_count() for x,y in zip(a,b))==1 and q(a)==q(b)
def selector(r):
    z=r['after'];s=r['index'];k=r['parent'];K=root_kids(z,k)
    if (r['tau_before'],r['tau_after'])!=(1,2):return []
    out=[]
    for j in range(len(z)):
        if j==s:continue
        missing=K-members(z[j])
        if len(missing)==1:
            c=next(iter(missing)); add=list(z);add[j]|=1<<c; add=tuple(add)
            if legal(add[j]):out.append((j,c))
    return out
def transact(r):
    options=selector(r)
    if len(options)!=1:return {'status':'abstain','candidate_count':len(options)}
    j,c=options[0];b=list(r['before']);b[j]|=1<<c;b=tuple(b)
    a=r['before'];d=original_atomic(b,r['index'],r['leaf'])
    assert d is not None and adj(a,b) and adj(b,d['after'])
    assert q(d['after'])==q(a) and d['trigger'] is False
    # This compensated loss is NOT the same complete v16.26 receipt as the original A->Z.
    assert d['before']!=r['before'] and d['after']!=r['after']
    return {'status':'candidate','pre_gain':(j,c),'path':[a,b,d['after']],
            'raw_receipt':r,'compensated_receipt':d}
def relabel(z,perm):return tuple(z[i] for i in perm) # new view j = old perm[j]
def main():
    A=(1,23,47);Q=(5,23,43)
    active=original_atomic(A,2,2);quiet=original_atomic(Q,0,2)
    assert active['after']==quiet['after']==(1,23,43)
    assert active['trigger'] and not quiet['trigger']
    aa=transact(active);qq=transact(quiet)
    assert aa['status']=='candidate' and aa['pre_gain']==(1,3)
    assert aa['path']==[A,(1,31,47),(1,31,43)]
    assert qq['status']=='abstain' and qq['candidate_count']==0
    # Show the post-loss candidate is a profile-changing edge refused by original adj:
    Z=active['after']; E=aa['path'][-1]
    assert not adj(Z,E) and q(Z)!=q(E) and adj(A,aa['path'][1])
    # Strong exact-event no-go: an original factor ending at Z is deletion-only,
    # therefore it cannot adopt E (strict superset at receiver).
    assert E[1]&~Z[1] and all(not (Z[i]&~A[i]) for i in range(3))
    totals=Counter(); example_counter={}
    for z in product(V,repeat=3):
      if union(z)!=set(range(N)):continue
      for s in range(3):
       for c in range(1,N):
        if not(z[s]&(1<<c)) or any(p[v]==c and z[s]&(1<<v) for v in range(1,N)):continue
        r=original_atomic(z,s,c)
        if r is None or r['parent']!=0 or (r['tau_before'],r['tau_after'])!=(1,2):continue
        totals['root_rises']+=1
        opts=selector(r); totals['candidate_'+str(len(opts))]+=1
        if len(opts)==1:
            out=transact(r);assert out['status']=='candidate'
            totals['exact_profile_two_step_verified']+=1
    for perm in permutations(range(3)):
        a=relabel(A,perm);q0=relabel(Q,perm)
        ra=original_atomic(a,perm.index(2),2)
        rq=original_atomic(q0,perm.index(0),2)
        oa=transact(ra);oq=transact(rq)
        assert oa['pre_gain']==(perm.index(1),3)
        assert oq['status']=='abstain' and oq['candidate_count']==0
        totals['transported_fixed_pairs_pass']+=1
    return {'original_source_pins':{'v16.26_engine':'c10ac57f988a439144e21898bd2b33ece0838a9b','v16.34_producer':'2de7a5016f93ca8b664921e1a7f44486396e18a5'},
      'active':{'receipt_trigger':active['trigger'],'raw':[list(x) if isinstance(x,tuple) else x for x in (A,active['after'])], 'precommit_path':list(map(list,aa['path'])),'compensated_trigger':aa['compensated_receipt']['trigger']},
      'quiet':{'receipt_trigger':quiet['trigger'],'raw':[list(x) for x in (Q,quiet['after'])], 'new_gain':False},
      'all_covered_view_domain':{'legal_views':len(V),'counts':dict(totals)},
      'status':'NEW_CONDITIONAL_TRANSACTION_NOT_INHERITED_NOT_INDEPENDENTLY_REVIEWED'}
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
