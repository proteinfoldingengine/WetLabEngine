"""Two physical source choices are jointly readable in a rank-saturated receiver."""
from collections import Counter
from hashlib import sha1
from itertools import permutations, product
import json
from pathlib import Path
import sys

from two_source_delivery import held, observe_cell, PIN
from width_selected_destination import layout, leaf, run
from recursive_exchange import physical_edits

WIDE = (0,1,2,3,6,8)
LEFT = (4,7)
RIGHT = (5,9)
ORDERS = list(permutations(range(3)))
TRAVERSALS = list(product(ORDERS,product(range(2),repeat=3)))


def cell(order, traversals):
    roots = {}
    supports = {"K":tuple(range(10)), "W":WIDE, "S":LEFT, "L":RIGHT}
    for branch,(positions,flips) in zip("WSL",traversals):
        pairs = []
        for i in positions:
            name = branch+str(i)
            roles = WIDE[2*i:2*i+2] if branch == "W" else supports[branch]
            supports[name] = roles
            leaves = [leaf(name+str(j)) for j in range(2)]
            for j,(n,_) in enumerate(leaves):
                supports[n] = (roles[j],)
            pairs.append((name,tuple(reversed(leaves)) if flips[i] else tuple(leaves)))
        roots[branch] = branch,tuple(pairs)
    return ("K",tuple(roots[n] for n in order)),supports


def local_read(nodes,palette,start,end):
    prior = set(held(nodes,palette,start,"W"))
    rows = {f"W{i}":held(nodes,palette,end,f"W{i}") for i in range(3)}
    hits = [(name,pair) for name,pair in rows.items() if prior.isdisjoint(pair)]
    assert len(hits)==1
    name,pair = hits[0]
    leaves = [held(nodes,palette,end,name+str(j)) for j in range(2)]
    assert all(len(row)==1 for row in leaves) and sorted(row[0] for row in leaves)==pair
    return dict(fork=name, pair=pair, leaves=leaves, all_pairs=rows)


def priorities(x,z):
    other_x = next(i for i in LEFT if i != x)
    other_z = next(i for i in RIGHT if i != z)
    return (0,1,2,3,x,z,6,other_x,8,other_z)


def predicted_routes(order):
    # Work in slot positions, with no physical label names or leaf coordinates.
    slots = {"W":(0,1,2,3,6,8), "S":(4,7), "L":(5,9)}
    flat = [j for name in order for j in slots[name]]
    owner = [name for name in order for _ in slots[name]]
    routes = {4:[],5:[]}

    def exchange(i,j):
        for a,b in ((i,j),(j,i)):
            if flat[a] in routes:
                routes[flat[a]].append(owner[a]+owner[b])
        flat[i],flat[j] = flat[j],flat[i]

    for i in range(len(flat)):
        j = flat.index(i)
        if i == j:
            continue
        if owner[i] != owner[j]:
            exchange(i,j)
        else:
            pivot = next(h for h,name in enumerate(owner) if name != owner[i])
            exchange(i,pivot)
            exchange(j,pivot)
            exchange(i,pivot)
    assert flat == list(range(10))
    return {"S":routes[4], "L":routes[5]}


def actual_cell(p,v,tree,supports,x,z):
    palette = priorities(x,z)
    nodes,path,calls,swaps = observe_cell(p,v,tree,supports,palette)
    assert calls and len(calls)==2*len(swaps)
    decoded = local_read(nodes,palette,path[0],path[-1])
    assert set(decoded["pair"])=={x,z}
    edits = physical_edits(path,nodes,palette)
    routes = {}
    for label,source in ((x,"S"),(z,"L")):
        route = []
        for a,b in swaps:
            if label in (a[1],a[2]):
                sender,receiver = (a,b) if a[1]==label else (b,a)
                route.append(sender[0]+receiver[0])
        assert route[0]==source+"W"
        first_peer = next(n for n,j,add in edits if j==label and n in {"W","S","L"}-{source} and add)
        assert first_peer=="W"
        routes[source]=route
    assert routes == predicted_routes([name for name,_ in tree[1]])
    return nodes,path,dict(record=decoded,routes=routes,central_edits=len(edits))


def enclosed(p,v,order,traversals,n,x,z,save):
    tree,supports=cell(order,traversals)
    names,local,info=actual_cell(p,v,tree,supports,x,z)
    local_palette=priorities(x,z)
    # Innermost to outermost. The repeated S candidate promotes the selected
    # member while preserving the unselected member's slot between 6 and 8.
    markers=(0,1,2,3,x,z,6,4,7,8)
    for depth,marker in enumerate(markers):
        new=10+depth
        parent,mark,spare=f"P{depth}",f"M{depth}",f"U{depth}"
        siblings=(leaf(mark),tree,leaf(spare))
        order_at_parent=ORDERS[(n+depth)%6]
        tree=parent,tuple(siblings[i] for i in order_at_parent)
        supports.update({parent:tuple(range(new+1)),mark:(marker,),spare:(new,)})
    palette=list(range(20))
    if n%2:palette.reverse()
    palette=palette[n:]+palette[:n]
    nodes,whole=run(p,v,tree,supports,palette)
    k=nodes.index("K")
    assert nodes[k:k+len(names)]==names
    mask=(1<<len(names))-1
    proj=[[(raw[palette.index(j)]>>k)&mask for j in local_palette] for raw in whole]
    starts=[i for i in range(len(proj)-len(local)+1) if proj[i:i+len(local)]==local]
    assert len(starts)==1
    end=starts[0]+len(local)-1
    assert local_read(nodes,palette,whole[0],whole[end])==info["record"]
    info.update(x=x,z=z,order=order,start=starts[0],end=end,global_edits=len(whole)-1,
                final_pairs=[held(nodes,palette,whole[-1],f"W{i}") for i in range(3)])
    if order[-1]=="W":
        changes = physical_edits(whole[end:],nodes,palette)
        roots = [(i+1,j,add) for i,(site,j,add) in enumerate(changes) if site=="W"]
        assert [(j,add) for _,j,add in roots[:4]] == [(0,True),(x,False),(10,True),(z,False)]
        fork = info["record"]["fork"]
        uses = []
        for step,label in (roots[1][:2],roots[3][:2]):
            used = [site for site,j,add in changes[:step] if site.startswith("W") and j==label and not add]
            assert set(used) == {"W",fork,next(site for site in (fork+"0",fork+"1")
                                           if held(nodes,palette,whole[end],site)==[label])}
            uses.append(dict(label=label,root_loss=end+step,removal_sites=used))
        info["subsequent_use"] = uses
    if save:
        # Global runs can be reconstructed from the identifying conventions.
        # Store the exact central physical path and the enclosing state at exit.
        info.update(local_palette=local_palette,names=names,local_path=local,
                    global_names=nodes,global_palette=palette,global_at_exit=whole[end])
    return info,nodes,whole[0],whole[-1]


def main(demos):
    demo=demos/"v16.53-four-child-boundary"
    for filename,expected in PIN.items():
        data=(demo/filename).read_bytes()
        assert sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()==expected
    sys.path.insert(0,str(demo))
    import producer as p
    import verifier as v
    totals=Counter()
    fork_counts=Counter()
    examples={}
    for order in permutations("WSL"):
        for n,orientation in enumerate(TRAVERSALS):
            traversals=(orientation,TRAVERSALS[(13*n+1)%48],TRAVERSALS[(17*n+2)%48])
            tree,supports=cell(order,traversals)
            for x,z in product(LEFT,RIGHT):
                _,_,info=actual_cell(p,v,tree,supports,x,z)
                totals[f"{x},{z}"]+=1
                fork_counts[info["record"]["fork"]]+=1
                if n==0 and x==4 and z==5:
                    examples["".join(order)]=info
    assert list(totals.values())==[288]*4 and list(fork_counts.values())==[384]*3
    changed_profiles = []
    for source,label,other in (("S",4,7),("L",5,9)):
        tree,baseline = cell(tuple("WSL"),(TRAVERSALS[0],)*3)
        shape,nodes = layout(tree)
        for substitute in (other,0):
            altered = {n: tuple(sorted({substitute if n.startswith(source) and j==label else j for j in row}))
                       for n,row in baseline.items()}
            def profile(holds):
                raw = [sum(1<<i for i,n in enumerate(nodes) if j in holds[n]) for j in range(10)]
                return v.profile_check(shape,10,raw)
            before,after = profile(baseline),profile(altered)
            assert before != after
            changed_profiles.append(dict(source=source,label=label,replacement=substitute,
                                         profile_before=before,profile_after=after))
    outer=[]
    for n,order in enumerate(permutations("WSL")):
        traversals=tuple(TRAVERSALS[(7*n+offset)%48] for offset in (0,11,22))
        first=last=None
        records=set()
        root_records=set()
        for x,z in product(LEFT,RIGHT):
            info,nodes,initial,final=enclosed(p,v,order,traversals,n,x,z,n==0)
            if first is None:
                first,last=initial,final
            delta={name for i,name in enumerate(nodes) if any((a^b)>>i&1 for a,b in zip(initial,first))}
            assert delta==({"M4"} if x!=4 else set())|({"M5"} if z!=5 else set())
            assert final==last
            records.add(tuple(info["record"]["pair"]))
            root_records.add(tuple(sorted(j for pair in info["record"]["all_pairs"].values() for j in pair)))
            outer.append(info)
        assert len(records)==4
        if order[-1]=="W":
            assert root_records == {(4,5,6,7,8,9)}
    return dict(checked=totals,physical_record_forks=fork_counts,orders=examples,enclosing=outer,
                source_blobs=PIN,source_removal_controls=changed_profiles)


if __name__=="__main__":
    print(json.dumps(main(Path(sys.argv[1]).resolve()),sort_keys=True,separators=(",",":")))
