"""Check the final reader, hidden full branches, and equal-parent positive/negative controls."""
from collections import Counter, defaultdict
from itertools import permutations
import json
import sys
from test import edited_site, TREE, Q, NODES, chains, columns, constellation, release, stock, table


def sig(f,v,tips):
    return tuple(f[v]),tuple(sorted(tuple(f[t]) for t in tips))


def main():
    full,old,focal,redundant,c,k=constellation()
    nodes,base=full["nodes"],full["nested_path"][0]
    orig_tips=nodes[focal]
    A=set(base[0])-set(base[focal])
    successes=Counter()
    role_sets=Counter()
    snapshots=defaultdict(dict)
    collisions={}
    for order_sites in permutations(old):
        mapped=[0]+[i for p in order_sites for i in [p]+nodes[p]]
        v=mapped.index(focal)
        tip0,tip1=NODES[v]
        branch={t:p for p in NODES[0] for t in NODES[p]}
        prior=set(NODES[0][:NODES[0].index(v)])
        start=columns([base[i] for i in mapped],k)
        for order in permutations(range(k)):
            path=stock.normalize(start,TREE,k,Q,order)
            gains={z:chains(path,v,NODES[v],z) for z in A}
            roles=tuple(sorted(z for z in A if gains[z]))
            role_sets[roles]+=1
            assert len(roles)<=1
            changes=[edited_site(before,after)
                     for before,after in zip(path,path[1:])]
            last=max((i for i,t in enumerate(changes,1) if t in NODES[0]),default=0)
            tail=changes[last:]
            assert all(t in branch for t in tail)
            enter=last+sum(branch[t] in prior for t in tail)
            before=path[enter]
            local_order=[z for z in order if before[z] & (1<<v)]
            assert len(local_order)==2
            first,second=local_order
            owners=[next(z for z in order if before[z]&(1<<t)) for t in (tip0,tip1)]
            assert set(owners)==set(local_order)
            expected=[first] if first in A and owners!=local_order else []
            assert set(roles)==set(expected)
            if gains[c]:
                e,=gains[c]
                assert e["second_gain"]==enter+1 and e["first_tip"]==tip1 and e["second_tip"]==tip0
                assert e["first_gain"]<=last and e["parent_gain"]<e["first_gain"]
                r=release(path,e,v)
                assert r["frame"]==enter+4 and r["lost_at"]==tip1
            def physical(state):
                frame=[s[:] for s in base]
                for t,row in zip(mapped,table(state,len(mapped))):
                    frame[t]=row
                return frame
            if first==c:
                frame=physical(before)
                key=(tuple(local_order),tuple(tuple(s) if i not in orig_tips else () for i,s in enumerate(frame)))
                d=dict(parent_order=order_sites,palette=order,entry_frame=enter,tip_roles=owners,
                       focal_support=frame[focal],shared=bool(gains[c]))
                snapshots[key].setdefault(bool(gains[c]),d)
            if not gains[c]:
                continue
            seen_before=False
            unique_decoder=True
            first_collision=None
            first_selected=None
            for i,state in enumerate(path):
                frame=physical(state)
                special=sig(frame,redundant[0],nodes[redundant[0]])
                types=Counter(sig(frame,p,nodes[p]) for p in nodes[0] if frame[p]==frame[0])
                same=[p for p in old if sig(frame,p,nodes[p])==special]
                if [n for n in types.values() if n>=2]!=[2] or same:
                    unique_decoder=False
                if same:
                    if first_collision is None:
                        first_collision=dict(frame=i,physical_full_type=special,active=same)
                    if i<=e["second_gain"]:
                        seen_before=True
                    if i<len(changes):
                        site=mapped[changes[i]]
                        if any(site in [p]+nodes[p] for p in same) and first_selected is None:
                            first_selected=dict(frame=i,physical_site_changed_next=site,indistinguishable=same+redundant)
            successes["verified_original_c"]+=1
            successes["some_indistinguishable_full_copy"]+=first_collision is not None
            successes["collision_by_second_gain"]+=seen_before
            successes["next_edit_selects_one_of_full_copies"]+=first_selected is not None
            successes["uniform_pair_decodable_every_frame"]+=unique_decoder
            label="collision" if first_collision else "no_collision"
            collisions.setdefault(label,dict(parent_order=order_sites,palette=order,
                                           first_collision=first_collision,select=first_selected))
    both=[d for d in snapshots.values() if len(d)==2]
    return dict(shared_roles_per_presentation={"/".join(map(str,s)) or "none":n for s,n in sorted(role_sets.items())},
                sibling_order_rule_checks=sum(role_sets.values()),positive_scaffold_checks=dict(successes),
                scaffold_examples=collisions,matched_groups=len(both),
                matched_example=next((list(d.values()) for d in both),None))


if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
