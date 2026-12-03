"""An asymmetric P1 state over two symmetric spare holdings, before the actual choice."""
from collections import Counter
from itertools import permutations
import json
from pathlib import Path
import sys

siblings=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(siblings/"clearance_order_and_custody"))
from grade import ledger, repo
sys.path.insert(0,str(siblings/"clearance_return_memory"))
sys.argv[1]=str(repo/"ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary")
from check import geometry, producer, verifier


def study():
    tree,nodes,focal=geometry(2,(0,1,2,3))
    left,right=nodes[focal]
    full=frozenset(range(4))
    rows=[full for v in nodes]
    rows[left],rows[right]={0},{1}
    start=[sum(1<<v for v,row in enumerate(rows) if x in row) for x in range(4)]
    parent=tuple(rows[v] for v in nodes[0])
    def cut(x):
        return tuple(row-{x} if v==focal else row for v,row in zip(nodes[0],parent))
    out=[]
    for early in (2,3):
        choices=Counter()
        last_maps=[]
        for priority in permutations(range(4)):
            path=producer.lift_root_path(start,tree,[1,2],[parent,cut(early),parent,cut(0)],priority,[])
            assert verifier.path_check(tree,4,[1,2],path,start,path[-1])==0
            assert path[0]==path[2]==start
            frames=[[[x for x,mask in enumerate(raw) if mask&(1<<v)] for v in nodes] for raw in path]
            edits=ledger(frames,[nodes[v] for v in nodes])
            assert edits[:2]==[(focal,early,"-",(focal,)),(focal,early,"+",())]
            assert edits[2][0]==left and edits[2][2]=="+" and edits[2][1] in (2,3)
            chosen=edits[2][1]
            choices[chosen]+=1
            assert edits[3:]==[(left,0,"-",(left,)),(focal,0,"-",(focal,left))]
            parents={child:v for v,children in nodes.items() for child in children}
            locations={(v,x):v for v,row in enumerate(rows) for x in row}
            for v,x,sign,originals in edits:
                for origin in originals:
                    assert locations[origin,x]==v
                    locations[origin,x]=parents[v]
            last_maps.append(locations)
        assert choices=={2:12,3:12} and all(m==last_maps[0] for m in last_maps)
        out.append(dict(early_spare=early,precut_spare_grades=[int(x!=early) for x in (2,3)],
                        selected_by_stock=choices,all_postcut_original_owners_same_across_orders=True))
    return out


if __name__=="__main__":
    print(json.dumps(study(),indent=2,sort_keys=True))
