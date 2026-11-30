"""Cross-check the finite solver on every primitive and every returned suffix."""
from collections import Counter,defaultdict
from itertools import product
from math import comb
import json

from dispatch import code
from exchange import run
from resume import lift_reorder
from boundary import resolve


def check(h,q):
    n=comb(h+q-2,h)
    views={}
    expected_actions=defaultdict(set)
    claimed_actions={}
    initial_table_return=0
    stats=Counter()
    for shift,rev in product(range(2*n),(0,1)):
        r,spans=run(h,q,shift,rev)
        nodes=r["nodes"]
        fs=r["nested_path"]
        target=tuple(map(frozenset,r["identity"][3]["target"]))
        boundaries=r["facts"]["parent_boundaries"]
        ready={boundaries[lo] for lo,_,_,_ in spans}|{len(fs)-1}
        k=len(fs[0][0])
        reference=[[sum(1<<v for v,row in enumerate(f) if z in row) for z in range(k)] for f in fs]
        for t,f in enumerate(fs):
            key=code(f)
            verdict,candidates=resolve(f,nodes)
            if t not in ready:
                assert verdict=="wait"
                continue
            assert verdict!="wait" and target in candidates
            if verdict=="ambiguous":
                assert len(candidates)==n+1
            else:
                assert candidates==(target,)
                assert (t==len(fs)-1)==(verdict=="stop")
                assert lift_reorder(f,nodes,target)==reference[t:]
            stats[verdict+"_visits"]+=1
            expected_actions[key].add(target)
            claimed_actions[key]=set(candidates)
            views[key]=verdict
            if all(f[p]==fs[0][p] for p in nodes[0]):
                assert f!=fs[0]
                initial_table_return+=1
        stats["frames"]+=len(fs)
    assert claimed_actions==expected_actions
    return dict(h=h,q=q,visits=stats,distinct_decisions=Counter(views.values()),
                decisions_with_initial_parent_table=initial_table_return)


if __name__=="__main__":
    print(json.dumps([check(h,q) for h,q in product((2,3),(3,4))],indent=2,sort_keys=True))
