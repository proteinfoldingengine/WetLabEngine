"""Exploratory weaker input. No cell link between the three lists."""
from census import (LABELS, packet, permutations, s, product, edge_ids, determinant,
                    target, cycles, census, Counter, summary, lru_cache)


@lru_cache(None)
def lists(e):
    g,h,p=zip(*packet(e))
    G=sorted(set(2*x-1 for x in g))
    H=sorted(set(2*y-1 for y in h))
    P=[q for q in sorted(set(permutations(p))) if s.times(q[0],q[3])==s.times(q[1],q[2])]
    return G,H,P


def weak(omit):
    seq=[lists(e) for e in edge_ids(omit)]
    geom={}
    counts=Counter()
    for g in product(*(item[0] for item in seq)):
        for h in product(*(item[1] for item in seq)):
            counts['signs']+=1
            if min(determinant(g),determinant(h))<0:
                counts['nonPSD']+=1
                continue
            assert min(determinant(g),determinant(h))>0
            for signs in product((1,-1),repeat=2):
                counts['tests']+=1
                t=target(g,h,signs)
                if None not in t:
                    geom.setdefault(t,[]).append((g,h,signs))
    solutions=set()
    for p in product(*(item[2] for item in seq)):
        counts['phaseTables']+=1
        for g,h,signs in geom.get(cycles(p),[]):
            solutions.add((omit,tuple(zip(g,h,p)),signs))
    return counts,solutions


if __name__=='__main__':
    print('Phase permutations after cross-ratio check', [len(lists(e)[2]) for e in range(6)])
    for k in LABELS:
        c,w=weak(k)
        _,strong=census(k)
        assert strong <= w
        print('F',k,sorted(c.items()),'solutions',len(w),'extra',len(w-strong))
        print('Volume products',sorted(Counter(a*b for _,_,(a,b) in w).items()))
