"""Trace rank-dependent selection and a native one-incidence input to the receiving cell."""
from hashlib import sha1
from itertools import permutations, product
import json
from pathlib import Path
import sys
from unittest.mock import patch

from paired_receiver_record import LEFT, RIGHT, TRAVERSALS, cell, local_read, priorities
from recursive_exchange import physical_edits
from two_source_delivery import PIN, observe_cell
from width_selected_destination import layout, leaf, run

ORDERS = list(permutations(range(3)))
CENTRAL_ORDERS = list(permutations("SLW"))
# Put the optional incoming 10 at position 3. The last effective slot can be
# omitted from the enclosing promotions as the remaining label is unique.
HINGE_ORDER = (0, 1, 2, 10, 9, 4, 5, 6, 7, 8, 3)
JOIN_ORDER = (0, 1, 2, 10, 9, 4, 6, 5, 8, 7, 3)


def outer_priority(family):
    if family == "same_counts":
        return JOIN_ORDER + (11,)
    return JOIN_ORDER if family == "root_join" else HINGE_ORDER


def make_tree(family, flags, presentation):
    branch_order = CENTRAL_ORDERS[presentation % 6]
    traversals = tuple(TRAVERSALS[(7*presentation+i*11) % 48] for i in range(3))
    central, holds = cell(branch_order, traversals)
    tree = central
    gates = []

    def wrap(name, marker, spare, marker_roles, spare_roles, phase):
        nonlocal tree
        children = (leaf(marker), tree, leaf(spare))
        holds[marker] = tuple(marker_roles)
        holds[spare] = tuple(spare_roles)
        holds[name] = tuple(sorted(set(holds[tree[0]]) | set(marker_roles) | set(spare_roles)))
        perm = ORDERS[(presentation+phase) % 6]
        tree = name, tuple(children[i] for i in perm)

    if family == "two_sites":
        markers = ((0,), (1,), (2,), (3,), LEFT, RIGHT, (6,), (4,), (7,), (8,), (5,), (9,))
        for d, roles in enumerate(markers):
            if d == 7:
                for i, removed in enumerate(flags):
                    name = f"G{i}"
                    gates.append(name)
                    private = 22+i
                    wrap(name, f"E{i}", f"V{i}", ((7,9)[i],10),
                         (private,) if removed else (private,10), d+i)
            wrap(f"P{d}",f"M{d}",f"U{d}",roles,(10+d,),d+2)
    else:
        (present,) = flags
        gates.append("J")
        if family == "same_counts":
            wrap("J","A","B",(0,10),(0,11) if present else (1,10),0)
            holds["J"] = tuple(range(12))
        else:
            wrap("J","A","B",(0,10),(10,0) if present else (10,),0)
        first_spare = len(holds["J"])
        for d,label in enumerate(outer_priority(family)[:-1]):
            wrap(f"P{d}",f"M{d}",f"U{d}",(label,),(first_spare+d,),d+1)
    count = len(holds[tree[0]])
    palette = list(range(count))
    if presentation % 2:
        palette.reverse()
    rotation = (3*presentation) % count
    palette = palette[rotation:]+palette[:rotation]
    return tree, central, holds, palette, gates


def watch_call(p, v, tree, holds, palette, gates):
    _, global_names = layout(tree)
    stack, entries = [], {}
    normal = p.normalize

    def observe(raw, shape, k, ranks):
        if stack:
            caller = sys._getframe(1).f_locals
            parent_names, parent_labels = stack[-1]
            names = [parent_names[i] for i in caller["vs"]]
            labels = [parent_labels[j] for j in caller["labels"]]
        else:
            names, labels = global_names, palette
        name = names[0]
        if name=="K" or name in gates:
            assert name not in entries
            entries[name] = dict(labels=list(labels), rank=ranks[0], raw=raw[:], names=names)
        stack.append((names,labels))
        try:
            return normal(raw,shape,k,ranks)
        finally:
            stack.pop()

    with patch.object(p,"normalize",observe):
        names,path = run(p,v,tree,holds,palette)
    assert set(entries)=={"K",*gates}
    return names,path,entries


def check_one(p,v,family,flags,presentation):
    tree,central,holds,palette,gates = make_tree(family,flags,presentation)
    names,path,entries = watch_call(p,v,tree,holds,palette,gates)
    entry = entries["K"]
    if family=="two_sites":
        x,z = LEFT[flags[0]],RIGHT[flags[1]]
        assert [entries[g]["rank"] for g in gates]==[1+f for f in flags]
        predicted = list(priorities(x,z))
    else:
        (present,) = flags
        x,z = 4,(9 if present else 5)
        assert entries["J"]["rank"]==(1 if present else 2)
        predicted = [j for j in outer_priority(family) if j!=10 or present]
    assert entry["labels"]==predicted
    central_names=entry["names"]
    start = names.index("K")
    mask = (1<<len(central_names))-1
    local_holds = {name: tuple(j for j,raw in zip(predicted,entry["raw"]) if raw & (1<<i))
                   for i,name in enumerate(central_names)}
    differences = {n: sorted(set(local_holds[n]) ^ set(holds[n])) for n in central_names
                   if set(local_holds[n])!=set(holds[n])}
    gained = family!="two_sites" and flags[0]
    assert differences==({"K":[10]} if gained else {})
    cn,local,calls,swaps = observe_cell(p,v,central,local_holds,predicted)
    assert cn==central_names and local[0]==entry["raw"]
    projected = [[(raw[palette.index(j)]>>start)&mask for j in predicted] for raw in path]
    hits = [i for i in range(len(path)-len(local)+1) if projected[i:i+len(local)]==local]
    assert len(hits)==1
    lo=hits[0]
    hi=lo+len(local)-1
    def receiver_state(raw):
        return {n: sorted(j for j,mask in zip(palette,raw) if mask & (1<<i))
                for i,n in enumerate(names) if n.startswith("W")}
    prior_w = receiver_state(path[0])
    after_w = receiver_state(path[hi])
    pairs = [after_w["W"+str(i)] for i in range(3) if set(prior_w["W"]).isdisjoint(after_w["W"+str(i)])]
    quiet_join = family=="root_join" and not gained
    if quiet_join:
        assert not pairs
        record = dict(pair=[],all_pairs={f"W{i}":after_w[f"W{i}"] for i in range(3)})
    else:
        assert len(pairs)==1 and set(pairs[0])=={x,z}
        record=local_read(names,palette,path[0],path[hi])
    moves=physical_edits(local,cn,predicted)
    routes={}
    for source,label in (() if quiet_join else (("S",x),("L",z))):
        route=[]
        for a,b in swaps:
            if label in a[1:3]:
                giver,taker = (a,b) if a[1]==label else (b,a)
                route.append(giver[0]+taker[0])
        assert route and route[0]==source+"W"
        first_peer = next(n for n,j,add in moves if j==label and add and n in {"S","L","W"}-{source})
        assert first_peer=="W"
        # An isolated replacement could destroy and recreate a selected role.
        assert not any(not c[5] and label in c[1:3] for c in calls)
        routes[source]=route
    edit_at_k=None
    if family!="two_sites":
        edits=physical_edits(path[:lo+1],names,palette)
        focal=[(i+1,n,j,add) for i,(n,j,add) in enumerate(edits) if n in central_names]
        if gained:
            assert len(focal)==1 and focal[0][1:]==("K",10,True)
            edit_at_k=focal[0][0]
        else:
            assert focal==[]
    final_roots=sorted({j for group in record["all_pairs"].values() for j in group})
    result = dict(family=family,flags=list(flags),presentation=presentation,
                central_order=[c[0] for c in central[1]],ranks={g:entries[g]["rank"] for g in gates},
                incoming=predicted,root_edit=edit_at_k,central_range=[lo,hi],central_edits=len(local)-1,
                record=record,receiver_root=final_roots,routes=routes,global_edits=len(path)-1,
                global_receiver=receiver_state(path[-1]),
                neutral_at_w_during_cell=any(raw[predicted.index(10)] & (1<<cn.index("W"))
                                             for raw in local) if 10 in predicted else False)
    if family=="root_join":
        # Record a stricter local pattern during and after the central call.
        # A parent containing exactly the two labels bounds its leaf supports.
        sites = [[names.index(f"W{i}"+suffix) for suffix in ("","0","1")] for i in range(3)]
        first_label, second_label = palette.index(4), palette.index(9)
        hits = []
        for frame,raw in enumerate(path):
            for fork,left,right in sites:
                occupants = {j for j,mask in enumerate(raw) if (mask >> fork) & 1}
                if occupants != {first_label,second_label}:
                    continue
                leaves = [{j for j in occupants if (raw[j] >> site) & 1} for site in (left,right)]
                if all(len(leaf)==1 for leaf in leaves) and leaves[0]!=leaves[1]:
                    hits.append(frame)
                    break
        inside = [i for i in hits if lo<=i<=hi]
        assert bool(inside)==bool(gained) and hits
        result["pair_4_9_frames"] = dict(first=hits[0],last=hits[-1],
                                         central_first=inside[0] if inside else None)
    if family=="root_join" and presentation==0:
        result["central_names"]=cn
        result["central_path"]=local
        result["gate_entry"]={key:entries["J"][key] for key in ("names","labels","raw","rank")}
    return result


def main(demos, presentation):
    demo=demos/"v16.53-four-child-boundary"
    for filename,expected in PIN.items():
        data=(demo/filename).read_bytes()
        assert sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()==expected
    sys.path.insert(0,str(demo))
    import producer as p
    import verifier as v
    rows=[]
    for family,nflags in (("two_sites",2),("root_gain",1),("root_join",1)):
        reference=None
        for flags in product(range(2),repeat=nflags):
            tree,_,holds,palette,_=make_tree(family,flags,presentation)
            if reference is None:
                reference=(tree,holds,palette)
            diffs={n:set(h)^set(reference[1][n]) for n,h in holds.items() if set(h)!=set(reference[1][n])}
            expected={f"V{i}":{10} for i,bit in enumerate(flags) if bit} if nflags==2 else ({"B":{0}} if flags[0] else {})
            assert tree==reference[0] and palette==reference[2] and diffs==expected
            rows.append(check_one(p,v,family,flags,presentation))
    return rows


if __name__=="__main__":
    print(json.dumps(main(Path(sys.argv[1]).resolve(),int(sys.argv[2])),sort_keys=True,indent=2))
