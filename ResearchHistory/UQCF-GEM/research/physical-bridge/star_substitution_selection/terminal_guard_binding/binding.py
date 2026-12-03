"""Decode the guard inventory, enumerate its symmetries and check the actual opening edits."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb, factorial
import json
from pathlib import Path
import sys

siblings = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(siblings/"clearance_return_memory"))
from matched_calls import m9, run
from universe import guard_case
from verifier import verify_nested, covering_number


def support(labels, rename):
    return frozenset(rename[x] for x in labels)


def one_case(case):
    record, errors = run(case)
    assert not errors
    _,p,_,ch=case["identity"]
    h,q=p["h"],p["q"]
    nodes=record["nodes"]
    initial=tuple(frozenset(r) for r in record["nested_path"][0])
    branches=nodes[0]
    palette=initial[0]
    full=[v for v in branches if initial[v]==palette]
    proper=[v for v in branches if v not in full]
    isolated,=[v for v in proper if all(initial[v].isdisjoint(initial[w]) for w in proper if w!=v)]
    B=initial[isolated]
    D=frozenset.union(*(initial[t] for t in nodes[full[0]]))
    assert all(frozenset.union(*(initial[t] for t in nodes[v]))==D for v in full)
    C=palette-(B|D)
    assert len(D)==len(B)==h and not D&B and len(C)==q-2
    assert Counter(initial[v] for v in proper if v!=isolated)==Counter(
        frozenset(S) for S in combinations(sorted(C|D),h))
    assert all({next(iter(initial[t])) for t in nodes[v]}==initial[v] for v in proper)
    inventory=Counter(frozenset(S) for S in combinations(sorted(palette-D),h))
    inventory[D]+=1
    inventory[palette]+=len(full)
    target=tuple(frozenset(S) for S in ch["target"])
    assert inventory==Counter(target)==Counter(map(frozenset,record["path"][-1]))

    # Edges that attach a label of the other proper-row component to a source parent.
    links={(v,x) for v in proper for x in ((C|D) if v==isolated else B)}
    allowed=set(links)
    group_on_target=set()
    source_rows={initial[v]:v for v in proper}
    for d,c,b in product(permutations(sorted(D)),permutations(sorted(C)),permutations(sorted(B))):
        rename=dict(zip(sorted(D)+sorted(C)+sorted(B),d+c+b))
        site={0:0}
        for v in branches:
            site[v]=v if v in full else source_rows[support(initial[v],rename)]
            destination={initial[t]:t for t in nodes[site[v]]}
            for t in nodes[v]:
                site[t]=destination[support(initial[t],rename)]
        assert len(set(site.values()))==len(initial)
        assert all(support(initial[v],rename)==initial[site[v]] for v in site)
        allowed={e for e in allowed if (site[e[0]],rename[e[1]])==e}
        if all(rename[x]==x for x in C|D):
            assert all(site[v]==v for v in branches)
            group_on_target.add(tuple(support(row,rename) for row in target))
    split=sum(n for row,n in inventory.items() if row&B and not B<=row)
    assert split==comb(h+q-2,h)-comb(q-2,h)-1 and len(group_on_target)==factorial(h)
    current=record["path"]
    affected,=[v for v in range(len(branches)) if current[0][v]!=current[1][v]]
    x,=set(current[1][affected])-set(current[0][affected])
    assert branches[affected]==isolated and x in C
    assert (allowed=={(isolated,x)} if q==3 else allowed==set())
    assert record["facts"]["parent_boundaries"][1]==1
    # On the input v16.54 uses its word to choose the opening role objectively compared above.
    init_parent=tuple(initial[v] for v in branches)
    after=tuple(map(frozenset,current[1]))
    opening=dict(parent_site=isolated, first_label=x,
                 source_rank=[covering_number(init_parent),covering_number(after)])
    if q==3:
        cut,=set(current[1][affected])-set(current[2][affected])
        assert cut in B
        choices=[]
        tip_rows=record["nested_path"][0]
        for y in sorted(B):
            t,=[t for t in nodes[isolated] if initial[t]=={y}]
            # Build the exact local clearance for the only spare after the bridge.
            frames=[[set(row) for row in tip_rows]]
            for v,j,add in ((isolated,x,True),(t,x,True),(t,y,False),(isolated,y,False)):
                frame=list(frames[-1])
                frame[v]=frame[v]|{j} if add else frame[v]-{j}
                frames.append(frame)
            raw=[[sorted(row) for row in frame] for frame in frames]
            assert not verify_nested(raw,nodes,record["targets"],p["k"])
            if y==cut:
                assert raw==record["nested_path"][:record["facts"]["parent_boundaries"][2]+1]
            choices.append(dict(cut=y,recipient=t))
        opening.update(actual_cut=cut,legal_local_choices=choices)

    # Same entry, same shift, genuine guard_case with the alternative reflection switch.
    other_case=guard_case(h,q,len(branches),ch["shift"],0,"M9")
    other,errors=run(other_case)
    assert not errors and other["nested_path"][0]==record["nested_path"][0]
    assert Counter(map(frozenset,other["path"][-1]))==Counter(init_parent)!=inventory
    j,=[v for v in range(len(branches)) if other["path"][0][v]!=other["path"][1][v]]
    y,=set(other["path"][1][j])-set(other["path"][0][j])
    endfine=list(map(frozenset,record["nested_path"][-1]))
    end_tip_sets={frozenset.union(*(endfine[t] for t in nodes[v]))
                  for v in branches if endfine[v]==palette}
    if len(end_tip_sets)==1:
        assert end_tip_sets=={D}
    return dict(h=h,q=q,terminal_full_tip_sets=sorted(sorted(s) for s in end_tip_sets),parents=len(branches),full_parents=len(full),isolated=sorted(B),
                full_tip_union=sorted(D),remaining_core_labels=sorted(C),
                unordered_terminal_match=True,split_target_rows=split,assignment_orbit_under_B=len(group_on_target),
                connecting_additions=len(links),invariant_connecting_additions=len(allowed),opening=opening,
                unreflected_control=dict(same_fine_entry=True,first_parent=branches[j],first_label=y,
                                         reproduces_entry_inventory=True))

if __name__=="__main__":
    print(json.dumps([one_case(c) for c in m9(None)],indent=2,sort_keys=True))
