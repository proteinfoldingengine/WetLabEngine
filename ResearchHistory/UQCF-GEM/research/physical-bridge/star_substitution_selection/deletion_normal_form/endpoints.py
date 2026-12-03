"""Independent small-state terminal sets and complete frozen-campaign comparisons."""
from collections import Counter
from functools import lru_cache
import json
from model import certificate, verifier, producer, leaf_minimum, rank, successors, move


def small(name,tree):
    ch,par,_=verifier.cached_topology(tree)
    qexample={}
    counts=Counter()
    @lru_cache(None)
    def terminals(state,q):
        ns=successors(tree,state,q)
        if not ns:
            return frozenset((state,))
        return frozenset().union(*(terminals(t,q) for t in ns.values()))
    def enumerate_rows(part):
        if len(part)==len(ch):
            yield tuple(sum(1<<v for v,row in enumerate(part) if row>>j&1) for j in range(3))
            return
        site=len(part)
        for row in range(1,8):
            if row & ~part[par[site]]:
                continue
            if not ch[site] and row.bit_count()!=1:
                continue
            yield from enumerate_rows(part+[row])
    for state in enumerate_rows([7]):
        counts['tables']+=1
        bottom=leaf_minimum(tree,state)
        q=rank(tree,state)
        assert terminals(state,None)=={bottom}
        end=terminals(state,q)
        if rank(tree,bottom)==q:
            counts['profiles_match']+=1
            assert end=={bottom}
        else:
            counts['profiles_differ']+=1
            assert bottom not in end
            if len(end)>1:
                counts['multiple_exact_rank_terminals']+=1
                if not qexample:
                    qexample=dict(entry=state,ranks=q,leaf_minimum=bottom,
                                  minimum_rank=rank(tree,bottom),exact_rank_terminals=sorted(end))
    return dict(shape=name,counts=counts,rank_obstruction_example=qexample)


def archive():
    counts=Counter()
    examples={}
    for index,case in enumerate(certificate()['cases']):
        counts['cases']+=1
        s=case['spec']; tree=verifier.SHAPES[s['tree']]; start=tuple(case['start'])
        try:
            bottom=leaf_minimum(tree,start)
        except ValueError:
            continue
        counts['singleton_leaves']+=1
        if rank(tree,bottom)!=tuple(s['q']):
            counts['rank_mismatch']+=1
            continue
        counts['rank_compatible']+=1
        stock=case['path']
        assert producer.normalize(list(start),tree,len(start),s['q'])==stock
        terminal=tuple(stock[-1])==bottom
        deletes=all(not move(a,b)[2] for a,b in zip(stock,stock[1:]))
        reducible=start!=bottom
        counts['entry_has_redundancy']+=reducible
        counts['stock_final_is_minimum']+=terminal
        counts['stock_agrees_via_deletions_only']+=terminal and deletes
        counts['stock_nontrivial_agrees_via_deletions_only']+=reducible and terminal and deletes
        counts['stock_nontrivial_only_deletions_stops_early']+=len(stock)>1 and deletes and not terminal
        counts['stock_changes_table_already_minimal']+=not reducible and len(stock)>1
        counts['stock_halt_with_minimum_still_proper_subset']+=bool(len(stock)==1 and reducible)
        tag=None
        if reducible and terminal and deletes:
            tag='nontrivial_stock_agreement'
        if len(stock)==1 and reducible:
            tag='stopped_at_reducible_table'
        if not reducible and len(stock)>1:
            tag='stock_continues_from_minimal'
        if tag and tag not in examples:
            examples[tag]=dict(case=index,spec=s,start=start,leaf_minimum=bottom,stock_final=stock[-1],
                               first_edit=move(stock[0],stock[1]) if len(stock)>1 else None,edits=len(stock)-1)
    return dict(counts=counts,examples=examples)


if __name__=='__main__':
    print(json.dumps(dict(small=[small('balanced',(verifier.B,verifier.B)),small('A',verifier.A)],
                          archive=archive()),indent=2,sort_keys=True))
