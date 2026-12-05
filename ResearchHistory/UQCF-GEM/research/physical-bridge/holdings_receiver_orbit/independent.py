"""Independent analytic checks of topology, first edit, terminal target and physical receiver symmetry."""
from collections import Counter
from hashlib import sha256
from itertools import permutations,product
import json
from pathlib import Path

def topology():
    # Sites 1,2,5 attach only to root. 6 and 7 could parent one another only as unary sites.
    maps=[]
    for flags in product((False,True),repeat=5):
        p=[-1,0,0,0,0,0,0,0,0]
        for (v,hub),flag in zip(((3,2),(4,2),(6,5),(7,5),(8,5)),flags):
            if flag:p[v]=hub
        if p.count(2)!=1 and p.count(5)!=1:maps.append(p)
    return sorted(maps)

def validate(data):
    parents=topology()
    assert sorted(data["unbounded"])==parents
    assert data["bounded"]==[p for p in parents if p.count(0)<=3]
    primary=[];endpoints=[];counts=Counter();retained=0
    for outer,tips,ternary,labels in product(permutations((1,2,5)),permutations((3,4)),
                                            permutations((6,7,8)),permutations(range(6))):
        start=sum({1:1,2:2,5:2}[v] for v in outer[:outer.index(2)])
        pos=labels.index(2)
        leaf=tips[pos-start] if start<=pos<start+2 else 0
        endpoints.append(str(leaf))
        local=tuple(x for x in labels if x in (0,1,2))
        # Binary input must already occupy its two correct local role slots.
        cohort=outer.index(2)<outer.index(5) and local==(tips[0]-3,tips[1]-3,2)
        primary.append(str(leaf) if cohort else '-')
        if cohort:
            counts[leaf]+=1
            if leaf:
                assert outer==(1,2,5) and leaf==tips[1] and pos==2
                retained+=1
    assert data["endpoints_sha256"]==sha256(''.join(endpoints).encode()).hexdigest()
    assert ''.join(primary)==data["cohort"] and data["cohort_retention"]==retained
    assert data["paired"]==len(primary)//2
    a,b=sorted(data["focal"].values(),key=lambda x:x["outcome"][1])
    assert a["outcome"]==[1,3,1] and b["outcome"]==[1,4,1]
    assert len(a["edits"])==len(b["edits"])==43 and a["peak"]==b["peak"]==[1,1,1]
    for x,y in zip(a["edits"],b["edits"]):
        lab,site=divmod(x//2,9)
        lab={0:1,1:0}.get(lab,lab);site={3:4,4:3}.get(site,site)
        assert y==2*(9*lab+site)+x%2
    return dict(parent_maps=len(parents),bounded_maps=len(data["bounded"]),cohort=sum(counts.values()),
                receivers=dict(counts),continuous=retained,all_presentations=len(primary),pairs=data["paired"])

if __name__=="__main__":
    d=json.loads(Path(__file__).with_name("paths.json").read_text())
    result=validate(d)
    for field,value in (("bounded",[]),("unbounded",d["unbounded"][:-1]),("paired",0),
                        ("cohort",d["cohort"].replace("3","4")),("endpoints_sha256","0")):
        try:validate({**d,field:value})
        except AssertionError:continue
        raise AssertionError("accepted substituted "+field)
    print(json.dumps({**result,"rejected_controls":5},sort_keys=True,indent=2))
