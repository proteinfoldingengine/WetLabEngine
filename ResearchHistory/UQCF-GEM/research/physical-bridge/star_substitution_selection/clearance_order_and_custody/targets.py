"""Exploratory search varying the common target layout, keeping both arms' complete entry fixed."""
from collections import Counter
from itertools import combinations, permutations
import json
from search import case_at, matches, run, Trace
from custody import ledger, losses


def scan():
    order=tuple(range(5))
    base=case_at(0,order,1)
    original=tuple(tuple(row) for row in base["identity"][3]["target"])
    counts=Counter()
    witnesses=[]
    for target in sorted(set(permutations(original))):
        valid=[]
        records={}
        for shift in range(6):
            c=case_at(0,order,shift)
            c["identity"][3]["target"]=[list(row) for row in target]
            r,errors=run(c)
            if errors:
                counts["rejected_calls"]+=1
                continue
            counts["verified_calls"]+=1
            records[shift]=r
            valid.append(Trace(0,order,shift,r))
        counts["targets"]+=1
        for a,b in combinations(valid,2):
            counts["verified_shift_pairs"]+=1
            hits=matches(a,b)
            if hits:
                counts["pairs_with_difference"]+=1
                shifts=[a.key[-1],b.key[-1]]
                runs=[records[k] for k in shifts]
                events=[ledger(r["nested_path"],r["nodes"]) for r in runs]
                for hit in hits:
                    observed=[]
                    for r,ev,n in zip(runs,events,hit["boundaries"]):
                        cut,=[e for e in losses(r,ev,n) if e[:2]==(hit["tip"],hit["removed"])]
                        observed.append(len(cut[3]))
                    assert observed==hit["grades"]
                witnesses.append(dict(target=target,shifts=shifts,hits=hits))
    assert counts["targets"]==360 and counts["verified_shift_pairs"]==1080 and len(witnesses)==2
    return dict(counts=counts,witnesses=witnesses)


if __name__=="__main__":
    print(json.dumps(scan(),sort_keys=True,indent=2))
