"""Compare the universal parent-receipt criterion with all maximal deletion paths."""
from collections import Counter
from functools import lru_cache
from itertools import product
import json
from model import verifier, rank, rows, columns, successors


def study(tree):
    ch,par,_=verifier.cached_topology(tree)
    tips=[v for v in ch if not ch[v]]
    below={v:{v} for v in ch}
    for v in reversed(list(ch)):
        if v in par:
            below[par[v]].update(below[v])

    @lru_cache(None)
    def ends(t,q):
        nxt=successors(tree,t,q)
        if not nxt:
            return frozenset([t])
        return frozenset().union(*(ends(s,q) for s in nxt.values()))

    @lru_cache(None)
    def lift(leaf_values):
        keep=[set() for _ in ch]
        for v,j in zip(tips,leaf_values):
            keep[v]={j}
        for v in reversed(list(ch)):
            if ch[v]:
                keep[v]=set.union(*(keep[c] for c in ch[v]))
        keep[0]={0,1,2}
        return columns(keep,3)

    def tables(maskrows):
        if len(maskrows)==len(ch):
            yield tuple(sum(1<<v for v,m in enumerate(maskrows) if m>>j&1) for j in range(3))
            return
        allowable=maskrows[par[len(maskrows)]]
        for r in range(1,8):
            if not r&~allowable:
                yield from tables(maskrows+[r])

    counts=Counter()
    examples={}
    def verified_parent(endpoints,j,u):
        # Pure pruning moves an original at u to p exactly when u is gone and p remains.
        return all(not end[j]>>u&1 and end[j]>>par[u]&1 for end in endpoints)

    for table in tables([7]):
        live=rows(table,ch)
        domain=ends(table,None)
        expected={lift(ls) for ls in product(*(live[v] for v in tips))}
        assert domain==expected
        exact=ends(table,rank(tree,table))
        counts['tables']+=1
        counts['table_terminal_pairs']+=len(domain)
        counts['multiple_terminals']+=len(domain)>1
        for u,p in par.items():
            for j in live[u]:
                predicted=(not any(j in live[v] for v in tips if v in below[u]) and
                           (p==0 or any(live[v]=={j} for v in tips if v in below[p])))
                observed=verified_parent(domain,j,u)
                assert predicted==observed
                counts['nonroot_originals']+=1
                counts['unconditional_parent_receipts']+=observed
                counts['unconditional_receipts_on_ambiguous_tables']+=observed and len(domain)>1
                observed_exact=verified_parent(exact,j,u)
                if predicted!=observed_exact:
                    tag='structural_receipt_blocked_by_exact_rank' if predicted else 'additional_exact_rank_receipt'
                    counts[tag]+=1
                    if tag not in examples:
                        examples[tag]=dict(entry=table,label=j,source=u,parent=p,target=rank(tree,table),
                               full_terminal_sample=sorted(domain)[:3],exact_terminal_sample=sorted(exact)[:3])
    return dict(counts=counts,examples=examples)


if __name__=='__main__':
    print(json.dumps(dict(balanced=study((verifier.B,verifier.B)),A=study(verifier.A)),sort_keys=True,indent=2))
