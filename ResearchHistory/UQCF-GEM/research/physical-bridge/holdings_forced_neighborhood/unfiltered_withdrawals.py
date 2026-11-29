"""Enumerate all stock v16.26 withdrawals and compare with the leaf-choice theorem."""
from functools import lru_cache
from itertools import product
import json

from cut_precedence import PRIOR_SIX, completions
from terminal_record import atom, atom_verifier


def one_bit_audit():
    # R has children A,B; A has children C,D. Every state has the same
    # three labels at the root. Compare all other rows, including coincidences.
    parents = [-1, 0, 0, 1, 1]
    states = {(7, a, b, c, d) for a, b, c, d in product(range(1, 8), repeat=4)
              if c & a == c and d & a == d}
    one_bit_pairs = 0
    futures = {}
    for rows in sorted(states, key=lambda r: sum(x.bit_count() for x in r)):
        h = [tuple(i for i, row in enumerate(rows) if row & (1 << x)) for x in range(3)]
        smaller_states = set()
        for i in range(1, 5):
            for x in range(3):
                try:
                    cut = atom.atomic(parents, h, x, i)
                except ValueError as exc:
                    assert str(exc) in ('leaf', 'non-leaf', 'same union')
                    continue
                atom_verifier.verify_atomic(cut)
                smaller_states.add(tuple(sum(1 << j for j, view in enumerate(cut['after'])
                                             if site in view) for site in range(5)))
        expected = {tuple((row ^ bit) if k == i else row for k, row in enumerate(rows))
                    for i in range(1, 5) for bit in (1, 2, 4) if rows[i] & bit}
        assert smaller_states == expected & states
        futures[rows] = set().union(*(futures[v] for v in smaller_states)) if smaller_states else {rows}
        assert all(futures[v] <= futures[rows] for v in smaller_states)
        predicted = {(7, c | d, b, c, d)
                     for b, c, d in product((1, 2, 4), repeat=3)
                     if b & rows[2] and c & rows[3] and d & rows[4]}
        assert futures[rows] == predicted
        one_bit_pairs += len(smaller_states)
    return dict(valid_states=len(states), comparable_one_bit_pairs=one_bit_pairs,
                one_bit_pairs_with_disjoint_terminal_sets=0)


def main():
    tree, = completions(PRIOR_SIX,4)
    names = list(PRIOR_SIX)
    parents = [-1]+[names.index(dict(tree)[s]) for s in names[1:]]
    labels = tuple(sorted(PRIOR_SIX['R']))
    initial = tuple(tuple(i for i,s in enumerate(names) if x in PRIOR_SIX[s]) for x in labels)

    @lru_cache(None)
    def moves(h):
        edges = {}
        for x in labels:
            for i in range(1,len(names)):
                try:
                    receipt = atom.atomic(parents,h,x,i)
                except ValueError as exc:
                    assert str(exc) in ('leaf', 'non-leaf', 'same union')
                    continue
                atom_verifier.verify_atomic(receipt)
                end = tuple(map(tuple,receipt['after']))
                assert sum(map(len,end))+1 == sum(map(len,h))
                edges[(names[i],x)] = (end,receipt['trigger'],receipt['delta_h'])
        return edges

    def rows(h):
        return tuple(frozenset(x for x in labels if i in h[x]) for i in range(len(names)))

    children = [[j for j,p in enumerate(parents) if p==i] for i in range(len(names))]
    leaves = [i for i,cs in enumerate(children) if not cs]

    def predicted(h):
        source = rows(h)
        answers = set()
        for picked in product(*(sorted(source[i]) for i in leaves)):
            state = dict(zip(leaves,(frozenset([x]) for x in picked)))
            for i in reversed(range(1,len(names))):
                if children[i]:
                    state[i]=frozenset.union(*(state[j] for j in children[i]))
            state[0]=source[0]
            answers.add(tuple(state[i] for i in range(len(names))))
        return answers

    def explore(start, preserve=False):
        graph={}
        def visit(h):
            if h in graph:
                return
            allowed = [nxt for nxt,tr,_ in moves(h).values() if not preserve or not tr]
            graph[h] = allowed
            for nxt in allowed:
                visit(nxt)
        visit(start)
        @lru_cache(None)
        def paths(h):
            return sum(paths(nxt) for nxt in graph[h]) if graph[h] else 1
        terminals = {rows(h) for h,nxt in graph.items() if not nxt}
        if not preserve:
            assert terminals==predicted(start)
            # Every reachable state's future terminal set satisfies the theorem.
            @lru_cache(None)
            def ends(h):
                return frozenset().union(*(ends(x) for x in graph[h])) if graph[h] else frozenset([rows(h)])
            assert all(ends(h)==predicted(h) for h in graph)
            for h in graph:
                for (source,label),(nxt,_,_) in moves(h).items():
                    parent = parents[names.index(source)]
                    new_moves = moves(nxt).keys()-moves(h).keys()
                    expected = {(names[parent],label)} if parent!=0 and not any(
                        child in nxt[label] for child in children[parent]) else set()
                    assert new_moves==expected
                    if new_moves:
                        assert all(label not in terminal[parent] for terminal in ends(nxt))
        return terminals,dict(states=len(graph),edges=sum(map(len,graph.values())),
                              maximal_paths=paths(start),terminal_states=len(terminals),
                              terminal_X=sorted({tuple(sorted(s[names.index('X')])) for s in terminals}))

    def compare(initial, cases):
        result={}
        stored=[]
        for row,label in cases:
            start,trigger,delta=moves(initial)[row,label]
            finals,total=explore(start)
            _,restricted=explore(start,True)
            result[f'{row} minus {label}']=dict(trigger=trigger,delta_h=delta,
                                              newly_enabled=sorted(moves(start).keys()-moves(initial).keys()),
                                              unfiltered=total,rank_preserving=restricted)
            stored.append((start,finals))
        result['common_full_terminals']=len(stored[0][1]&stored[1][1])
        result['common_terminal_X']=sorted({tuple(sorted(x[1])) for x in stored[0][1]} &
                                           {tuple(sorted(x[1])) for x in stored[1][1]})
        return result

    old=compare(initial,[('Y',0),('Z',0)])
    post_y=moves(initial)['Y',0][0]
    post_z=moves(initial)['Z',0][0]
    assert moves(post_y)['Z',0][0]==moves(post_z)['Y',0][0]
    assert old['common_full_terminals']==2
    new=compare(initial,[('Y',0),('Y',1)])
    assert new['common_terminal_X']==[]
    # A matched-rank control changes S's prior identically in both arms.
    # It tests label identity, with the event site, height and trigger held fixed.
    variant=dict(PRIOR_SIX,S=frozenset([3]))
    alt=tuple(tuple(i for i,s in enumerate(names) if x in variant[s]) for x in labels)
    assert completions(variant,4)==[tree]
    matched=compare(alt,[('Y',0),('Y',1)])
    for cut in [('Y',0),('Y',1)]:
        s,tr,dh=moves(alt)[cut]
        assert not tr and dh==0 and completions(dict(zip(names,rows(s))),4)==[tree]
    assert matched['common_terminal_X']==[]
    print(json.dumps(dict(sites=names,tree=tree,one_bit_audit=one_bit_audit(),
                          original_site_comparison=old,
                          same_leaf_comparison=new,matched_rank_control=matched),
                     sort_keys=True,indent=2))


if __name__=='__main__':
    main()
