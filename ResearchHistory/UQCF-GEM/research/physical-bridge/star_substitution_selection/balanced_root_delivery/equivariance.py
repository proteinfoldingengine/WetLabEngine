"""Separate receiver addresses, without giving the event rule a preferred branch or a label."""
from itertools import permutations, product
import json
from selector import brute, legal_losses, positive
from pinned import verifier, initial_owners, transfer, move, Carrier, Pruning


def main():
    leaf=()
    fork=(leaf,leaf,leaf)
    arm=(fork,leaf,leaf)
    tree=(arm,arm,arm)
    ch,par,internal=verifier.cached_topology(tree)
    receivers=ch[0]
    sources=[ch[p][0] for p in receivers]
    y,z,x=0,1,2
    rows=[{y,z,x} for _ in ch]
    for p,u in zip(receivers,sources):
        a,b,c=ch[u]
        for v,label in [(a,y),(b,y),(c,z),(ch[p][1],y),(ch[p][2],z)]:
            rows[v]={label}
    common=[sum(1<<v for v,row in enumerate(rows) if j in row) for j in (y,z,x)]
    q=verifier.profile_check(tree,3,common)
    assert q==[1,2,2,2,2,2,2]
    cuts=brute(tree,q,common)
    assert sorted(legal_losses(tree,tuple(q),tuple(common)))==cuts==[(x,u) for u in sources]
    nested_only=[]
    for v,p in par.items():
        for j in rows[v]:
            if len(rows[v])>1 and all(j not in rows[c] for c in ch[v]):
                nested_only.append((j,v))
    assert sorted(nested_only)==cuts
    addresses={0:()}
    for p,children in ch.items():
        for k,v in enumerate(children):
            addresses[v]=addresses[p]+(k,)
    def carrier(raw):
        return Carrier('three-receivers',tuple(addresses[v] for v in ch if raw[x]>>v&1))
    # A policy on the three provenance states chooses one branch, or abstains (value 3).
    # Commutation is checked on every branch permutation, independently of grade arithmetic.
    policies=[]
    for rule in product(range(4),repeat=3):
        if all(rule[g[i]]==(3 if rule[i]==3 else g[rule[i]]) for g in permutations(range(3)) for i in range(3)):
            policies.append(rule)
    assert policies==[(0,1,2),(3,3,3)]
    records={}
    for mode in ('matched_receiver_priors','common_initial_state'):
        arms=[]
        for a,u in enumerate(sources):
            others=[v for v in sources if v!=u]
            start=common[:]
            if mode=='matched_receiver_priors':
                for v in others:
                    start[x] ^= 1<<v
            # Counterpart gains commute. In same-start controls each loss precedes its own gain.
            orders=set(permutations([(v,True) for v in others])) if mode=='matched_receiver_priors' else {
                order for order in permutations([(v,delta) for v in others for delta in (False,True)])
                if all(order.index((v,False))<order.index((v,True)) for v in others)}
            final_custody=None
            for order in sorted(orders):
                history=[start[:]]
                owners=initial_owners(start)
                for v,add in order:
                    state=history[-1][:]
                    assert bool(state[x]>>v&1)!=add
                    state[x]^=1<<v
                    history.append(state)
                    transfer(owners,x,v,add,par)
                assert history[-1]==common
                assert verifier.path_check(tree,3,q,history,start,common)==[0,0,0]
                assert final_custody is None or owners==final_custody
                final_custody=owners
            before=final_custody
            assert positive(cuts,before)==[(x,u)]
            p=par[u]
            after=common[:];after[x]^=1<<u
            assert verifier.path_check(tree,3,q,[common,after],common,after)==[0,0,0]
            fine,coarse=carrier(common),carrier(after)
            prior=[sum(j==x and v==r for (j,_),v in before.items()) for r in receivers]
            input_grade=[sum(j==x and s==v for (j,_),s in before.items()) for v in ch if common[x]>>v&1]
            typed=Pruning(fine,coarse).aggregate(input_grade)
            posterior=[int(typed[coarse.keys.index(addresses[r])]) for r in receivers]
            assert posterior==[g+int(r==p) for g,r in zip(prior,receivers)]
            # Compute actual branch automorphisms that preserve the full origin-owner assignment.
            automorphisms=[]
            for perm in permutations(range(3)):
                address_map={():()}
                for v in ch:
                    key=addresses[v]
                    if key:
                        address_map[key]=(perm[key[0]],)+key[1:]
                inv={key:v for v,key in addresses.items()}
                rename={v:inv[address_map[key]] for v,key in addresses.items()}
                permuted={(j,rename[origin]):rename[owner] for (j,origin),owner in before.items()}
                # All six act on the naked holding table and the same set of legal cuts.
                assert all({rename[v] for v in ch if col>>v&1}=={v for v in ch if col>>v&1} for col in common)
                if permuted==before:
                    automorphisms.append(perm)
            fixed=[v for i,v in enumerate(sources) if all(order[i]==i for order in automorphisms)]
            assert len(automorphisms)==2 and fixed==[u]
            arms.append(dict(source=u,receiver=p,start=start,orders=len(orders),
                before_grade=prior,after_grade=posterior,
                all_receiver_prior_originals=[sorted(t for t,owner in before.items() if owner==r) for r in receivers],
                sole_fixed_source=fixed[0],stabilizing_permutations=automorphisms))
        if mode=='matched_receiver_priors':
            assert all(a['all_receiver_prior_originals']==arms[0]['all_receiver_prior_originals'] for a in arms)
        else:
            assert all(a['start']==arms[0]['start'] for a in arms)
            assert all(a['after_grade']==[2,2,2] for a in arms)
        records[mode]=arms
    return dict(tree='three ternary receiver branches, each with one ternary source and two leaf siblings',
                equivariant_policies_including_abstention=policies,sites=len(ch),profile=q,common=common,sources=sources,receivers=receivers,all_legal_losses=cuts,even_without_rank_constraint=sorted(nested_only),
                preparations=records)


if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
