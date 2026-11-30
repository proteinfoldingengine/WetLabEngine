"""Exact indexed observational equivalence for every visit in the finite source panel."""
from collections import Counter
from itertools import product
from math import comb
import json

from dispatch import code
from exchange import run
from resume import recover

WAIT=("wait",)
STOP=("stop",)


def classify(groups):
    counts=Counter()
    for outcomes,futures,accepted in groups.values():
        counts["distinct_observations"]+=1
        has_swap=any(op[0]=="swap" for op in outcomes)
        if outcomes=={WAIT}:
            counts["wait_only"]+=1
            continue
        counts["observations_at_a_decision"]+=1
        counts["one_decision" if len(outcomes)==1 else "ambiguous_decision"]+=1
        counts["one_complete_suffix" if len(futures)==1 else "ambiguous_suffix"]+=1
        counts["stop_and_swap"]+=STOP in outcomes and has_swap
        counts["wait_and_swap"]+=WAIT in outcomes and has_swap
        counts["multiple_distinct_swaps"]+=sum(op[0]=="swap" for op in outcomes)>1
        counts["max_distinct_outcomes"]=max(counts["max_distinct_outcomes"],len(outcomes))
        if accepted:
            assert WAIT not in outcomes and len(outcomes)==len(futures)==1
            counts["recognized_by_structural_decoder"]+=1
    return counts


def state_groups(h,q):
    state_codes,prefix_codes,suffix_codes={},{},{}
    views=[{},{}]
    def index(table,value):
        return table.setdefault(value,len(table)+1)
    recognized_visits=0
    for shift,rev in product(range(2*comb(h+q-2,h)),(0,1)):
        r,spans=run(h,q,shift,rev)
        fs,nodes=r["nested_path"],r["nodes"]
        bounds=r["facts"]["parent_boundaries"]
        decisions={bounds[lo]:("swap",i,j) for lo,hi,i,j in spans}
        decisions[len(fs)-1]=STOP
        sequence=[index(state_codes,code(f)) for f in fs]
        futures=[0]*len(fs)
        following=0
        for t in reversed(range(len(fs))):
            following=index(suffix_codes,(sequence[t],following))
            futures[t]=following
        prefix=0
        for t,s in enumerate(sequence):
            prefix=index(prefix_codes,(prefix,s))
            rows=tuple(frozenset(fs[t][v]) for v in nodes[0])
            recognized=recover(rows,h,len(fs[t][0])) is not None
            recognized_visits+=recognized
            for groups,key in zip(views,(s,prefix)):
                if key not in groups:
                    groups[key]=(set(),set(),recognized)
                ops,futs,_=groups[key]
                ops.add(decisions.get(t,WAIT))
                futs.add(futures[t])
    return dict(h=h,q=q,state_only=classify(views[0]),entire_prefix=classify(views[1]),
                structurally_recognized_visits=recognized_visits)


if __name__=="__main__":
    result=[state_groups(h,q) for h,q in product((2,3),(3,4))]
    assert sum(r["structurally_recognized_visits"] for r in result)==568
    print(json.dumps(result,indent=2,sort_keys=True))
