"""Construct rank-exact irreducible endpoints from static local covers, without executing a reduction."""
from collections import Counter
from functools import lru_cache
from itertools import product
import json
from model import verifier,rank,rows,successors


def minimal(items):
    out=[]
    for mask in sorted(set(items),key=lambda a:(a.bit_count(),a)):
        if all(prior & mask != prior for prior in out):
            out.append(mask)
    return tuple(out)


def study(tree):
    ch,par,internal=verifier.cached_topology(tree)
    n=len(ch)
    root=sum(1<<(n*j) for j in range(3))
    ancestry={0:1}
    for v in range(1,n):
        ancestry[v]=ancestry[par[v]]|(1<<v)
    def encode(t):
        return sum(m<<(n*j) for j,m in enumerate(t))
    def enumerate_tables(part):
        if len(part)==n:
            yield tuple(sum(1<<v for v,m in enumerate(part) if m>>j&1) for j in range(3))
            return
        for m in range(1,8):
            if not m&~part[par[len(part)]]:
                yield from enumerate_tables(part+[m])
    @lru_cache(None)
    def local(v,choices,q):
        opts=[]
        for assignment in product(*choices):
            if len(set(assignment))!=q:
                continue
            needed=0
            for c,j in zip(ch[v],assignment):
                needed |= ancestry[c]<<(n*j)
            opts.append(needed)
        assert opts
        return minimal(opts)
    @lru_cache(None)
    def extremals(t,q):
        nxt=successors(tree,t,q)
        if not nxt:
            return frozenset((encode(t),))
        return frozenset().union(*(extremals(s,q) for s in nxt.values()))
    counts=Counter()
    examples={}
    for t in enumerate_tables([7]):
        q=rank(tree,t)
        current=(root,)
        live=rows(t,ch)
        for node,bound in zip(internal,q):
            opts=local(node,tuple(tuple(sorted(live[c])) for c in ch[node]),bound)
            current=minimal(a|b for a in current for b in opts)
        assert set(current)==extremals(t,q)
        counts['static_endpoint_sets_checked']+=1
        counts['distinct_entry_endpoint_pairs']+=len(current)
        counts['entries_with_multiple_endpoints']+=len(current)>1
        always=encode(t)
        sometimes=0
        for m in current:
            always &=m
            sometimes |=m
        receipt=[]
        for u,p in par.items():
            for j in live[u]:
                counts['nonroot_originals']+=1
                if not (sometimes>>(j*n+u)&1) and always>>(j*n+p)&1:
                    counts['rank_exact_universal_parent_receipts']+=1
                    counts['on_nonunique_endpoint_entries']+=len(current)>1
                    receipt.append([j,u,p])
        if len(current)>1 and receipt and 'multiple_terminals_with_fixed_delivery' not in examples:
            examples['multiple_terminals_with_fixed_delivery']=dict(entry=t,q=q,
                terminals=[[(m>>(j*n))&((1<<n)-1) for j in range(3)] for m in current],
                mandatory_parent_receipts=receipt)
    return dict(counts=counts,examples=examples)


if __name__=='__main__':
    print(json.dumps(dict(A=study(verifier.A),balanced=study((verifier.B,verifier.B))),sort_keys=True,indent=2))
