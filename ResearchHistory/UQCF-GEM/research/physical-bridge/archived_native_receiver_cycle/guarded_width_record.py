"""Replay a guarded source release, a width-selected write and its stock reader."""
from collections import Counter
from itertools import permutations, product
import json
from pathlib import Path
import sys
from unittest.mock import patch

from rank_dispatch import edit, load
from width_selected_destination import layout, leaf, packet, run


def fixture(wide, order, binary=(False,False), leaf_order=(0,1,2,3)):
    branches = {"S":leaf("S"), "U":leaf("U")}
    supports = {"K":range(8), "S":(3,6), "U":(7,)}
    for name, flip in zip("AB",binary):
        qfork = name+"Q", tuple(leaf(name+str(i)) for i in leaf_order)
        children = qfork, leaf(name+"L")
        branches[name] = name, children[::-1] if flip else children
        supports[name] = (0,1,2,4,5)
        supports[name+"Q"] = (0,1,2,4) if name==wide else (0,)
        supports[name+"L"] = (5,) if name==wide else (0,)
        for i,j in enumerate((0,1,2,4)):
            supports[name+str(i)] = (j,) if name==wide else (0,)
    return ("K",tuple(branches[n] for n in order)),supports


def trajectory(p,v,tree,supports,palette):
    shape,nodes = layout(tree)
    lifted = []
    original = p.lift_root_path
    def observe(state,t,*args):
        path = original(state,t,*args)
        if t==shape:
            lifted.append(path[-1])
        return path
    import cover
    upper = [nodes[i] for i in p.layout(shape)[0]]
    transfers = []
    original_cover = cover.reconfigure
    def observe_cover(*args):
        def trace(frame,event,arg):
            if event=="call" and frame.f_globals is cover.__dict__ and frame.f_code.co_name=="transfer":
                f=frame.f_locals
                label=f["x"]
                transfers.append((upper[f["j"]],upper[f["owners"][label]],palette[label]))
        old=sys.getprofile()
        try:
            sys.setprofile(trace)
            return original_cover(*args)
        finally:
            sys.setprofile(old)
    with patch.object(p,"lift_root_path",observe), patch.object(cover,"reconfigure",observe_cover):
        nodes,path = run(p,v,tree,supports,palette)
    assert len(lifted)==1
    # Locate the unique return boundary using exact agreement with the lift.
    seam = path.index(lifted[0])
    assert path.count(lifted[0])==1
    edits = [(nodes[n],palette[j],gain) for a,b in zip(path,path[1:]) for n,j,gain in [edit(a,b)]]
    for dest in "AB":
        for cargo in (3,6):
            arrivals=[i for i,m in enumerate(edits) if m==(dest,cargo,True)]
            if not arrivals or cargo in supports[dest]:
                continue
            f=arrivals[0]
            classified=[(src,dest,cargo) for src in upper if f and edits[f-1]==(src,cargo,False)]
            actual=[event for event in transfers if event[1:]==(dest,cargo)]
            assert classified==actual
    return nodes,path,edits,seam


def audit(nodes,path,edits,seam,palette,wide,cargo):
    j = palette.index(cargo)
    terminal = {n for i,n in enumerate(nodes) if path[-1][j]>>i & 1}
    assert terminal & set("SABU") == {wide}
    assert sum(name in terminal for name in [wide+"L"]+[wide+str(i) for i in range(4)])==1
    assert path[-1][palette.index(9-cargo)]==1
    gain = edits.index((wide,cargo,True))
    prior = edits[gain-1] if gain else None
    direct = prior[0] if prior and prior[0] in "SABU" and prior[1:]==(cargo,False) else "cleanup"
    assert any(n.startswith(wide) and n!=wide and label==cargo and add for n,label,add in edits[gain+1:seam])
    assert any(label==cargo and add and n.startswith(wide) for n,label,add in edits[seam:])
    return direct


def interventions(p,cover,tree,supports,palette,wide,cargo,post_release):
    shape,nodes = layout(tree)
    st = [sum(1<<i for i,n in enumerate(nodes) if x in supports[n]) for x in palette]
    q = [p.coordinate(st,kids) for kids in p.layout(shape) if kids]
    j = palette.index(cargo)
    src,receiver = nodes.index("S"),nodes.index(wide)
    report = {}
    for mode,expected in [("restore_source_in_planner","cover deletion"),
                          ("restore_source_in_tree","root step not primitive"),
                          ("withhold_receiver_bit","clearance root boundary")]:
        hits = []
        def watch(frame,event,arg):
            if hits or event!="call":
                return
            f = frame.f_locals
            parent = frame.f_back
            if mode=="restore_source_in_planner" and frame.f_globals is cover.__dict__ and frame.f_code.co_name=="edit" and parent.f_code.co_name=="transfer":
                if not f["add"] and f["x"]==j and f["i"]==1 and parent.f_locals["j"]==0:
                    assert {i for i,row in enumerate(f["bins"]) if j in row}=={0,1}
                    f["bins"][0].remove(j)
                    hits.append(True)
            if mode=="restore_source_in_tree" and frame.f_globals is p.__dict__ and frame.f_code.co_name=="roots":
                outer=parent.f_locals
                if outer.get("tree")==shape and outer["current"]==post_release:
                    outer["current"][j] |= 1<<src
                    hits.append(True)
            if mode=="withhold_receiver_bit" and frame.f_globals is p.__dict__ and frame.f_code.co_name=="clear_role":
                if f["child"]==receiver and f["y"]==j and f["nodes"]==p.layout(shape):
                    assert f["state"][j]>>receiver & 1
                    f["state"][j] &= ~(1<<receiver)
                    hits.append(True)
        old=sys.getprofile()
        try:
            sys.setprofile(watch)
            p.normalize(st,shape,len(st),q)
        except p.ConstructionFailure as exc:
            assert hits==[True] and str(exc)==expected
            report[mode]=str(exc)
        finally:
            sys.setprofile(old)
        assert mode in report
    return report


def enclosing(p,v,tree,supports,cargo,local,palette,reverse):
    center=layout(tree)[1]
    supports=dict(supports)
    labels=list(range(13))
    if reverse:
        labels.reverse()
    for extra,marker in enumerate((0,1,2,cargo,4),8):
        root,selector,unused="P"+str(extra),"M"+str(extra),"E"+str(extra)
        children=leaf(selector),tree,leaf(unused)
        tree=(root,children[::-1] if reverse else children)
        supports.update({root:range(extra+1),selector:(marker,),unused:(extra,)})
    nodes,path=run(p,v,tree,supports,labels)
    offset=nodes.index("K")
    assert nodes[offset:offset+len(center)]==center
    mask=(1<<len(center))-1
    projected=[[(raw[labels.index(x)]>>offset)&mask for x in palette] for raw in path]
    locations=[i for i in range(len(path)-len(local)+1) if projected[i:i+len(local)]==local]
    assert len(locations)==1
    return dict(total_edits=len(path)-1,central_entry=locations[0],central_exit=locations[0]+len(local)-1)


def disjoint_control(p,v):
    tree,supports=packet("B",("S","A","B"),("A0","A1","A2"),("B0","B1","B2"))
    palette=(4,1,0,2,3,5,6)
    shape,nodes=layout(tree)
    cargo=palette.index(0)
    src,receiver=nodes.index("S"),nodes.index("B")
    original=p.replace_role
    result=[]
    def compare(st,topology,child,x,y,path):
        if topology==p.layout(shape) and child==receiver and y==cargo and not st[cargo]&(1<<src):
            alt=st[:]
            alt[cargo]|=1<<src
            other=[]
            original(alt,topology,child,x,y,other)
            count=len(path)
            original(st,topology,child,x,y,path)
            actual=path[count:]
            assert actual and len(other)==len(actual)
            for a,b in zip(actual,other):
                copy=a[:]
                copy[cargo]|=1<<src
                assert copy==b
            result.append(len(actual))
        else:
            original(st,topology,child,x,y,path)
    with patch.object(p,"replace_role",compare):
        run(p,v,tree,supports,palette)
    assert result
    return result


def main(demos):
    sys.path.insert(0,str(demos/"v16.53-four-child-boundary"))
    import producer as p
    import verifier as v
    import cover
    atom=load("stock_atom",demos/"v16.26-consistency-increment-law/engine.py")
    av=load("stock_atom_verifier",demos/"v16.26-consistency-increment-law/verify.py")
    counts=Counter()
    focal=[]
    for wide,cargo in product("AB",(3,6)):
        palette=(0,1,2,cargo,4,5,9-cargo,7)
        for order in permutations("SABU"):
            for flips in product((False,True),repeat=2):
                tree,s=fixture(wide,order,flips)
                nodes,path,edits,seam=trajectory(p,v,tree,s,palette)
                source=audit(nodes,path,edits,seam,palette,wide,cargo)
                counts[wide,cargo,source]+=1
        # In each focal run S and the wide fork are the first two visited children.
        other="B" if wide=="A" else "A"
        tree,s=fixture(wide,("S",wide,other,"U"))
        nodes,path,edits,seam=trajectory(p,v,tree,s,palette)
        assert audit(nodes,path,edits,seam,palette,wide,cargo)=="S"
        f=edits.index(("S",cargo,False))
        raw=path[f]
        shape=layout(tree)[0]
        parents=[-1]*len(nodes)
        for i,children in enumerate(p.layout(shape)):
            for c in children:
                parents[c]=i
        receipt=atom.atomic(parents,[[n for n in range(len(nodes)) if z>>n&1] for z in raw],
                            palette.index(cargo),nodes.index("S"))
        av.verify_atomic(receipt)
        assert [sum(1<<n for n in col) for col in receipt["after"]]==path[f+1]
        premature=path[f][:]
        premature[palette.index(cargo)] |= 1<<nodes.index(wide)
        upper=p.layout(shape)[0]
        ranks=[p.coordinate(state,upper) for state in (path[f],path[f+1],path[f+2],premature)]
        assert ranks[-1]==1 and all(2<=r<=4 for r in ranks[:3])
        assert v.profile_check(shape,len(palette),premature)[0]==1
        controls=interventions(p,cover,tree,s,palette,wide,cargo,path[f+1])
        preload=dict(s)
        preload[wide]=s[wide]+(cargo,)
        _,control_path,control_edits,control_seam=trajectory(p,v,tree,preload,palette)
        assert control_seam==len(control_edits) and path[-1]==control_path[-1]
        diff={nodes[n] for n in range(len(nodes)) if any((a^b)>>n&1 for a,b in zip(path[seam],control_path[control_seam]))}
        assert diff=={wide+"Q",wide+"3",wide+"L"}
        assert len(edits[seam:])==6
        full=[]
        for reverse in (False,True):
            global_labels=list(range(12,-1,-1)) if reverse else list(range(13))
            order=(0,1,2,cargo,4)+tuple(x for x in global_labels if x<8 and x not in (0,1,2,cargo,4))
            _,local,le,ls=trajectory(p,v,tree,s,order)
            assert audit(nodes,local,le,ls,order,wide,cargo)=="S"
            full.append(enclosing(p,v,tree,s,cargo,local,order,reverse))
        focal.append(dict(wide=wide,cargo=cargo,nodes=nodes,palette=palette,path=path,source_receipt=receipt,
                          release_edit=f+1,receiver_edit=f+2,reader_entry=seam,reader_edits=edits[seam:],
                          controls=controls,upper_ranks_before_after_release_after_gain_if_premature=ranks,preloaded_entry=control_seam,preloaded_state=control_path[control_seam],enclosing=full))
    return dict(order_counts=[dict(wide=w,cargo=x,immediate=s,runs=n) for (w,x,s),n in sorted(counts.items())],
                focal=focal,restored_disjoint_worker_edits=disjoint_control(p,v))


if __name__=="__main__":
    print(json.dumps(main(Path(sys.argv[1]).resolve()),indent=2,sort_keys=True))
