"""An exact full-state involution exchanges the only two legal spare roles."""
from collections import Counter
from itertools import permutations
import json
from pathlib import Path
import sys

repo=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"clearance_return_memory"))
sys.argv[1]=str(repo/"ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary")
from check import geometry, change, producer, verifier


def run():
    tree,nodes,child=geometry(2,(0,1,2,3))
    left,right=nodes[child]
    full=frozenset(range(4))
    rows=[full for _ in nodes]
    rows[left],rows[right]={0},{1}
    initial=[sum(1<<v for v,r in enumerate(rows) if x in r) for x in range(4)]
    assert initial[2]==initial[3]
    before=tuple(rows[v] for v in nodes[0])
    after=tuple(r-{0} if v==child else r for v,r in zip(nodes[0],before))
    assert all((2 in r)==(3 in r) for parents in (before,after) for r in parents)
    counts=Counter()
    for order in permutations(range(4)):
        path=producer.lift_root_path(initial,tree,[1,2],(before,after),order,[])
        assert verifier.path_check(tree,4,[1,2],path,initial,path[-1])==0
        first,second,last=[change(a,b) for a,b in zip(path,path[1:])]
        assert first[0]==left and first[2] and second==(left,0,False) and last==(child,0,False)
        counts[first[1]]+=1
    assert counts=={2:12,3:12}
    return dict(all_24_orders=counts,spare_masks=[initial[2],initial[3]],same_full_start_and_parent_word=True)

if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
