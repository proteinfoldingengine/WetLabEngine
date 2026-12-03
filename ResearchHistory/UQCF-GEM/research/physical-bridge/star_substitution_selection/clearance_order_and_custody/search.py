from collections import Counter, defaultdict
from itertools import combinations, permutations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"clearance_return_memory"))
from matched_calls import m9, run
from copy import deepcopy
import json


def physical(row, inverse):
    return tuple(tuple(sorted(inverse[j] for j in s)) for s in row)


def case_at(arm,priority,shift):
    enc = {j: rank for rank,j in enumerate(priority)}
    c = deepcopy(next(m9(None)))
    if arm == 1:
        c["identity"][2][5].remove(2)
    for rows in (c["identity"][2], c["identity"][3]["target"]):
        rows[:] = [sorted(enc[j] for j in row) for row in rows]
    c["identity"][3]["shift"]=shift
    return c


class Trace:
    def __init__(self, arm, priority, shift, r):
        self.key = (arm,priority,shift)
        self.roots = [physical(p,priority) for p in r["path"]]
        self.fine = [physical(r["nested_path"][n],priority) for n in r["facts"]["parent_boundaries"]]
        self.edits = []
        self.losses = []
        live = {tip for c in r["nodes"][0] for tip in r["nodes"][c]}
        for i,(a,b) in enumerate(zip(self.roots,self.roots[1:])):
            slot, = [s for s in range(len(a)) if a[s]!=b[s]]
            x, = set(a[slot]) ^ set(b[slot])
            change = []
            grades = {}
            if x in a[slot]:
                v = r["nodes"][0][slot]
                for t in r["nodes"][v]:
                    if x in self.fine[i][t]:
                        y, = self.fine[i+1][t]
                        change.append((t,x,y))
                        grades[t] = int(t in live)
                        live.discard(t)
            self.edits.append(tuple(change))
            self.losses.append(grades)


def matches(a,b):
    assert a.fine[0]==b.fine[0]
    n=0
    for p,q in zip(reversed(a.roots),reversed(b.roots)):
        if p!=q:
            break
        n+=1
    ia,ib=len(a.roots)-n,len(b.roots)-n
    hits=[]
    for k in range(n-1):
        i,j=ia+k,ib+k
        if a.fine[i]!=b.fine[j] or a.edits[i]!=b.edits[j]:continue
        for t,x,y in a.edits[i]:
            if a.losses[i][t]!=b.losses[j][t]:
                hits.append(dict(boundaries=[i,j], grades=[a.losses[i][t],b.losses[j][t]], tip=t,
                                 removed=x, added=y, common_suffix_edges=n-1))
    return hits


def scan():
    counts=Counter(encoding_pairs_with_live_grade_difference=0, shift_pairs_with_live_grade_difference=0)
    examples={}
    for arm in (0,1):
        by_start=defaultdict(list)
        for order in permutations(range(5)):
            by_shift=[]
            for shift in range(6):
                record,errors=run(case_at(arm,order,shift))
                if errors:
                    counts["rejected_calls"]+=1
                    continue
                counts["verified_calls"]+=1
                t=Trace(arm,order,shift,record)
                by_shift.append(t)
                if shift==1:by_start[t.fine[0]].append(t)
            for a,b in combinations(by_shift,2):
                score("shift",a,b,counts,examples)
        for group in by_start.values():
            for a,b in combinations(group,2):
                score("encoding",a,b,counts,examples)
    return dict(counts=counts,first_witness=examples)


def score(kind,a,b,counts,examples):
    counts[kind+"_exact_start_pairs"]+=1
    hits=matches(a,b)
    if hits:
        counts[kind+"_pairs_with_live_grade_difference"]+=1
        counts[kind+"_matched_tip_comparisons_with_difference"]+=len(hits)
        examples.setdefault(kind,dict(a=a.key,b=b.key,hit=hits[0]))


if __name__=="__main__":
    print(json.dumps(scan(),sort_keys=True,indent=2))
