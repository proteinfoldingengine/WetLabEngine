"""Count consecutive physical edits over the full archived (4,3) star domain."""
from collections import Counter, defaultdict
import json
from replay import ORDERS, STOP, archive, edit, label_map, physical, pretty, show


def event_counts(routes):
    counts=defaultdict(Counter)
    for sites,labels in ORDERS:
        lookup=label_map(labels)
        for start,(_,_,path) in routes.items():
            rows=physical(start,sites,lookup)
            e1=STOP
            e2=STOP
            if len(path)>1:
                q=physical(path[1],sites,lookup)
                e1=edit(rows,q)
                if len(path)>2:
                    e2=edit(q,physical(path[2],sites,lookup))
            counts[rows][e1,e2]+=1
    assert len(counts)==2401 and all(sum(c.values())==144 for c in counts.values())
    return counts


def census(routes):
    counts=event_counts(routes)
    totals=Counter()
    hist=defaultdict(Counter)
    witnesses={}
    for rows,pairs in sorted(counts.items()):
        next_by_first=defaultdict(Counter)
        for (first,second),n in pairs.items():
            next_by_first[first][second]+=n
        if len(next_by_first)==1 and STOP not in next_by_first:
            totals["unconditional_unique_first"]+=1
        for first,seconds in next_by_first.items():
            if first is None:
                continue
            is_loss=first[2]==-1
            if is_loss:
                totals["observed_first_loss_groups"]+=1
            if len(seconds)!=1:
                continue
            second=next(iter(seconds))
            if second is None or first[0]==second[0]:
                continue
            n=sum(seconds.values())
            if len(next_by_first)==1:
                totals["unconditional_two_different_sites"]+=1
            if not is_loss:
                continue
            transfer=second[1:]==(first[1],1)
            categories=["unique_remote_after_loss"]
            if transfer:
                categories.append("unique_remote_gain_of_lost_label")
            for key in categories:
                totals[key]+=1
                hist[key][n]+=1
                if n>witnesses.get(key,{}).get("presentations",0):
                    witnesses[key]={"rows":show(rows),"first":pretty(first),"next":pretty(second),
                                    "presentations":n}
    for key in ("unconditional_two_different_sites","unique_remote_gain_of_lost_label","unique_remote_after_loss","unconditional_unique_first"):
        totals.setdefault(key,0)
    return {"states":len(counts),"presentations":sum(sum(v.values()) for v in counts.values()),
            "counts":dict(totals),"support_histograms":{k:dict(v) for k,v in hist.items()},
            "maximum_support_witnesses":witnesses}


if __name__=="__main__":
    print(json.dumps(census(archive()),indent=2,sort_keys=True))
