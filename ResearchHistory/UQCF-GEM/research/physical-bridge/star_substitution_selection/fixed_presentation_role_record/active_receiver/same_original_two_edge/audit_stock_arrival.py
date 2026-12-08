"""Independent preimage and live-cover transcript checks for the frozen witness."""
from v1653_stock_arrival_pair import (
    producer as p, verifier as v, edit_stream, tree, profile, base, perturbed
)
import json
nodes,parents,_=v.topology(tree)
def origins(path,t,role,owner):
    demand=1<<owner
    for before,after in reversed(list(zip(path[:t],path[1:t+1]))):
        lost=before[role]&~after[role]
        demand&=~(after[role]&~before[role])
        for u in nodes:
            if (lost>>u)&1:
                assert u in parents
                if (demand>>parents[u])&1:demand|=1<<u
    return demand&path[0][role]
def observe(raw,early):
    path=p.normalize(raw,tree,5,profile)
    e=edit_stream(path)
    roots=nodes[0]
    root_edits=[(t,vertex,role,gain) for t,(vertex,role,gain) in enumerate(e,1)
                if vertex in roots]
    start=next(t for t,u,r,a in root_edits if (u,r,a)==(7,0,False))
    nxt=[(t,u,r,a) for t,u,r,a in root_edits if t>start]
    assert nxt[0][1:]==(4,0,True)
    before=path[nxt[0][0]]
    c=[{j for j,m in enumerate(before) if not (m>>u)&1} for u in roots]
    assert c==([{1},{2},{0,3,4},set()] if early else [{1},set(),{0,2,3,4},set()])
    target=v.model(tree,profile,5)[2]
    C=[{j for j,m in enumerate(target) if not (m>>u)&1} for u in roots]
    g=[next(i for i,S in enumerate(C) if j in S) for j in range(5)]
    assert g==[2,2,0,0,0]
    c_caps=[3,3,4,4]
    assert c_caps[2]==4 and (len(c[2])<c_caps[2])==early
    if not early:
        assert min(x for x in c[2] if g[x]!=2)==2
        assert next(i for i,S in enumerate(c) if len(S)<c_caps[i])==0
        assert [x[1:] for x in nxt[1:3]]==[(1,2,False),(7,2,True)]
    pair=nxt[1:3] if early else nxt[3:5]
    assert [x[1:] for x in pair]==[(7,1,False),(1,1,True)]
    cut,gain=pair[0][0],pair[1][0]
    first=next(i for i,(u,r,a) in enumerate(e,1) if u in (2,3))
    assert origins(path,cut-1,1,7)==128 and origins(path,cut,1,0)&128
    assert origins(path,gain,1,1)==0
    local=tuple(origins(path,first-1,j,u) for j in range(5) for u in (1,2,3))
    return dict(pre_move_s=sorted(c[2]),itinerary=nxt[1:5],first_leaf=first,local=local)
if __name__=='__main__':
    a,b=observe(base,True),observe(perturbed,False)
    assert a['local']==b['local']
    print(json.dumps(dict(early=a,late=b),sort_keys=True,indent=2))
