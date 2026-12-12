#!/usr/bin/env python3
"""Independent fixed-fixture audit; no Gemini and no inherited source execution.
Pinned sources: v16.26 engine c10ac57f988a439144e21898bd2b33ece0838a9b;
v16.53 producer 0501a1b32c0a660646ff95ecbb8a37a8f2e04b80;
v16.54 mechanisms ab3541cba29d5e1ebd4fe6c56128daf020c1a81f.
"""
from itertools import product,combinations
from collections import Counter
import math,json

P=(-1,0,0,0,1,1)
V=tuple(m for m in range(1,1<<6,2)
        if all(i==0 or m&(1<<P[i]) for i in range(6) if m&(1<<i)))
def support(m): return {i for i in range(6) if m&(1<<i)}
def union(z): return set().union(*(support(m) for m in z))
def rootcover(z):
    K={1,2,3}
    return next(k for k in range(1,4) if any(
        K<=set().union(*(support(z[i]) for i in S))
        for S in combinations(range(3),k)))
def proper(c):
    return {i for i in range(1,6) if P[i]==c}
def source_gate(z,s,c):
    return bool(z[s]&(1<<c)) and not any(z[s]&(1<<v) for v in proper(c))
def accept(z,s,c):
    if not source_gate(z,s,c):return None
    out=list(z);out[s]&=~(1<<c);out=tuple(out)
    return out if union(z)==union(out)==set(range(6)) else None
def run():
    counts=Counter()
    for z in product(V,repeat=3):
        if union(z)!=set(range(6)):continue
        for s in range(3):
            for c in (1,2,3):
                out=accept(z,s,c)
                if out is None or (rootcover(z),rootcover(out))!=(1,2):continue
                counts['admitted_root_rises']+=1
                descendant_write_set=proper(c)&support(z[s])
                assert not descendant_write_set
                counts['m9_clear_role_would_write_zero_descendants']+=1
                if not proper(c):
                    counts['child_has_no_proper_descendants']+=1
                else:
                    counts['child_has_descendants_but_source_has_none']+=1
                # M9's only pre-deletion helper changes proper descendants, never root children.
                assert proper(c).isdisjoint({1,2,3})
                counts['prewrite_cannot_change_root_child_support']+=1
    assert counts['admitted_root_rises']==2721
    assert counts['m9_clear_role_would_write_zero_descendants']==2721
    A=(1,23,47);Q=(5,23,43)
    Z1=accept(A,2,2);Z2=accept(Q,0,2)
    assert Z1==Z2==(1,23,43)
    assert rootcover(A)==1 and rootcover(Q)==2 and rootcover(Z1)==2
    # A post-state-only deterministic response must be equal for A and Q,
    # contradicting the required active-response / quiet-identity pair.
    counts['matched_post_state_history_collision']=1
    arities=[2*math.comb(h+q-2,h) for h in (2,3) for q in (3,4)]
    assert arities==[6,12,8,20]
    return {
      'source_status':'READ_INSPECTED_ORIGINAL_CALLERS; INDEPENDENT_REIMPLEMENTATION',
      'legal_masks':len(V),'counts':dict(counts),
      'm9_original_case_root_arities':arities,
      'fixed_active_before':A,'fixed_quiet_before':Q,'identical_after':Z1,
      'lower_bound':'At least two receiver-accessible provenance classes (one classical bit) required for deterministic active-versus-quiet response, assuming identical other receiver inputs.',
      'source_footprint':'v16.53 clear_role writes proper descendants only; admitted v16.26 deletion source holds none. M9 cannot supply sibling-root-child compensation through that helper.',
      'native_bridge_status':'NOT_DERIVED','gemini_called':False}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
