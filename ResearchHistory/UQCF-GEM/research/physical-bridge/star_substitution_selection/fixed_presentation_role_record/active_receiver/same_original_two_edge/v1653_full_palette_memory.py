"""Reconstruct an archived four-child expansion/contraction lift with one occurrence bit."""
from collections import Counter
import json
from unittest.mock import patch

from v1653_stock_arrival_pair import binary, leaf, producer, verifier
from v1653_live_frame import initial_state


def reconstruct(state, tree, profile, order, lift):
    children, ranks, widths=producer.data(tree,profile)
    root_children=children[0]
    assert len(root_children)==4 and ranks[0] in (1,2)
    target=[set(s) for s in producer.palettes(order,[widths[c] for c in root_children],ranks[0])]
    palette=set(order)
    path=[list(state)]
    seen_full=False
    while True:
        held=[{j for j in order if path[-1][j] >> c & 1} for c in root_children]
        seen_full |= all(s==palette for s in held)
        if seen_full:
            edit=next(((i,j) for i in range(4) for j in order if j in held[i]-target[i]),None)
            if edit is None:
                assert held==target
                return path
        else:
            edit=next((i,j) for i in range(4) for j in order if j not in held[i])
        i,j=edit
        nxt=[s.copy() for s in held]
        if seen_full:
            nxt[i].remove(j)
        else:
            nxt[i].add(j)
        piece=lift(path[-1],tree,profile,[held,nxt],order,[])
        path.extend(piece[1:])


def check(state, tree, profile, order):
    archive_lift=producer.lift_root_path
    paths=[]
    def observe(start, shape, q, plan, palette, trace):
        result=archive_lift(start,shape,q,plan,palette,trace)
        assert shape==tree
        modeled=reconstruct(start,shape,q,palette,archive_lift)
        assert modeled==result
        paths.append((len(plan)-1,len(result)-1))
        return result
    clean=producer.normalize(state,tree,len(order),profile,order=order)
    with patch.object(producer,'lift_root_path',observe):
        recorded=producer.normalize(state,tree,len(order),profile,order=order)
    assert clean==recorded and len(paths)==1
    # Relabel physical roles into the independent verifier's default order.
    ordered_path=[[raw[j] for j in order] for raw in clean]
    end=verifier.model(tree,profile,len(order))[2]
    verifier.path_check(tree,len(order),profile,ordered_path,ordered_path[0],end)
    return paths[0]


def main():
    results=Counter()
    for shape in [(leaf,)*4,(binary,leaf,leaf,leaf),(leaf,binary,binary,leaf)]:
        for rank in (1,2):
            profile=[rank]+[2 for c in shape if c]
            minimum=producer.data(shape,profile)[2][0]
            for k in (minimum,minimum+2):
                for perm in ('identity','reversal','cyclic'):
                    for mode in ('compact','inflated'):
                        state=producer.initial(shape,k,profile,perm,mode)
                        for order in (list(range(k)),list(reversed(range(k)))):
                            root_edits,primitive=check(state,shape,profile,order)
                            results['rank_'+str(rank)+'_runs']+=1
                            results['root_edits']+=root_edits
                            results['primitive_lift_edits']+=primitive
    for hole in (False,True):
        root_edits,primitive=check(initial_state(4,hole),(binary,leaf,leaf,leaf),[1,2],list(range(4)))
        assert root_edits<primitive
    print(json.dumps(dict(archive_template_checks=dict(sorted(results.items())),additional_witness_arms=2),indent=2))


if __name__=='__main__':
    main()
