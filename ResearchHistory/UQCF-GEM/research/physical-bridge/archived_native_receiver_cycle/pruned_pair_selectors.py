"""Enumerate legal pruning paths and replay their output through the paired receiver."""
from itertools import product
from pathlib import Path
from hashlib import sha256
import json
import sys

from forced_relay_cut import all_atoms
from paired_receiver_record import LEFT, RIGHT, ORDERS, TRAVERSALS, actual_cell, cell, local_read, priorities
from rank_dispatch import load
from width_selected_destination import layout, leaf, run


def prepare(x, z, presentation, split=False, bare=False):
    order = ("S","L","W") if presentation == 0 else ("W","L","S")
    central, holds = cell(order, tuple(TRAVERSALS[(presentation+i)*7] for i in range(3)))
    tree = central
    for d, labels in enumerate(((0,), (1,), (2,), (3,), LEFT, RIGHT, (6,), (4,), (7,), (8,))):
        marker, spare, root = f"M{d}", f"U{d}", f"P{d}"
        if d in (4,5) and not bare:
            marker_tree = marker, (leaf(marker+"a"),leaf(marker+"b"))
            tip = x if d == 4 else z
            holds[marker+"a"] = (tip,)
            holds[marker+"b"] = (next(j for j in labels if j != tip),) if split else (tip,)
        else:
            marker_tree = leaf(marker)
        siblings = (marker_tree,tree,leaf(spare))
        tree = root,tuple(siblings[i] for i in ORDERS[(presentation+d)%6])
        holds.update({root:tuple(range(11+d)), marker:labels, spare:(10+d,)})
    return tree,central,holds


def enumerate_states(tree, holds, atom, verifier):
    _, names = layout(tree)
    index = {name:i for i,name in enumerate(names)}
    parents = [-1]*len(names)
    def visit(node):
        for child in node[1]:
            parents[index[child[0]]] = index[node[0]]
            visit(child)
    visit(tree)
    initial = [[i for i,name in enumerate(names) if j in holds[name]] for j in range(20)]
    states, edges = {}, []
    def visit_state(rows, cuts):
        key = tuple(sorted(cuts))
        if key in states:
            assert rows == states[key]
            return
        states[key] = rows
        for rec in all_atoms(atom, verifier, parents, rows):
            name = names[rec["leaf"]]
            edges.append(dict(prior=key, site=name, removed=rec["index"],
                              trigger=rec["trigger"], delta_h=rec["delta_h"],
                              receipt_sha256=sha256(json.dumps(rec,sort_keys=True,separators=(",",":")).encode()).hexdigest()))
            visit_state(rec["after"],cuts+((name,rec["index"]),))
    visit_state(initial,())
    return names,states,edges


def check(demos):
    sys.path.insert(0,str(demos/"v16.53-four-child-boundary"))
    import producer as p
    import verifier as v
    atom = load("selector_atom",demos/"v16.26-consistency-increment-law/engine.py")
    av = load("selector_atom_verifier",demos/"v16.26-consistency-increment-law/verify.py")
    groups = []
    for pres,(x,z) in product(range(2),product(LEFT,RIGHT)):
        tree,central,prior = prepare(x,z,pres)
        names,states,edges = enumerate_states(tree,prior,atom,av)
        states = {tuple(n for n,j in events):rows for events,rows in states.items()}
        assert len(names)==65 and set(states)=={(),("M4",),("M5",),("M4","M5")}
        assert len(edges)==4 and all(e["removed"] == next(j for j in (LEFT if e["site"]=="M4" else RIGHT)
                                            if j != (x if e["site"]=="M4" else z)) for e in edges)
        palette = list(range(20))
        if pres:
            palette.reverse()
        results = []
        for cuts,rows in states.items():
            supports = {n:tuple(j for j,row in enumerate(rows) if i in row) for i,n in enumerate(names)}
            assert all(supports[n]==tuple(sorted(prior[n])) for n in names if n not in cuts)
            # Uncut M4 sees 4 before 7 after the two fixed enclosing promotions.
            # At uncut M5 neither candidate has yet been promoted.
            pair = (x if "M4" in cuts else 4, z if "M5" in cuts else next(j for j in palette if j in RIGHT))
            central_names,local,info = actual_cell(p,v,central,supports,*pair)
            _,path = run(p,v,tree,supports,palette)
            start = names.index("K")
            mask = (1<<len(central_names))-1
            labels = priorities(*pair)
            projected = [[(raw[palette.index(j)]>>start)&mask for j in labels] for raw in path]
            hits = [i for i in range(len(path)-len(local)+1) if projected[i:i+len(local)]==local]
            assert len(hits)==1
            end = hits[0]+len(local)-1
            record = local_read(names,palette,path[0],path[end])
            assert record==info["record"]
            results.append(dict(cuts=cuts,payload=pair,record=record,central_end=end,global_edits=len(path)-1))
        groups.append(dict(tips=[x,z],presentation=pres,edges=edges,replays=results))
    tree,_,holds=prepare(4,5,0,split=True)
    _,states,edges=enumerate_states(tree,holds,atom,av)
    assert list(states)==[()] and edges==[]
    tree,central,holds=prepare(4,5,0,bare=True)
    names,free_states,free_edges=enumerate_states(tree,holds,atom,av)
    assert len(free_states)==9 and len(free_edges)==12
    free_runs=[]
    for cuts,rows in free_states.items():
        if len(cuts)!=2:
            continue
        supports={n:tuple(j for j,row in enumerate(rows) if i in row) for i,n in enumerate(names)}
        x,=supports["M4"]
        z,=supports["M5"]
        assert all(supports[n]==tuple(sorted(holds[n])) for n in names if n not in {"M4","M5"})
        central_names,local,info=actual_cell(p,v,central,supports,x,z)
        _,path=run(p,v,tree,supports,list(range(20)))
        offset=names.index("K")
        mask=(1<<len(central_names))-1
        proj=[[(raw[j]>>offset)&mask for j in priorities(x,z)] for raw in path]
        hits=[i for i in range(len(path)-len(local)+1) if proj[i:i+len(local)]==local]
        assert len(hits)==1
        end=hits[0]+len(local)-1
        record=local_read(names,list(range(20)),path[0],path[end])
        assert record==info["record"]
        free_runs.append(dict(cuts=cuts,survivors=[x,z],record=record))
    assert {tuple(a["survivors"]) for a in free_runs}==set(product(LEFT,RIGHT))
    return dict(groups=groups,split_control_legal_cuts=len(edges),
                common_start=dict(states=len(free_states),edges=free_edges,replays=free_runs))


if __name__=="__main__":
    print(json.dumps(check(Path(sys.argv[1]).resolve()),indent=2,sort_keys=True))
