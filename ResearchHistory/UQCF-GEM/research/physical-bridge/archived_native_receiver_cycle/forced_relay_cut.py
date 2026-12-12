"""Derive the only terminal pruning from singleton carrier leaves and replay its downstream effect."""
from collections import Counter
from functools import lru_cache
from itertools import permutations, product
import json
from pathlib import Path
import sys
from unittest.mock import patch

from rank_dispatch import load
from recursive_exchange import physical_edits
from remote_relay_onset import fixture
from width_selected_destination import layout, leaf


def prepare(cargo, order, forked, tips):
    tree, supports = fixture(cargo, order, "base", forked)
    # The cargo now has a required descendant at T0.
    supports["T"], supports["T0"] = (cargo,8,9), (cargo,)
    def extend(node):
        name, children = node
        if name == "N2":
            return name, (leaf("N2L"), leaf("N2R"))
        return name, tuple(extend(child) for child in children)
    supports["N2L"], supports["N2R"] = (tips[0],), (tips[1],)
    return extend(tree), supports


def encode(tree, supports):
    shape, names = layout(tree)
    parents = [-1] * len(names)
    def visit(node):
        name, children = node
        for c in children:
            parents[names.index(c[0])] = names.index(name)
            visit(c)
    visit(tree)
    rows = [[i for i,n in enumerate(names) if j in supports[n]] for j in range(10)]
    return shape, names, parents, rows


def terminal_from_leaves(parents, rows):
    minimal = [{0} for _ in rows]
    internal = set(parents[1:])
    for i in range(1,len(parents)):
        if i not in internal:
            owner, = [j for j,row in enumerate(rows) if i in row]
            v = i
            while v and v not in minimal[owner]:
                minimal[owner].add(v)
                v = parents[v]
    return [sorted(row) for row in minimal]


def check_terminal_formula(atom):
    counts = Counter()
    for _, parents in atom.shapes(5):
        leaves = [i for i in range(1,len(parents)) if i not in parents[1:]]
        by_view = atom.legal(parents)
        legal_masks = {sum(1<<i for i in view) for view in by_view}

        @lru_cache(None)
        def endpoints(masks):
            ends = set()
            for j,mask in enumerate(masks):
                for i in range(1,len(parents)):
                    smaller = mask & ~(1<<i)
                    if smaller == mask or smaller not in legal_masks:
                        continue
                    if any(other & (1<<i) for k,other in enumerate(masks) if k!=j):
                        ends.update(endpoints(masks[:j] + (smaller,) + masks[j+1:]))
            return ends or {masks}

        for rows in atom.covers(parents):
            holders = [[j for j,row in enumerate(rows) if i in row] for i in leaves]
            predicted = set()
            for assignment in product(*holders):
                masks = [1]*len(rows)
                for vertex,j in zip(leaves,assignment):
                    while vertex:
                        masks[j] |= 1<<vertex
                        vertex = parents[vertex]
                predicted.add(tuple(masks))
            masks = tuple(sum(1<<i for i in row) for row in rows)
            assert predicted == endpoints(masks)
            counts["starts"] += 1
            counts["unique_terminal"] += int(len(predicted)==1)
            counts["multiple_terminal"] += int(len(predicted)>1)
            counts["terminal_choices"] += len(predicted)
    return dict(counts)


def all_atoms(atom, av, parents, rows):
    found = []
    for j, row in enumerate(rows):
        for i in row:
            try:
                rec = atom.atomic(parents,rows,j,i)
            except ValueError:
                continue
            av.verify_atomic(rec)
            found.append(rec)
    return found


def prove_pruning(atom, av, parents, rows):
    target = terminal_from_leaves(parents,rows)
    report = atom.factor(parents,rows,target)
    av.verify_factor(report)
    steps = report["steps"]
    current = rows
    for step in steps:
        admissible = all_atoms(atom,av,parents,current)
        assert admissible == [step]
        current = step["after"]
    assert current == target and not all_atoms(atom,av,parents,current)
    return current, steps


def downstream(p, v, shape, names, rows):
    raw = [sum(1<<i for i in row) for row in rows]
    q = v.profile_check(shape,len(raw),raw)
    stack, visits, transfers, boundaries = [], [], [], []
    norm, replace, lift = p.normalize, p.replace_role, p.lift_root_path
    def watch_norm(state, t, k, ranks):
        if stack:
            invocation = sys._getframe(1).f_locals
            ns, labels = stack[-1]
            local_names = [ns[i] for i in invocation["vs"]]
            local_labels = [labels[i] for i in invocation["labels"]]
        else:
            local_names, local_labels = names, list(range(k))
        stack.append((local_names, local_labels))
        try:
            path = norm(state,t,k,ranks)
        finally:
            stack.pop()
        if local_names[0]=="K":
            visits.append((local_names,local_labels,path))
            v.path_check(t,k,ranks,path,state,v.model(t,ranks,k)[2])
        return path
    def watch_replace(state,nodes,child,old,new,path):
        ns, labels = stack[-1]
        if ns[0]=="K" and len(visits)==1:
            assert sys._getframe(1).f_back.f_code.co_name=="cross"
            transfers.append((ns[child],labels[old],labels[new]))
        return replace(state,nodes,child,old,new,path)
    def watch_lift(state,t,*args):
        path = lift(state,t,*args)
        if t==shape:
            boundaries.append(path)
        return path
    with patch.object(p,"normalize",watch_norm), patch.object(p,"replace_role",watch_replace), patch.object(p,"lift_root_path",watch_lift):
        path = p.normalize(raw,shape,len(rows),q)
    v.path_check(shape,len(rows),q,path,raw,v.model(shape,q,len(rows))[2])
    assert len(visits)==2 and len(transfers)%2==0
    kn,labels,cell = visits[1]
    segment, = boundaries
    entrance, = [i+len(segment)-1 for i,s in enumerate(path) if s==segment[0] and path[i:i+len(segment)]==segment]
    prefix = [e for e in physical_edits(path[:entrance+1],names,range(len(rows))) if e[0] in kn]
    local = physical_edits(cell,kn,labels)
    assert local == physical_edits(path[entrance:entrance+len(cell)],names,range(len(rows)))
    result = []
    sites_per_fork = 3 if len(kn) == 13 else 1
    assert len(kn) in (5,13)
    assert len(local) == 4*sites_per_fork*(len(transfers)//2)
    for hop,(left,right) in enumerate(zip(transfers[::2],transfers[1::2]),1):
        sender, payload, desired = left
        receiver, other, received = right
        assert (payload,desired) == (received,other)
        delivered = cell[hop*4*sites_per_fork]
        for suffix in ("","L","R") if sites_per_fork == 3 else ("",):
            site = kn.index(receiver+suffix)
            assert [j for j,z in zip(labels,delivered) if z >> site & 1] == [payload]
        result.append([sender,receiver,payload])
    global_moves = physical_edits(path,names,range(len(rows)))
    focus_removals = [(i+1,j,path[i]==raw) for i,(n,j,gain) in enumerate(global_moves)
                      if n=="N2" and j in (5,9) and not gain]
    return dict(source_removals=focus_removals,hops=result, local_edits=len(local), global_edits=len(path)-1, boundary=entrance,
                ordered_palette=labels, receiver_history=prefix,
                receiver_entry=[cell[0][labels.index(j)] for j in range(4)],
                receiver_exit=[[j for j,mask in enumerate(path[-1]) if mask >> names.index(n) & 1] for n in kn])


def main(demos):
    src = demos/"v16.26-consistency-increment-law"
    atom, av = load("forced_relay_atom",src/"engine.py"), load("forced_relay_checker",src/"verify.py")
    sys.path.insert(0,str(demos/"v16.53-four-child-boundary"))
    import producer as p
    import verifier as v
    small_census = check_terminal_formula(atom)
    baseline, reference, panel = [], [], []
    counts = Counter()
    for cargo in (1,2,3):
        for forked in (False,True):
            shape, names, parents, rows = encode(*fixture(cargo,"0123","base",forked))
            atoms = all_atoms(atom,av,parents,rows)
            found = [(r["index"],names[r["leaf"]],r["trigger"]) for r in atoms]
            assert set(found)=={(cargo,"J",False),(5,"N2",True),(9,"N2",False)}
            direct = downstream(p,v,shape,names,rows)
            assert direct["source_removals"] == [(1,9,True),(38 if forked else 22,5,False)]
            assert not direct["hops"]
            baseline.append(dict(cargo=cargo,forked=forked,legal=found,direct=direct))
            for order in permutations("0123"):
                comparisons = []
                for tips in product((5,9), repeat=2):
                    shape,names,parents,rows = encode(*prepare(cargo,order,forked,tips))
                    terminal,steps = prove_pruning(atom,av,parents,rows)
                    sequence = [(r["index"],names[r["leaf"]]) for r in steps]
                    expectation = {(5,5):[(9,"N2"),(9,"N")],(9,9):[(5,"N2")]}
                    assert sequence == expectation.get(tips,[])
                    result = downstream(p,v,shape,names,terminal)
                    desired = [["K"+order[i],"K"+order[i+1],cargo] for i in range(cargo)] if tips==(9,9) else []
                    assert result["hops"] == desired
                    comparisons.append(result)
                    bypass = None
                    if tips == (9,9):
                        bypass = downstream(p,v,shape,names,rows)
                        assert not bypass["hops"]
                        comparisons.append(bypass)
                    row = dict(cargo=cargo,forked=forked,order="".join(order),tips=tips,
                               legal_sequence=sequence,hops=result["hops"],global_edits=result["global_edits"])
                    counts[(tips,len(sequence),len(desired))] += 1
                    panel.append(row)
                    if order == tuple("0123"):
                        reference.append(dict(**row,parents=parents,names=names,source_views=rows,
                                              terminal_views=terminal,receipts=steps,downstream=result,bypass=bypass))
                for key in ("receiver_history","receiver_entry","receiver_exit"):
                    assert all(r[key]==comparisons[0][key] for r in comparisons)
    return dict(main_runs=len(panel),bypass_runs=sum(1 for r in panel if r["tips"]==(9,9)),
                finite_census=small_census,old_fixture=baseline,counts=[dict(tips=t,prunes=n,hops=h,runs=count)
                for (t,n,h),count in sorted(counts.items())],reference=reference,panel=panel)


if __name__ == "__main__":
    print(json.dumps(main(Path(sys.argv[1]).resolve()), indent=2))
