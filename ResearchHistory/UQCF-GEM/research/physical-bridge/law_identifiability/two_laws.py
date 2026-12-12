#!/usr/bin/env python3
"""Genesis Pin law-identifiability countermodels, no physical rate inferred.
Original mathematical source semantics from v16.26 and v16.34:
0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8
v16.26 engine.py blob c10ac57f988a439144e21898bd2b33ece0838a9b
v16.34 producer.py blob 2de7a5016f93ca8b664921e1a7f44486396e18a5
Independent self-contained finite implementation, not original-module execution.
No Gemini or external AI reviewer.
"""
import json
from itertools import product, combinations, permutations
from collections import Counter
P=(-1,0,0,0,1,1); N=len(P); K=0b1110
VIEW_PERMS=list(permutations(range(3)))
NODE_PERMS=[(0,1,a[0],a[1],b[0],b[1])
            for a in permutations((2,3)) for b in permutations((4,5))]
def members(x):return {v for v in range(N) if x & (1<<v)}
def legal(x):return bool(x&1) and all(v==0 or x&(1<<P[v]) for v in members(x))
V=tuple(x for x in range(1,1<<N,2) if legal(x))
def union(z):
    u=set()
    for x in z:u|=members(x)
    return u
def tau(z,p):
    children={v for v in union(z) if v and P[v]==p}
    if not children:return 0
    return next(k for k in range(1,len(z)+1) if any(
        children <= set.union(set(),*(members(z[j]) for j in ids))
        for ids in combinations(range(len(z)),k)))
def profile(z):return tuple(tau(z,p) for p in range(N))
def atomic(z,s,c):
    if not(z[s] & (1<<c)) or c==0:return None
    if any(P[v]==c and z[s]&(1<<v) for v in range(1,N)):return None
    after=list(z);after[s]&=~(1<<c);after=tuple(after)
    if union(after)!=union(z):return None
    return after
def event(z,s,c):
    after=atomic(z,s,c)
    if after is None or P[c]!=0 or (tau(z,0),tau(after,0))!=(1,2):return None
    return after
def deficits(z,s):
    return {j:K & ~z[j] for j in range(3) if j!=s}
def policy(after,s,strategy):
    d=deficits(after,s)
    if strategy=='minimum_deficit':
        best=min(x.bit_count() for x in d.values())
        candidates=[j for j,x in d.items() if x.bit_count()==best]
    elif strategy=='all_nonsource':
        candidates=list(d)
    else:raise ValueError(strategy)
    return frozenset((j,v) for j in candidates for v in (1,2,3) if d[j]&(1<<v))
def run_transaction(before,s,c,edits):
    expected=profile(before)
    final=None
    for order in permutations(sorted(edits)):
        cur=before
        for j,v in order:
            assert not cur[j]&(1<<v) and j!=s
            nxt=list(cur);nxt[j]|=1<<v;nxt=tuple(nxt)
            assert legal(nxt[j]) and union(nxt)==union(before)
            assert sum((a^b).bit_count() for a,b in zip(cur,nxt))==1
            assert profile(nxt)==expected
            cur=nxt
        tail=atomic(cur,s,c)
        assert tail is not None and union(tail)==union(before)
        assert sum((a^b).bit_count() for a,b in zip(cur,tail))==1
        assert profile(tail)==expected
        if final is None:final=tail
        assert tail==final
    return final, len(list(permutations(sorted(edits))))
def transport(z,vperm,nperm):
    answer=[0]*3
    for j,x in enumerate(z):
        answer[vperm[j]]=sum(1<<nperm[v] for v in members(x))
    return tuple(answer)
def relabeled_actions(actions,vperm,nperm):
    return frozenset((vperm[j],nperm[v]) for j,v in actions)
def main():
    assert len(V)==20
    totals=Counter();sample=None
    for z in product(V,repeat=3):
        if union(z)!=set(range(N)):continue
        for s in range(3):
            for c in (1,2,3):
                after=event(z,s,c)
                if after is None:continue
                totals['active_events']+=1
                a=policy(after,s,'minimum_deficit')
                b=policy(after,s,'all_nonsource')
                if a!=b:
                    totals['distinct_law_predictions']+=1
                    if sample is None:
                        sample=dict(before=z,after=after,source=s,leaf=c,
                                    minimum=sorted(a),all_nonsource=sorted(b))
                totals['extra_gains_full_law']+=len(b)-len(a)
                for name,edits in (('min',a),('full',b)):
                    final,orders=run_transaction(z,s,c,edits)
                    totals[name+'_valid_orders']+=orders
                    # No physical trigger is inferred from existence of legal paths.
                    assert final!=after and profile(after)!=profile(final)
                    for vp in VIEW_PERMS:
                        for np in NODE_PERMS:
                            zz=transport(z,vp,np)
                            aa=event(zz,vp[s],np[c])
                            assert aa==transport(after,vp,np)
                            selected=policy(aa,vp[s],
                                'minimum_deficit' if name=='min' else 'all_nonsource')
                            assert selected==relabeled_actions(edits,vp,np)
                            totals[name+'_relabeling_checks']+=1
    # Genuine fixed active and quiet data. Neither model fires on the quiet transition.
    A=(1,23,47);Q=(5,23,43)
    raw_active=atomic(A,2,2);raw_quiet=atomic(Q,0,2)
    assert raw_active==raw_quiet==(1,23,43)
    assert event(A,2,2)==raw_active and event(Q,0,2) is None
    assert policy(raw_active,2,'minimum_deficit')==frozenset({(1,3)})
    assert policy(raw_active,2,'all_nonsource')==frozenset({(0,1),(0,2),(0,3),(1,3)})
    assert totals['active_events']==2721
    assert totals['distinct_law_predictions']==1332
    assert totals['extra_gains_full_law']==2814
    return dict(counts=dict(totals),witness=sample,
         quiet={'before':Q,'after':raw_quiet,'both_compensation_strategies_inactive':True},
         status='TWO_DISTINCT_COVARIANT_KINEMATIC_COMPLETIONS_NOT_PHYSICAL_LAWS',
         source='independent_reimplementation_of_pinned_original_semantics',
         no_Gemini=True,native_bridge_status='NOT_DERIVED')
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
