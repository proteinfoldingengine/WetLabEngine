"""Lower and upper witnesses for new row-bearing addresses with inherited symmetries."""
from collections import Counter
from itertools import combinations, permutations, product
import json
from binding import m9, run, support


def study(case):
    r, errors=run(case)
    assert not errors
    nodes=r["nodes"]
    fine=list(map(frozenset,r["nested_path"][0]))
    full=[v for v in nodes[0] if fine[v]==fine[0]]
    proper=[v for v in nodes[0] if v not in full]
    isolated,=[v for v in proper if all(fine[v].isdisjoint(fine[w]) for w in proper if w!=v)]
    B=fine[isolated]
    D=frozenset.union(*(fine[v] for v in nodes[full[0]]))
    C=fine[0]-(B|D)
    h,m=len(B),len(C)
    target=Counter(frozenset(s) for s in case["identity"][3]["target"])
    split=[row for row in target if 0<len(row&B)<h]
    split_both=[row for row in split if 0<len(row&C)<m]
    old={fine[v]:v for v in proper}
    tips={next(iter(fine[v])):v for v in nodes[isolated]}
    # Singletons are existing site IDs. Pairs are new addresses (an existing tip, a label).
    proposed={(v,):fine[v] for v in full+[old[D],isolated]}
    if m==1:
        for b,t in tips.items():
            proposed[t,]=(B-{b})|C
    else:
        for b,t in tips.items():
            for c in C:
                proposed[t,c]=(B-{b})|{c}
        if h==2:
            proposed[old[C],]=C
        else:
            for b,t in tips.items():
                proposed[t,]=C|{b}
    assert Counter(proposed.values())==target
    fresh=sum(len(address)==2 for address in proposed)
    assert fresh==len(split_both)==(0 if m==1 else 2*h)

    possible={row:set(range(len(nodes))) for row in split}
    for bp,cp,dp in product(permutations(sorted(B)),permutations(sorted(C)),permutations(sorted(D))):
        rename=dict(zip(sorted(B)+sorted(C)+sorted(D),bp+cp+dp))
        site={0:0}
        for v in nodes[0]:
            new=v if v in full else old[support(fine[v],rename)]
            site[v]=new
            index={fine[t]:t for t in nodes[new]}
            for t in nodes[v]:
                site[t]=index[support(fine[t],rename)]
        for row in split:
            if support(row,rename)!=row:
                possible[row]={v for v in possible[row] if site[v]!=v}
        for address,row in proposed.items():
            transformed=(site[address[0]],) if len(address)==1 else (site[address[0]],rename[address[1]])
            assert proposed[transformed]==support(row,rename)
    assert all(not possible[row] for row in split_both)
    assert all(possible[row]<=set(tips.values()) for row in split)
    # Count equivariant bijections from the split rows to the original B tips for q=3.
    matchings=None
    if m==1:
        ordered_tips=[tips[b] for b in sorted(B)]
        canonical_rows=[(B-{b})|C for b in sorted(B)]
        matchings=sum(all(t in possible[row] for t,row in zip(ordered_tips,image)) for image in permutations(canonical_rows))
        assert matchings==(2 if h==2 else 1)
        # All split rows contain the bridge, so the old tip hitting rank would be exactly 1.
        assert set.intersection(*(set(row) for row in canonical_rows))==set(C)
        assert not C<=fine[isolated]
    return dict(h=h,q=m+2,total_terminal_rows=sum(target.values()),split_original_block=len(split),
                rows_with_no_old_compatible_site=len(split_both),fewest_new_addresses=fresh,
                new_addresses_in_witness=[address for address in proposed if len(address)==2],
                possible_tip_bijections_for_q3=matchings)


if __name__=="__main__":
    print(json.dumps([study(c) for c in m9(None)],sort_keys=True,indent=2))
