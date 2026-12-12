#!/usr/bin/env python3
"""Independent finite symmetry and all-candidate compensation audit.
Original mathematical interfaces: v16.26 atomic (blob c10ac57f988a439144e21898bd2b33ece0838a9b)
and v16.34 adj (blob 2de7a5016f93ca8b664921e1a7f44486396e18a5),
archive 0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8.
This reimplements their declared semantics; it is not inherited runtime dispatch.
"""
from itertools import product, combinations, permutations
from collections import Counter
import json

P=(-1,0,0,0,1,1); N=6; VIEW_COUNT=3
V=tuple(mask for mask in range(1,1<<N,2)
        if all(i==0 or (mask & (1<<P[i])) for i in range(N) if mask & (1<<i)))
NODE_PERMS=tuple((0,1,a[0],a[1],b[0],b[1])
                 for a in permutations((2,3)) for b in permutations((4,5)))
VIEW_PERMS=tuple(permutations(range(VIEW_COUNT)))

def members(mask):return {i for i in range(N) if mask & (1<<i)}
def covered(z):return set().union(*(members(x) for x in z))==set(range(N))
def tau(z,k):
    U=set().union(*(members(x) for x in z))
    K={i for i in U if i and P[i]==k}
    if not K:return 0
    return next(r for r in range(1,VIEW_COUNT+1)
                if any(K<=set().union(*(members(z[j]) for j in S))
                       for S in combinations(range(VIEW_COUNT),r)))
def q(z):return tuple(tau(z,k) for k in range(N))
def permute(z,vperm,nperm):
    ret=[0]*VIEW_COUNT
    for j,mask in enumerate(z):
        ret[vperm[j]]=sum(1<<nperm[i] for i in members(mask))
    return tuple(ret)
def loss(z,s,c):
    if c==0 or not z[s]&(1<<c):return None
    if any(P[i]==c and z[s]&(1<<i) for i in range(1,N)):return None
    after=list(z);after[s]&=~(1<<c);after=tuple(after)
    if not covered(after) or P[c]!=0:return None
    if (tau(z,0),tau(after,0))!=(1,2):return None
    return after
def choices(z,s,c):
    after=loss(z,s,c)
    if after is None:return None
    K={i for i in range(1,N) if P[i]==0}
    out=[]
    for j in range(VIEW_COUNT):
        if j==s:continue
        missing=K-members(after[j])
        if len(missing)==1:out.append((j,next(iter(missing))))
    return out
def validate_bundle(z,s,c,seq):
    # Existing exact-q single-incidence edges, but NEW precommit schedule/batch.
    states=[z];cur=z
    for j,child in seq:
        nxt=list(cur);nxt[j]|=1<<child;nxt=tuple(nxt)
        assert (sum((a^b).bit_count() for a,b in zip(cur,nxt))==1)
        assert q(nxt)==q(z)
        states.append(nxt);cur=nxt
    end=list(cur);end[s]&=~(1<<c);end=tuple(end)
    assert covered(end) and q(end)==q(z)
    assert sum((a^b).bit_count() for a,b in zip(cur,end))==1
    return states+[end]
def symmetric_swap(z,s,c,opts):
    stabilizer=0;swap=False;witness=None
    for vp in VIEW_PERMS:
        if vp[s]!=s:continue
        for np in NODE_PERMS:
            if np[c]!=c or permute(z,vp,np)!=z:continue
            stabilizer+=1
            moved={(vp[j],np[v]) for j,v in opts}
            if moved==set(opts) and any((vp[j],np[v])!=(j,v) for j,v in opts):
                swap=True;witness=(vp,np)
    return swap,stabilizer,witness

def run():
    counts=Counter();first=None;symbolic=None
    assert len(V)==20
    for z in product(V,repeat=VIEW_COUNT):
        if not covered(z):continue
        for s in range(VIEW_COUNT):
            for c in (1,2,3):
                opts=choices(z,s,c)
                if opts is None:continue
                counts['admitted_rises']+=1
                counts['candidate_'+str(len(opts))]+=1
                if opts:
                    orders=[opts] if len(opts)==1 else [opts,opts[::-1]]
                    for order in orders:
                        validate_bundle(z,s,c,order)
                        counts['distinct_legal_precommit_orders']+=1
                if len(opts)!=2:continue
                swap,stab,wit=symmetric_swap(z,s,c,opts)
                counts['symmetry_exchanges_receivers' if swap else 'no_exchange_symmetry']+=1
                counts['nontrivial_stabilizer' if stab>1 else 'trivial_stabilizer']+=1
                if swap and first is None:
                    first={'before':list(z),'after':list(loss(z,s,c)),
                           'source_view':s,'lost_child':c,
                           'two_single_gain_candidates':[list(x) for x in opts],
                           'stabilizing_view_permutation':list(wit[0]),
                           'stabilizing_node_permutation':list(wit[1]),
                           'both_gain_orders_legal':True}
    assert counts['admitted_rises']==2721
    assert tuple(counts['candidate_'+str(i)] for i in range(3))==(183,1314,1224)
    assert counts['distinct_legal_precommit_orders']==3762
    assert counts['symmetry_exchanges_receivers']==120
    assert counts['no_exchange_symmetry']==1104
    return {'scope':'six_vertex_three_views_root_child_rises_only',
            'inherited_source_blobs':{'v16.26':'c10ac57f988a439144e21898bd2b33ece0838a9b',
            'v16.34':'2de7a5016f93ca8b664921e1a7f44486396e18a5'},
            'counts':dict(counts),'symmetric_witness':first,
            'status':'CONDITIONAL_ALL_CANDIDATE_BATCH_NOT_NATIVE_ACTIVATION_NO_GEMINI'}

if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
