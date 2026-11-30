"""Recover the directed three-block core from one label's incident triples."""
from collections import Counter, defaultdict
from itertools import combinations, product
import json


def incident(rows, anchor):
    return frozenset(tuple(sorted(set(row)-{anchor})) for row in rows
                     if len(row)==3 and anchor in row)


def components(vertices, neighbors):
    remaining=set(vertices)
    parts=[]
    while remaining:
        seed=min(remaining)
        part={seed}
        todo=[seed]
        while todo:
            new=(neighbors[todo.pop()] & remaining)-part
            part.update(new)
            todo.extend(new)
        remaining-=part
        parts.append(frozenset(part))
    return parts


def decode(palette, anchor, edges):
    """Enumerate candidate predecessors as clique components and invert the rest."""
    vertices=set(palette)-{anchor}
    nbr={v:set() for v in vertices}
    for u,v in edges:
        if u==v or u not in nbr or v not in nbr:
            raise ValueError("invalid incident triple")
        nbr[u].add(v)
        nbr[v].add(u)
    found=set()
    parts=components(vertices,nbr)
    for c in parts:
        if not all(nbr[v]==c-{v} for v in c):
            continue
        rest=vertices-c
        if not rest:
            continue
        if all(not nbr[v] for v in rest):
            found.add((frozenset({anchor}),frozenset(rest),c))
        elif all(nbr[v]==rest-{v} for v in rest):
            for b in rest:
                found.add((frozenset({anchor}|(rest-{b})),frozenset({b}),c))
        else:
            u={v for v in rest if nbr[v]==rest-{v}}
            b=rest-u
            if u and len(b)>=2 and all(nbr[v]==u for v in b):
                found.add((frozenset({anchor}|u),frozenset(b),c))
    return found


def independent_link(groups, anchor):
    """Direct evaluation of the original membership predicate on possible triples."""
    owner={v:i for i,g in enumerate(groups) for v in g}
    out=set()
    for u,v in combinations(sorted(set(owner)-{anchor}),2):
        a,b,c=(owner[j] for j in (anchor,u,v))
        if a==b==c or (a==b and c==(a+1)%3) or (a==c and b==(a+1)%3) or (b==c and a==(b+1)%3):
            out.add((u,v))
    return frozenset(out)


def census(k):
    palette=set(range(k))
    fibers=defaultdict(set)
    for tail in product(range(3),repeat=k-1):
        assignment=(0,*tail)
        if len(set(assignment))<3:
            continue
        groups=tuple(frozenset(v for v,g in enumerate(assignment) if g==i) for i in range(3))
        fibers[independent_link(groups,0)].add(groups)
    hist=Counter()
    for edges,actual in fibers.items():
        assert decode(palette,0,edges)==actual
        for a,b,c in actual:
            unique=len(b)>=2 and (len(a)>=2 or len(c)>=2)
            assert len(actual)==(1 if unique else k-1)
        hist[len(actual)]+=1
    return {"partitions":sum(map(len,fibers.values())),"distinct_links":len(fibers),
            "histogram_distinct_links_by_completions":dict(hist)}


if __name__=="__main__":
    print(json.dumps({k:census(k) for k in range(6,10)},indent=2,sort_keys=True))
