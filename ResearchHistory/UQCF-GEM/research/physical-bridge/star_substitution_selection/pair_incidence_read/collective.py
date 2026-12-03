"""Check the symmetric deposition bound and the width-two exchange on existing sites."""
from collections import Counter
from itertools import combinations, permutations, product
from math import factorial
import json
from pathlib import Path
import sys
from check import entry, m9, run, verify_nested
from inherited_binding import load_clearance
from verifier import covering_number

sys.path.insert(0,str(Path(__file__).resolve().parents[1] / "clearance_order_and_custody"))
from grade import ledger


def frozen(row):
    return tuple(tuple(sorted(x)) for x in row)


def exchange(pre, nodes, focal):
    """Use the first acquired state only. Discover the block and incoming role in that state."""
    rows = list(map(frozenset,pre))
    proper = [v for v in nodes[0] if rows[v] != rows[0]]
    exceptional, = [v for v in proper if len(rows[v])==len(nodes[v])+1]
    assert exceptional == focal
    B = frozenset.union(*(rows[t] for t in nodes[focal]))
    c, = rows[focal]-B
    other = [v for v in proper if v!=focal and c in rows[v]]
    out = list(rows)
    out[focal] = frozenset({c})
    for t in nodes[focal]:
        out[t] = frozenset({c})
    for v in other:
        for t in [v]+nodes[v]:
            if c in rows[t]:
                out[t] = (rows[t]-{c}) | B
    return frozen(out), B, c, other


def custody(frames,nodes):
    parents = {t:v for v,children in enumerate(nodes) for t in children}
    owners = {(v,x):v for v,row in enumerate(frames[0]) for x in row}
    for v,x,op,origins in ledger(frames,nodes):
        if op=="-":
            for origin in origins:
                assert owners[origin,x]==v
                owners[origin,x] = parents[v]
    for (_,x),v in owners.items():
        assert x in frames[-1][v]
    return tuple(sorted((v,x,w) for (v,x),w in owners.items()))


def route(record,focal,u,v,c,first,second):
    nodes = record["nodes"]
    bound = record["facts"]["parent_boundaries"][1]
    frames = record["nested_path"][:bound+1]
    rows = list(map(set,frames[-1]))
    edits = []
    def edit(site,role,add):
        assert (role not in rows[site])==add
        if add:
            rows[site].add(role)
        else:
            rows[site].remove(role)
        edits.append((site,role,add))
        frames.append([sorted(row) for row in rows])
    def move_tip(old,new,tip):
        edit(tip,new,True)
        edit(tip,old,False)
    def holder(parent,role):
        t, = [t for t in nodes[parent] if role in rows[t]]
        return t
    move_tip(u,c,holder(focal,u))
    edit(focal,u,False)
    for parent in first:
        t = holder(parent,c)
        edit(parent,u,True)
        move_tip(c,u,t)
        edit(parent,c,False)
    before_second = len(frames)-1
    move_tip(v,c,holder(focal,v))
    edit(focal,v,False)
    for parent in second:
        t = holder(parent,u)
        edit(parent,v,True)
        edit(t,v,True)
    return frames,edits,before_second


def minimum_endpoints(pre,nodes,focal,B,c,canonical,q):
    """Enumerate all assignments at the proven minimum of q-1 off-branch parents."""
    rows = list(map(frozenset,pre))
    A = rows[0]-B
    outside = tuple(sorted(A-{c}))
    full = [v for v in nodes[0] if rows[v]==rows[0]]
    descendants = [v for v in nodes[0] if v!=focal]
    blockers = [B|{a} for a in outside]
    parent_tables = 0
    distances = Counter()
    unique_best = set()
    focal_rows = [{c}|set(extra)|block for size in range(len(outside)+1)
                  for extra in combinations(outside,size) for block in (set(),set(B))]
    for chosen in combinations(descendants,len(outside)):
        for hosts in permutations(chosen):
            candidate = list(rows)
            for v,target in zip(hosts,blockers):
                candidate[v] = target
            if len({candidate[v] for v in full})!=1:
                continue
            for target in focal_rows:
                candidate[focal] = frozenset(target)
                if covering_number([candidate[v] for v in nodes[0]])!=q:
                    continue
                # Every nonfocal target has two disjoint invariant nonempty tip rows.
                # Every focal tip contains c, so its hitting rank is one.
                parent_tables += 1
                assert target=={c} and set(chosen)=={v for v in descendants
                                                     if rows[v]!=rows[0] and c in rows[v]}
                for orientations in product((0,1),repeat=len(hosts)):
                    endpoint = list(candidate)
                    for t in nodes[focal]:
                        endpoint[t] = frozenset({c})
                    for v,a,index in zip(hosts,outside,orientations):
                        first,second = nodes[v]
                        endpoint[first],endpoint[second] = ((B,frozenset({a})) if index==0
                                                           else (frozenset({a}),B))
                    edits = sum(len(old^new) for old,new in zip(rows,endpoint))
                    distances[edits] += 1
                    if edits==6*q:
                        unique_best.add(frozen(endpoint))
    assert parent_tables==factorial(q-1)
    assert min(distances)==6*q and distances[6*q]==1 and unique_best=={canonical}
    return dict(changed_nonfocal_parent_minimum=q-1,parent_assignments=parent_tables,
                endpoint_distances=dict(sorted(distances.items())),minimum_endpoint_count=1)


def study(case):
    record,errors = run(case)
    assert not errors
    p = case["identity"][1]
    h,q,k = p["h"],p["q"],p["k"]
    nodes = record["nodes"]
    focal,initial_B,C = entry(record)
    fine = record["nested_path"]
    pre = fine[record["facts"]["parent_boundaries"][1]]
    end,B,c,other = exchange(pre,nodes,focal)
    assert B==initial_B and c in C
    if q==3:
        assert C=={c}
    root_rank = lambda f: covering_number([frozenset(f[v]) for v in nodes[0]])
    tip_rank = lambda f: covering_number([frozenset(f[t]) for t in nodes[focal]])
    # Direct invariant deposition with all other parents fixed.
    direct = list(map(set,pre))
    for t in nodes[focal]:
        direct[t].add(c)
    assert (root_rank(direct),tip_rank(direct))==(q-1,1)
    assert verify_nested([[sorted(s) for s in direct]],nodes,record["targets"],k)==[
        "global native deviation exceeds one"]
    problems = verify_nested([[list(s) for s in end]],nodes,record["targets"],k)
    assert (root_rank(end),tip_rank(end))==(q,1)
    assert bool(problems)==(h==3)
    summary=dict(h=h,q=q,incoming=c,tip_block=sorted(B),affected_proper_parents=other,
                 direct_ranks=[q-1,1],direct_total_deviation=h,
                 exchange_ranks=[q,1],exchange_state_errors=problems)
    if h==3:
        return summary
    # Transport the rank deficit while allowing the received role to be lost.
    # Restore the root rank, then add the opposite B role to each original tip.
    rollback = record["nested_path"][:record["facts"]["parent_boundaries"][1]+1]
    reverted = list(map(set,pre))
    reverted[focal].remove(c)
    rollback.append([sorted(s) for s in reverted])
    for t in nodes[focal]:
        missing, = B-reverted[t]
        reverted[t].add(missing)
        rollback.append([sorted(s) for s in reverted])
    assert not verify_nested(rollback,nodes,record["targets"],k)
    assert root_rank(reverted)==q and tip_rank(reverted)==1
    assert c not in reverted[focal] and all(reverted[t]==B for t in nodes[focal])
    summary["deficit_only_control"]=dict(edits=3,final_focal=sorted(reverted[focal]),
                                         final_tips=[sorted(reverted[t]) for t in nodes[focal]])
    summary["minimum_endpoint_check"]=minimum_endpoints(pre,nodes,focal,B,c,end,q)
    # Symmetry of the proposed map under all label renamings on this example.
    for perm in permutations(range(k)):
        renamed = [sorted(perm[z] for z in row) for row in pre]
        mutated,*_ = exchange(renamed,nodes,focal)
        assert mutated==frozen([[perm[z] for z in row] for row in end])
    by_first = Counter()
    final_owners = set()
    route_count = 0
    first_example = None
    for (u,v),first,second in product(permutations(sorted(B)),permutations(other),permutations(other)):
        frames,edits,mid = route(record,focal,u,v,c,first,second)
        assert not verify_nested(frames,nodes,record["targets"],k)
        assert frozen(frames[-1])==end
        distance=sum(len(set(old)^set(new)) for old,new in zip(pre,end))
        assert len(edits)==len(set((s,x) for s,x,_ in edits))==distance==6*q
        assert root_rank(frames[mid])==q and tip_rank(frames[mid])==2
        # Direct call demonstrates why the stock M9 lift cannot implement this second write.
        before=frames[mid]
        masks=[sum(1<<t for t,row in enumerate(before) if z in row) for z in range(k)]
        clear,_=load_clearance()
        try:
            clear(masks,nodes,focal,v,c,[])
        except ValueError as exc:
            assert str(exc)=="destination used in proper descendants"
        else:
            raise AssertionError("stock clearance accepted an already occupied destination")
        final_owners.add(custody(frames,nodes))
        by_first[u]+=1
        route_count+=1
        if first_example is None:
            first_example=dict(ordered_block=[u,v],first_branches=first,second_branches=second,
                               edits=edits,root_rank_before_second_tip_write=root_rank(frames[mid]))
    assert len(final_owners)==1
    summary.update(routes=route_count,routes_by_first_role=dict(by_first),distinct_final_holdings=1,
                   distinct_final_original_owner_maps=len(final_owners),edit_distance_from_acquisition=distance,
                   final_parent_rows=[list(end[v]) for v in nodes[0]],example=first_example)
    return summary


if __name__=="__main__":
    print(json.dumps([study(c) for c in m9(None)],sort_keys=True,indent=2))
