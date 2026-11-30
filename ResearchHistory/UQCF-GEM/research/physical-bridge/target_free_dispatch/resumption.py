"""Exercise the phase-free criterion at every nested frame of every admitted path."""
from collections import Counter
from itertools import product
from math import comb
import json

from dispatch import setup_cut
from exchange import run
from resume import resume


def check(h,q,s,rev):
    record,spans=run(h,q,s,rev)
    nodes,fs=record["nodes"],record["nested_path"]
    k=len(fs[0][0])
    all_masks=[[sum(1<<v for v,row in enumerate(frame) if z in row) for z in range(k)] for frame in fs]
    expected=tuple(frozenset(row) for row in record["identity"][3]["target"])
    bounds=record["facts"]["parent_boundaries"]
    _,entry=setup_cut(record)
    operation_boundaries={bounds[x] for span in spans for x in span[:2]}|{entry,len(fs)-1}
    counts=Counter(runs=1,frames=len(fs))
    focal=None
    for t,f in enumerate(fs):
        outcome=resume(f,nodes)
        if outcome is None:
            continue
        target,markers,masks=outcome
        assert t in operation_boundaries and target==expected and masks==all_masks[t:]
        counts["acceptances"]+=1
        counts["completed_stops" if len(masks)==1 else "active_starts"]+=1
        counts["first_row_acceptances"]+=int(0 in markers)
        if (h,q,s,rev,t)==(2,4,7,0,124):
            focal=dict(markers=markers, remaining_nested_edits=len(masks)-1,
                       remaining_parent_edits=len(record["path"])-1-bounds.index(t))
    if s in [0,*range(comb(h+q-2,h),2*comb(h+q-2,h))]:
        assert resume(fs[entry],nodes) is None
    return counts,focal


def main():
    total,registered=Counter(),Counter()
    focal=None
    by_case=[]
    for h,q in product((2,3),(3,4)):
        for s,rev in product(range(2*comb(h+q-2,h)),(0,1)):
            counts,detail=check(h,q,s,rev)
            total.update(counts)
            if detail:
                focal=detail
            if (s,rev)==(1,1):
                registered.update(counts)
                by_case.append(dict(h=h,q=q,**counts))
    assert focal
    return dict(panel=total,registered=registered,registered_cases=by_case,focal_124=focal)


if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
