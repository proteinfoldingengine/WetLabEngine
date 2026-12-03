"""Check complete stock executions and named terminal originals on a prepared tree family."""
import json
import sys
from pathlib import Path

from first_anchor_input import edits
from silent_repair_case25 import pinned


def fixture(depth,reflected):
    rows=[]
    twins=[]
    parent=[]
    endpoints=[]

    def make(name,level,up):
        v=len(rows)
        parent.append(up)
        kids=[]
        if name=='outer':
            roles=set(range(depth+3))
            kids=[('main',depth),('source',0),('exterior',0)]
        elif name=='source':
            roles={0,1}
            endpoints.append(v)
        elif name=='exterior':
            roles={depth+2}
        elif name=='separator':
            roles={level+1}
        elif level==0:
            roles={0,1}
            twins.append(v)
        else:
            roles=set(range(level+2))
            kids=[('main',level-1),('main',level-1),('separator',level)]
        rows.append(roles)
        return tuple(make(n,j,v) for n,j in (reversed(kids) if reflected else kids))

    tree=make('outer',depth,-1)
    return tree,rows,parent,twins,endpoints[0]


def run(root):
    sub='v16.52-recursive-ternary-composition/'
    base=root/'ResearchHistory/UQCF-GEM/demos'/sub
    p=pinned(root,'ternary',sub+'producer.py','90108c926299ca7cb66dca6acc4530bafcdb4a7e')
    sys.path.insert(0,str(base))
    check=pinned(root,'validator',sub+'verifier.py','93fb1a7f40e304fc8fd05767a086b912cf4288a6')
    cut=pinned(root,'atomic','v16.26-consistency-increment-law/engine.py','c10ac57f988a439144e21898bd2b33ece0838a9b')
    verify=pinned(root,'atomic_check','v16.26-consistency-increment-law/verify.py','91cd1e507e955683e744fbdbb0745cac19d66cb3')
    records=[]
    for depth in range(1,5):
        for reflected in (False,True):
            tree,rows,parent,twins,source=fixture(depth,reflected)
            k=depth+3
            order=list(reversed(range(k))) if reflected else list(range(k))
            initial=[sum(1<<v for v,r in enumerate(rows) if z in r) for z in range(k)]
            children=p.layout(tree)
            q=[2 for cs in children if cs]
            canonical=check.model(tree,q,k)[2]
            finish=[canonical[order.index(z)] for z in range(k)]
            both=[]
            counts=[]
            for released in (0,1):
                start=initial.copy()
                start[released]^=1<<source
                receipt=cut.atomic(parent,[tuple(v for v in range(len(rows)) if z in rows[v]) for z in range(k)],released,source)
                verify.verify_atomic(receipt)
                assert start==[sum(1<<v for v in view) for view in receipt['after']]
                path=p.normalize(start,tree,k,q,order)
                peak=check.path_check(tree,k,q,path,start,finish)
                owners={(v,z):v for v in twins for z in (0,1)}
                first={}
                for step,(role,v,sign) in enumerate(edits(path),1):
                    if v in twins and v not in first:
                        assert sign=='-' and role==released and owners[v,role]==v
                        first[v]=step
                    if sign=='-':
                        for original,where in owners.items():
                            if original[1]==role and where==v:
                                owners[original]=parent[v]
                assert len(first)==2**depth
                counts.append(dict(steps=len(path)-1,positive_first_terminal_losses=len(first),
                                   distinct_receivers=len({parent[v] for v in first}),
                                   first_and_last=[min(first.values()),max(first.values())],
                                   max_total_rank_excursion=peak[0]))
                both.append(owners)
            left,right=both
            different_owner=[v for v in twins if any(left[v,z]!=right[v,z] for z in (0,1))]
            different_local=[v for v in twins if any((left[v,z]==v)!=(right[v,z]==v) for z in (0,1))]
            records.append(dict(depth=depth,reflected=reflected,nodes=len(rows),roles=k,
                                arms=counts,terminal_sites_with_different_original_owner=len(different_owner),
                                terminal_sites_with_different_local_grade=len(different_local)))
    return records


if __name__=='__main__':
    print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
