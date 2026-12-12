#!/usr/bin/env python3
"""Independent finite test of complete v16.34 signature loss against PR292 conditional policy.
Pinned sources: original v16.34 producer.py Git blob 2de7a5016f93ca8b664921e1a7f44486396e18a5
and original v16.26 engine.py blob c10ac57f988a439144e21898bd2b33ece0838a9b
at archive 0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8.
Reimplements original M/E/P formulas; no original-module execution in this packet.
No Gemini or external AI review.
"""
from itertools import combinations, product
from collections import defaultdict
import json
P=(-1,0,0,0,1,1);K={1,2,3}
V=[m for m in range(1,64,2) if all(v==0 or m&(1<<P[v]) for v in range(6) if m&(1<<v))]
def members(m):return {v for v in range(6) if m&(1<<v)}
def tau(z,k):
    U=set().union(*(members(m) for m in z))
    kids={v for v in U if v and P[v]==k}
    if not kids:return 0
    return next(r for r in range(1,4) if any(kids<=set().union(*(members(z[j]) for j in S)) for S in combinations(range(3),r)))
def signature(z):
    U=set().union(*(members(m) for m in z));rows=[]
    for k in range(6):
        kids={v for v in U if v and P[v]==k}
        M=[()] if not kids else [S for S in combinations(range(3),tau(z,k)) if kids<=set().union(*(members(z[j]) for j in S))]
        ess=set.intersection(*(set(s) for s in M)) if M else set()
        E=tuple(sorted((i,c) for i in ess for c in members(z[i]) if c and P[c]==k))
        participation=tuple(sum(i in S for S in M) for i in range(3))
        rows.append((tuple(M),E,participation))
    return tuple(rows)
def test():
    rows=[]
    for before in product(V,repeat=3):
        if set().union(*(members(m) for m in before))!=set(range(6)):continue
        for source in range(3):
            for leaf in (1,2,3):
                if not(before[source]>>leaf&1) or any(P[v]==leaf and before[source]>>v&1 for v in range(1,6)):continue
                after=list(before);after[source]&=~(1<<leaf);after=tuple(after)
                if set().union(*(members(m) for m in after))!=set(range(6)) or (tau(before,0),tau(after,0))!=(1,2):continue
                D={j:K-members(after[j]) for j in range(3) if j!=source};d=min(map(len,D.values()))
                sig=signature(after)
                for receiver in range(3):
                    if receiver==source:continue
                    gain=tuple(sorted(D[receiver])) if len(D[receiver])==d else ()
                    other=next(j for j in range(3) if j not in (source,receiver))
                    eligible=int(len(D[receiver])<=len(D[other]))
                    assert gain==(tuple(sorted(D[receiver])) if eligible else ())
                    rows.append(dict(before=before,after=after,source=source,leaf=leaf,
                                     receiver=receiver,own=after[receiver],gain=gain,
                                     sig=sig,root=sig[0],eligible=eligible,other_deficit=len(D[other])))
    assert len(rows)==5442
    results={}
    for name,fields in {
        'receiver_only':('receiver','own','source'),
        'root_full_M_E_P':('receiver','own','source','root'),
        'all_parents_full_M_E_P':('receiver','own','source','sig'),
        'all_signatures_plus_lost_child':('receiver','own','source','sig','leaf'),
        'relative_deficit_bit':('receiver','own','source','eligible'),
    }.items():
        groups=defaultdict(list)
        for row in rows:groups[tuple(row[k] for k in fields)].append(row)
        bad=[v for v in groups.values() if len({a['gain'] for a in v})>1]
        out=dict(groups=len(groups),conflicts=len(bad),affected_instances=sum(map(len,bad)))
        if bad:
            a,b=next((a,b) for group in bad for a,b in combinations(group,2) if a['gain']!=b['gain'])
            out['witness']=[{k:x[k] for k in ('before','after','source','leaf','receiver','own','gain')} for x in (a,b)]
        results[name]=out
    assert results['root_full_M_E_P']['conflicts']==36
    assert results['all_parents_full_M_E_P']['conflicts']==54
    assert results['all_parents_full_M_E_P']['affected_instances']==222
    assert results['all_signatures_plus_lost_child']['conflicts']==54
    assert results['relative_deficit_bit']['conflicts']==0
    return {'active_original_semantics_events':2721,'receiver_cases':len(rows),
            'signatures':'original-v16.34-formulas-independent-reimplementation',
            'response':'NEW conditional all-minimum-deficit-gain-set from PR292',
            'comparison_bit_source':'SUPPLIED computed from other nonsource view, NOT delivered natively',
            'results':results,'native_bridge_status':'NOT_DERIVED','gemini_called':False}
if __name__=='__main__':print(json.dumps(test(),indent=2,sort_keys=True))
