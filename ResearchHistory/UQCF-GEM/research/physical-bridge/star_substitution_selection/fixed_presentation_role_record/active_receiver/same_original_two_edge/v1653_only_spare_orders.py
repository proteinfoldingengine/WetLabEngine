"""Count paired outcomes with both upstream orders permuted and physical identities restored."""
from collections import Counter
from itertools import permutations
import json
from v1653_only_spare import initial, changed, tree, profile, receiver, first_leaf, second_leaf
from v1653_stock_arrival_pair import producer, verifier, edit_stream


def describe(path, trace, role_order, sites):
    physical_site = {new:old for old,new in sites.items()}
    clearance = next((t for t in trace if t['kind']=='fixed_root_clearance' and t['child']==sites[receiver]),None)
    if clearance is None:
        return None
    old_role = role_order[clearance['x']]
    new_role = role_order[clearance['y']]
    edits = [(physical_site[u],role_order[j],a) for u,j,a in edit_stream(path)]
    pos = next(i for i in range(len(edits)-2)
               if edits[i][0] in (first_leaf,second_leaf) and edits[i][1:] == (new_role,True)
               and edits[i+1:i+3] == [(edits[i][0],old_role,False),(receiver,old_role,False)])
    def support(v):
        return frozenset(role_order[j] for j,m in enumerate(path[pos]) if m >> sites[v] & 1)
    leaves = (support(first_leaf),support(second_leaf))
    eligible = support(receiver).difference(*leaves)
    return (old_role,edits[pos][0],leaves), new_role, eligible


def main():
    counts = Counter()
    old_children = producer.layout(tree)
    for child_order in permutations(range(4)):
        shape = tuple(tree[i] for i in child_order)
        new_children = producer.layout(shape)
        sites = {0:0}
        for new_i,old_i in enumerate(child_order):
            old,new = old_children[0][old_i],new_children[0][new_i]
            sites[old]=new
            sites.update(zip(old_children[old],new_children[new]))
        end = verifier.model(shape,profile,5)[2]
        for role_order in permutations(range(5)):
            outcomes = []
            for raw in (initial,changed):
                state = [sum(1<<new for old,new in sites.items() if raw[j]>>old&1) for j in role_order]
                trace = []
                path = producer.normalize(state,shape,5,profile,trace=trace)
                verifier.path_check(shape,5,profile,path,state,end)
                outcomes.append(describe(path,trace,role_order,sites))
            a,b = outcomes
            counts['presentations'] += 1
            if a is None or b is None or a[0] != b[0]:
                continue
            counts['matched_first_receiver_clearance'] += 1
            if a[1] != b[1]:
                counts['different_replacement'] += 1
            if a[2].isdisjoint(b[2]):
                counts['disjoint_eligible_sets'] += 1
                if len(a[2])==len(b[2])==1:
                    counts['different_singletons'] += 1
                    if (a[0][:2],a[1],b[1]) == ((1,second_leaf),3,2):
                        counts['original_leaf_and_roles_with_singletons'] += 1
    assert counts['presentations']==2880 and counts['original_leaf_and_roles_with_singletons']>0
    print(json.dumps(dict(sorted(counts.items())),indent=2))


if __name__=='__main__':
    main()
