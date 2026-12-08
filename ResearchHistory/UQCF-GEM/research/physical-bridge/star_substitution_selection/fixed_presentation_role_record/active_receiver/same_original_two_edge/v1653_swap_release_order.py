"""Author-side control: supply a swapped pair of adjacent root targets to the unchanged lift."""
import v1653_release_guard as g
import copy,json
stock=g.p.lift_root_path
record=[]
def swapped(state,tree,q,root_path,order,trace):
    assert len(g.p.layout(tree))==20
    k=next(k for k,(a,b) in enumerate(zip(root_path,root_path[1:])) if a[0]-b[0]=={g.P.index(1)})
    assert root_path[k+1][0]-root_path[k+2][0]=={g.P.index(2)}
    alt=copy.deepcopy(root_path)
    alt[k+1]=copy.deepcopy(root_path[k])
    alt[k+1][0].remove(g.P.index(2))
    record.append((k,True))
    return stock(state,tree,q,alt,order,trace)
def role_losses(F):
    return [(i,r) for i,(a,b) in enumerate(zip(F,F[1:]),1) for j,r in enumerate(g.P) if a[j]&2 and not b[j]&2 and r in (1,2)]
results=[]
for pre,_ in g.orig:
    H=pre[:];H[0]|=1<<19;q=g.v.profile_check(g.tree,8,H)
    _,_,expected=g.v.model(g.tree,q,8)
    current=g.p.normalize(H,g.tree,8,q)
    g.p.lift_root_path=swapped
    try: alt=g.p.normalize(H,g.tree,8,q)
    finally:g.p.lift_root_path=stock
    verdict=g.v.path_check(g.tree,8,q,alt,H,expected)
    assert verdict==1 and current[-1]==alt[-1]
    baseline=role_losses(current)
    alternate=role_losses(alt)
    assert [r for _,r in baseline]==[1,2] and [r for _,r in alternate]==[2,1]
    assert record[-1]==(20,True)
    idx=alternate[-1][0]
    demand=2
    for a,b in reversed(list(zip(alt[:idx-1],alt[1:idx]))):
        loss,gain=a[3]&~b[3],b[3]&~a[3]
        demand&=~gain
        for u,parent in g.parents.items():
            if loss>>u&1 and demand>>parent&1:demand|=1<<u
    packet=[n for i,n in enumerate(g.names) if (H[3]&demand)>>i&1]
    results.append({"stock":baseline,"alternate":alternate,"verifier":verdict,
                    "same_end":True,"packet_at_R_role_1_loss":packet})
assert [r["packet_at_R_role_1_loss"] for r in results]==[["R","A","B","BX"],["R","A","B"]]
print(json.dumps(results,indent=2))

