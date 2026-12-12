#!/usr/bin/env python3
"""Complete minimum-deficit *all tied* precommit construction on the fixed Genesis fixture.
Uses the independently reimplemented original v16.26/v16.34 semantics from symmetry_test.py.
This is a NEW proposed transaction, not an unchanged native operation.
No Gemini or external AI reviewer is called.
"""
from itertools import product, permutations
from collections import Counter
import json
from symmetry_test import P,N,VIEW_COUNT,V,covered,loss,validate_bundle,q,permute,NODE_PERMS,VIEW_PERMS,choices

def completion(z,s,c):
    after=loss(z,s,c)
    if after is None: return None
    K={v for v in range(1,N) if P[v]==0}
    deficits={j:K-{v for v in range(1,N) if after[j]&(1<<v)}
              for j in range(VIEW_COUNT) if j!=s}
    d=min(map(len,deficits.values()))
    receivers=[j for j,missing in deficits.items() if len(missing)==d]
    edits=frozenset((j,v) for j in receivers for v in deficits[j])
    assert d>=1 and edits and all(j!=s for j,v in edits)
    return d,tuple(receivers),edits

def run():
    counts=Counter();first_two=None
    assert len(V)==20
    for z in product(V,repeat=VIEW_COUNT):
        if not covered(z):continue
        for s in range(VIEW_COUNT):
            for c in (1,2,3):
                result=completion(z,s,c)
                if result is None: continue
                d,receivers,edits=result
                counts['events']+=1
                counts[f'deficit_{d}_minimizers_{len(receivers)}']+=1
                expected=None
                for order in permutations(sorted(edits)):
                    path=validate_bundle(z,s,c,order)
                    last=path[-1]
                    if expected is None:expected=last
                    assert last==expected and q(last)==q(z)
                    counts['valid_precommit_orders']+=1
                # Entire selected set, not an ordered first receiver, is equivariant.
                for vp in VIEW_PERMS:
                    for np in NODE_PERMS:
                        y=permute(z,vp,np)
                        transformed=completion(y,vp[s],np[c])
                        assert transformed is not None
                        transformed_edits={(vp[j],np[v]) for j,v in edits}
                        assert transformed_edits==set(transformed[2])
                        counts['relabeled_set_checks']+=1
                if len(edits)==4 and first_two is None:
                    first_two={'before':list(z),'after':list(loss(z,s,c)),
                               'source':s,'lost_child':c,
                               'minimum_deficit':d,'receivers':list(receivers),
                               'unordered_gain_set':[list(pair) for pair in sorted(edits)],
                               'post_compensation':list(expected)}
    assert counts['events']==2721
    assert (counts['deficit_1_minimizers_1'],
            counts['deficit_1_minimizers_2'],
            counts['deficit_2_minimizers_1'],
            counts['deficit_2_minimizers_2'])==(1314,1224,18,165)
    assert counts['valid_precommit_orders']==7758
    assert counts['relabeled_set_checks']==2721*len(VIEW_PERMS)*len(NODE_PERMS)
    # The original matched quiet Q->Z is not in the trigger domain; no compensation.
    quiet=(5,23,43)
    z=list(quiet);z[0]&=~(1<<2);z=tuple(z)
    assert z==(1,23,43)
    assert completion(quiet,0,2) is None
    return {'counts':dict(counts),
            'four_gain_example':first_two,
            'scope':'fixed_six_vertex_tree_three_views_root_child_1_to_2_rises',
            'status':'CONDITIONAL_NEW_MIN_DEFICIT_ALL_TIED_TRANSACTION_NO_NATIVE_DISPATCH_NO_GEMINI'}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
