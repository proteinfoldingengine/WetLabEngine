#!/usr/bin/env python3
"""Retrospective conditional selector replay, not native event activation.
Original source: WetLabEngine @ 0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8
v16.43 graph_producer.py Git blob 6c8eca570cda82b64c0d06775672f33977be430a
v16.43 producer.py Git blob ffd513619d182abea2b31bd90c38e12784557bf3
This file independently specializes archived graph.proof_path to packed stars.
Five-leaf/five-view inputs are outside the original v16.43 campaign domain.
"""
import json
from itertools import permutations, combinations
from collections import Counter, defaultdict

def goal(m): return tuple(1 | (1 << (v+1)) for v in range(m))
def owner(z,v): return next(j for j,mask in enumerate(z) if mask & (1<<v))
def cover(z,m):
    return next(k for k in range(1,m+1) if any(
        all(any(z[j]&(1<<v) for j in h) for v in range(1,m+1))
        for h in combinations(range(m),k)))
def path(x,y,m):
    z=list(x);out=[tuple(z)]
    for c in range(1,m+1):
        b=owner(y,c);a=owner(z,c)
        if a==b: continue
        d=next(v for v in range(1,m+1) if owner(z,v)==b)
        for j,v,add in ((a,d,1),(b,c,1),(a,c,0),(b,d,0)):
            if add: z[j]|=1<<v
            else: z[j]&=~(1<<v)
            out.append(tuple(z))
    assert tuple(z)==tuple(y)
    return out

def selector(z,g,c,m):
    h,t=owner(z,c),owner(g,c)
    if h!=t: return frozenset((h,t)), 'loss_child'
    bad=[j for j in range(m) if z[j]!=g[j]]
    if len(bad)==2: return frozenset(bad), 'unique_pair'
    return None, 'ambiguous' if bad else 'terminal'

def renamed(z,p,q,m):
    out=[0]*m
    for j,mask in enumerate(z):
        out[p[j]]=1 | sum(1<<(q[v-1]+1) for v in range(1,m+1) if mask&(1<<v))
    return tuple(out)

def certify_ambiguity(before,after,g,s,c,m):
    bad=[j for j in range(m) if after[j]!=g[j]]
    assert len(bad)==3 and after[s]==g[s] and owner(after,c)==owner(g,c)
    cyc={j:owner(g,next(v for v in range(1,m+1) if after[j]&(1<<v))) for j in bad}
    assert set(cyc)==set(bad) and set(cyc.values())==set(bad)
    p=list(range(m));q=list(range(m))
    for j,k in cyc.items():p[j]=q[j]=k
    assert all(cyc[j]!=j and cyc[cyc[j]]!=j for j in bad)
    assert all(renamed(x,p,q,m)==x for x in (before,after,g))
    assert p[s]==s and q[c-1]+1==c
    assert all({p[x] for x in pair}!=set(pair) for pair in combinations(bad,2))

def run(m):
    stat=Counter();reason=Counter();groups=defaultdict(set);witness=None
    ident=tuple(range(m));g=goal(m)
    for perm in permutations(range(1,m+1)):
        start=tuple(1 | (1<<v) for v in perm)
        trace=path(start,g,m);stat['packed_starts']+=1
        stat['primitive_moves']+=len(trace)-1
        for index,(pre,post) in enumerate(zip(trace,trace[1:])):
            if cover(post,m)<=cover(pre,m):continue
            assert (cover(pre,m),cover(post,m))==(m-1,m)
            changes=[(j,c) for j in range(m) for c in range(1,m+1)
                     if (pre[j]&(1<<c)) != (post[j]&(1<<c))]
            assert len(changes)==1
            s,c=changes[0];assert pre[s]&(1<<c) and not(post[s]&(1<<c))
            stat['strict_rise_losses']+=1
            if index+1==len(trace)-1:
                stat['terminal']+=1;continue
            stat['continuing']+=1
            pair,kind=selector(post,g,c,m);reason[kind]+=1
            groups[(post,g)].add(pair)
            native=frozenset(j for j in range(m) if post[j]!=trace[index+5][j])
            assert len(native)==2
            if pair is None:
                stat['unselected']+=1
                certify_ambiguity(pre,post,g,s,c,m)
                if witness is None:witness={'start':start,'before':pre,'after':post,
                                            'goal':g,'source':s,'lost_child':c}
            else:
                a,b=sorted(pair);new=list(post);new[a],new[b]=new[b],new[a]
                assert sum(v!=w for v,w in zip(new,g))<sum(v!=w for v,w in zip(post,g))
                assert [cover(x,m) for x in path(post,tuple(new),m)]==[m,m-1,m-1,m-1,m]
                stat['match_stock' if pair==native else 'different_stock']+=1
            for permutation in permutations(range(m)):
                for vp,lp in ((permutation,ident),(ident,permutation)):
                    a=renamed(post,vp,lp,m);b=renamed(g,vp,lp,m)
                    chosen,_=selector(a,b,lp[c-1]+1,m)
                    expected=None if pair is None else frozenset(vp[j] for j in pair)
                    assert chosen==expected
                    stat['covariance_checks']+=1
    stat['same_adopted_and_goal_distinct_pairs']=sum(len(x)>1 for x in groups.values())
    return {'m':m,'counts':dict(stat),'reasons':dict(reason),'first_ambiguity':witness,
            'status':'RETROSPECTIVE_SELECTOR_NOT_INHERITED_OR_INDEPENDENTLY_REVIEWED'}

if __name__=='__main__':
    result={str(m):run(m) for m in (3,4,5)}
    assert result['4']['counts']['continuing']==23
    assert result['4']['counts']['match_stock']==19
    assert result['5']['counts']['continuing']==207
    assert result['5']['counts']['unselected']==8
    print(json.dumps(result,indent=2,sort_keys=True))
