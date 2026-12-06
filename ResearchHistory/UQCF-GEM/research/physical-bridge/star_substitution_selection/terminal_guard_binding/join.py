"""Enumerate complete calls compatible with the earlier registered joined histories."""
from collections import Counter
from itertools import permutations
from pathlib import Path
import json
import sys

siblings = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(siblings / "after_custody_coalescence"))
from witness import TARGET, case_at, run


def produce(target, shift):
    case = case_at(0, tuple(range(5)), shift)
    case["identity"][3]["target"] = [list(row) for row in target]
    return run(case)


def study():
    refs = []
    for shift, boundary in ((2,22),(4,30)):
        r, errors = produce(TARGET, shift)
        assert not errors
        primitive = r["facts"]["parent_boundaries"][boundary]
        refs.append((shift,boundary,r["path"][boundary],r["nested_path"][:primitive+1]))
    counts = [Counter() for _ in refs]
    examples = [{} for _ in refs]
    outcomes = [set() for _ in refs]
    total = Counter()
    for target in sorted(set(permutations(tuple(row) for row in TARGET))):
        for shift in range(6):
            r, errors = produce(target,shift)
            if errors:
                total["rejected"] += 1
                continue
            total["accepted"] += 1
            bounds = r["facts"]["parent_boundaries"]
            for arm,(refshift,refidx,rows,history) in enumerate(refs):
                state_hits = []
                prefix_hits = []
                for i,p in enumerate(r["path"]):
                    if p != rows or r["nested_path"][bounds[i]] != history[-1]:
                        continue
                    state_hits.append(i)
                    if bounds[i] == len(history)-1 and r["nested_path"][:bounds[i]+1] == history:
                        prefix_hits.append(i)
                for name,hits in [("same_fine_state",state_hits),("same_fine_prefix",prefix_hits)]:
                    if not hits:continue
                    counts[arm][name+"_calls"] += 1
                    for i in hits:
                        future = r["path"][i:]
                        cut = any(4 in a[5] and 4 not in b[5] for a,b in zip(future,future[1:]))
                        key = name+("_cut" if cut else "_retain")
                        counts[arm][key+"_visits"] += 1
                        if not cut and len(future)>1:
                            counts[arm][key+"_nonempty_future"] += 1
                        if shift==refshift:
                            counts[arm][key+"_same_shift"]+=1
                        if name=="same_fine_prefix":
                            outcomes[arm].add(tuple(target[5]))
                        kind=key+("_halt" if len(future)==1 else "_continue")
                        example=dict(shift=shift,target=target,boundary=i,remaining=len(future)-1)
                        if kind not in examples[arm] or (shift==refshift and examples[arm][kind]["shift"]!=refshift):
                            examples[arm][kind]=example
    assert total=={"accepted":1080,"rejected":1080}
    return dict(total=total,arms=[dict(reference_shift=refs[i][0],common_parent=refs[i][2],
                                       counts=counts[i],prefix_final_focal_rows=sorted(outcomes[i]),
                                       examples=examples[i]) for i in range(2)])

if __name__=="__main__":
    print(json.dumps(study(),indent=2,sort_keys=True))
