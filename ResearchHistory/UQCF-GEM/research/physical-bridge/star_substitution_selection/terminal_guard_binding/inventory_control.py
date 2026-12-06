"""Keep the physical parent input and target fixed while M9 initializes its own tip holdings."""
from collections import Counter
from itertools import combinations,permutations
import json
import sys
from binding import siblings
sys.path.insert(0,str(siblings/"clearance_order_and_custody"))
from search import case_at, physical, run


def study():
    cases=Counter()
    matches=Counter()
    physical_target=None
    for order in permutations(range(5)):
        c=case_at(0,order,1)
        record,errors=run(c)
        assert not errors
        actual=Counter(map(frozenset,physical(record["path"][-1],order)))
        if physical_target is None:physical_target=actual
        assert actual==physical_target
        fine=list(map(frozenset,physical(record["nested_path"][0],order)))
        nodes=record["nodes"]
        full=[v for v in nodes[0] if fine[v]==fine[0]]
        sets={frozenset.union(*(fine[t] for t in nodes[v])) for v in full}
        D,=sets
        inferred=Counter(frozenset(s) for s in combinations(sorted(fine[0]-D),2))
        inferred[D]+=1
        inferred[fine[0]]+=len(full)
        key=",".join(str(i) for i in sorted(D))
        cases[key]+=1
        if inferred==actual:matches[key]+=1
    assert len(cases)==10 and set(cases.values())=={12} and matches=={"0,1":12}
    return dict(verified_calls=sum(cases.values()),physical_input_parent_table_and_target_fixed=True,
                full_tip_roles=cases,formula_matches=matches)

if __name__=="__main__":
    print(json.dumps(study(),indent=2,sort_keys=True))
