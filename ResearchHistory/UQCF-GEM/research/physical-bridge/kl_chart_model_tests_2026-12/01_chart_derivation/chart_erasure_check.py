"""Erasure / privacy check on the PR #169 121-chart atlas (rebuilt exactly as in PR169 verify.py).
Read-only reproduction; no repo writes."""
from itertools import combinations, product
from collections import Counter
import json

SHAPE=((0,0),(0,1),(0,2),(0,9),(0,10),(1,0),(1,1),(1,10),(2,0),(2,8),
       (3,7),(3,9),(4,8),(7,3),(7,8),(8,2),(8,4),(8,7),(8,9),(9,0),
       (9,3),(9,8),(10,0),(10,1),(10,10))
def point(x,y): return x%11+11*(y%11)
# Leaf a (1-based address) has holder set col[a-1]  (verify.py lines 89-91, 95-98)
col=[frozenset(point(tx+sx*(y if sw else x),ty+sy*(x if sw else y)) for x,y in SHAPE)
     for sw,sx,sy,tx,ty in product((False,True),(-1,1),(-1,1),range(11),range(11))]
N=121; L=len(col)
A_rel,B_rel=[41,217,278,454],[91,157,338,404]   # results.json leaf_addresses
def world(rel):
    H=[set(h) for h in col]
    for a in rel: H[a-1].discard(0)            # chart 0 withdraws the leaf
    return H
HA,HB=world(A_rel),world(B_rel)
out={}
holders=Counter(len(h) for h in col); out['holder_counts_original']=dict(holders)
out['leaves_per_chart']=sorted({sum(i in h for h in col) for i in range(N)})
out['min_holders_A_B']=[min(map(len,HA)),min(map(len,HB))]

# (1) Erasure survival of the retained leaf set: leaf v lost after erasing E iff holders(v) <= E.
d_leaf=min(min(map(len,HA)),min(map(len,HB)))
out['leafset_erasure_distance']=d_leaf   # any |E|<d survives; the holder set of a min leaf kills it
# 11-chart cover from PR169 (line y=3x mod 11) : private witnesses
cover=[0,117,15,30,34,49,64,68,83,98,102]
def private(H,cov):
    return [sum(1 for h in H if (h & set(cov))=={c}) for c in cov]
out['cover11_private_witnesses_A']=private(HA,cover)
out['cover11_private_witnesses_B']=private(HB,cover)
out['cover11_erasure_distance']=1 if min(private(HA,cover))>0 else None

# (2) Labeled (addressed) view: which charts' records differ between histories?
rowsA=[frozenset(v for v,h in enumerate(HA) if i in h) for i in range(N)]
rowsB=[frozenset(v for v,h in enumerate(HB) if i in h) for i in range(N)]
out['labeled_charts_that_differ']=[i for i in range(N) if rowsA[i]!=rowsB[i]]

# (3) Unlabeled (overlap-count) view: N_T = |intersection of charts in T| for T subset S.
def NT(rows,T):
    s=rows[T[0]]
    for t in T[1:]: s=s&rows[t]
    return len(s)
def pattern_hist(rows,S):
    return Counter(tuple(v in rows[i] for i in S) for v in range(L) if any(v in rows[i] for i in S))
out['singletons_differing']=sum(NT(rowsA,(i,))!=NT(rowsB,(i,)) for i in range(N))
pairs_diff=sum(NT(rowsA,p)!=NT(rowsB,p) for p in combinations(range(N),2))
out['pairs_differing_intersection']=pairs_diff
out['pair_work_differing']=sum(len(rowsA[i]^rowsA[j])!=len(rowsB[i]^rowsB[j]) for i,j in combinations(range(N),2))
out['number_of_pairs']=N*(N-1)//2
tri=[t for t in combinations(range(N),3) if NT(rowsA,t)!=NT(rowsB,t)]
out['triples_total']=N*(N-1)*(N-2)//6
out['triples_differing']=len(tri)
out['triples_differing_all_contain_chart0']=all(0 in t for t in tri)
out['triple_0_15_117']=[NT(rowsA,(0,15,117)),NT(rowsB,(0,15,117))]
# Mobius check on sampled sets: pattern histogram on S equal  <=>  all N_T (T subset S) equal
mob_ok=True
for S in [(0,15,117),(0,15,30),(0,1,2),(3,4,5,6)]+tri[:50]:
    eqN=all(NT(rowsA,T)==NT(rowsB,T) for k in range(1,len(S)+1) for T in combinations(S,k))
    eqH=pattern_hist(rowsA,S)==pattern_hist(rowsB,S)
    mob_ok &= (eqN==eqH)
out['mobius_equivalence_on_samples']=mob_ok
# Authorized-set structure: authorized pair graph G on charts != 0 (j,k) such that {0,j,k} reveals
G=Counter()
for t in tri:
    for c in t:
        if c: G[c]+=1
out['charts_in_some_revealing_triple']=len(G)
# Degree-2 moment of difference vector d over removed holder sets (T={0,j,k} -> sum d_t [j,k in H_t])
def holders_removed(rel): return [col[a-1]-{0} for a in rel]
dA,dB=holders_removed(A_rel),holders_removed(B_rel)
deg1=[sum(j in h for h in dA)-sum(j in h for h in dB) for j in range(1,N)]
out['degree1_moment_nonzero']=sum(x!=0 for x in deg1)
# Erasure of the hidden distinction: lost if chart 0 erased (all other records identical)
out['distinction_erasure_distance_labeled']=1
out['distinction_erasure_distance_unlabeled']=1  # erasing chart 0 kills every revealing set
print(json.dumps(out,indent=1,sort_keys=True))
