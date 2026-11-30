"""Run the prospective positive-cover modification with only raw rows."""
import argparse
import json
from collections import Counter
from pathlib import Path
from study import fixture,completions,events,event_lists,receipt,advance
from unbounded import menus


def preparation():
    rows=fixture(2)
    del rows["L0.0"]
    extra=frozenset(("a","b","c"))
    rows["C0"]=(rows["C0"]-{"p0.0"})|extra
    rows["D"]=extra|{"x"}
    for x in rows["D"]:
        rows["W."+x]=frozenset([x])
    return rows


def main(folder):
    rows=preparation()
    current=rows
    trace=[]
    while True:
        t,=completions(current)
        losses=sorted(e for e in events(current,t) if not e[2])
        trace.append(dict(tree=t,losses=losses))
        if len(losses)!=1:
            break
        e,=losses
        trace[-1]["receipt"]=receipt(current,t,e)
        current=advance(current,e)
    possible,universal=menus(rows)
    blocker={v:"C0" for v in rows if v!="C0"}
    blocker["W.x"]="C2"
    candidate=("C2","x",False)
    assert all(rows[v]<=rows[p] for v,p in blocker.items()) and candidate not in events(rows,blocker)
    records=event_lists(rows)
    result=dict(rows={v:sorted(row) for v,row in rows.items()},trace=trace,records=records,
                no_degree=dict(possible=sorted(possible),universal=sorted(universal),blocker=blocker))
    (folder/"cover.json").write_text(json.dumps(result,sort_keys=True,separators=(",",":"))+"\n")
    print("Cover receipts",[s["receipt"] for s in trace if "receipt" in s])
    for mode in ("carried","exists","every"):
        print(mode,Counter(len(r[mode]) for r in records),[(r["first"],r[mode]) for r in records if len(r[mode])==1])
    print("Tree counts",Counter(len(r["trees"]) for r in records),"no degrees",len(possible),len(universal))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("folder",type=Path)
    main(p.parse_args().folder)
