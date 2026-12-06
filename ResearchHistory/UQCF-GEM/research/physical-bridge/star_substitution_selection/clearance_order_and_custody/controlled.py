"""One complete fine state, equal-length histories, a common cut, and distinct grades."""
from itertools import permutations
import json
from pathlib import Path
import sys
from grade import ledger, repo
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"clearance_return_memory"))
sys.argv[1] = str(repo / "ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary")
from check import geometry, trial


def states(path,n):
    return [[[j for j,mask in enumerate(raw) if mask & (1<<v)] for v in range(n)] for raw in path]


def study():
    checked=0
    for roots in permutations(range(4)):
        tree,nodes,focal=geometry(2,roots)
        for leaf_order in permutations(range(2)):
            tip=nodes[focal][leaf_order.index(0)]
            for priority in permutations(range(3)):
                runs=[]
                for role in (0,1):
                    roles,response,path,trace=trial(2,[role,2],0,roots,leaf_order,priority)
                    ev=ledger(states(path,len(nodes)),[nodes[v] for v in range(len(nodes))])
                    assert len(path)==12 and path[0]==path[8]
                    assert response==[[0,2,"+"],[0,0,"-"],["parent",0,"-"]]
                    last=ev[-2]
                    assert last[:3]==(tip,0,"-") and last[3]==(() if role==0 else (tip,))
                    runs.append(path)
                assert runs[0][0]==runs[1][0] and runs[0][8:]==runs[1][8:]
                checked+=1
    return dict(presentation_pairs=checked,complete_lifts=2*checked,common_boundary=8,
                common_suffix_primitive_edits=3,tip_grades=[0,1],same_complete_fine_suffix=True)

if __name__=="__main__":
    print(json.dumps(study(),sort_keys=True,indent=2))
