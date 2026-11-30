"""Independently enumerate the fixed-leaf exact-cover graph, then bind the example to v16.43."""
from collections import Counter, deque
from itertools import combinations, combinations_with_replacement, product
import json

from single_source_relay import artifact, decode, minima, verifier


def neighbors(rows, frozen, k):
    for site in range(frozen,len(rows)):
        for label in range(k):
            new = rows[site] ^ (1<<label)
            if new:
                yield rows[:site]+(new,)+rows[site+1:]


def components(m,k,q,pinned,rank):
    singles=tuple(1<<i for i in range(q))
    starts=[pinned+tail for tail in product(singles,repeat=m-len(pinned))
            if set(pinned+tail)==set(singles)]
    pending=set(starts)
    sizes=[]
    while pending:
        start=min(pending)
        seen={start}
        queue=deque([start])
        while queue:
            for nxt in neighbors(queue.popleft(),len(pinned),k):
                if nxt not in seen and rank(nxt)==q:
                    seen.add(nxt)
                    queue.append(nxt)
        reached=pending & seen
        sizes.append(len(reached))
        pending-=reached
    return sizes


def census():
    from functools import lru_cache
    result={}
    for m,k in ((3,2),(3,3),(4,3),(4,4),(5,3)):
        @lru_cache(None)
        def rank(rows):
            return minima(rows,k)[0].bit_count()
        counter=Counter()
        for q in range(1,min(m,k)+1):
            for f in range(m+1):
                for pinned in combinations_with_replacement([1<<x for x in range(q)],f):
                    free=m-f
                    unsecured=q-len(set(pinned))
                    if free<unsecured:
                        continue
                    sizes=components(m,k,q,pinned,rank)
                    n=sum(sizes)
                    pairs=n*(n-1)//2
                    if k==q and free==unsecured:
                        assert all(s==1 for s in sizes)
                        counter['disconnected_pairs']+=pairs
                    else:
                        assert sizes==[n]
                        counter['connected_pairs']+=pairs
                    counter['contexts']+=1
        result[str((m,k))]=dict(counter)
    return result


def shortest(start,end,allowed,k,ranks):
    seen={start:None}
    queue=deque([start])
    while queue:
        state=queue.popleft()
        if state==end:
            path=[]
            while state is not None:
                path.append(state)
                state=seen[state]
            return path[::-1]
        for nxt in neighbors(state,0,k):
            if nxt in seen or any(nxt[i]!=state[i] for i in range(len(state)) if i not in allowed):
                continue
            if minima(nxt,k)[0].bit_count() in ranks:
                seen[nxt]=state
                queue.append(nxt)
    return None


def example():
    start=(1,4,2,1)
    end=(1,2,4,1)
    entry,=[e for e in artifact() if (e['m'],e['k'])==(4,3)]
    graph=entry['graph']
    indexed={decode(s,4):i for i,s in enumerate(graph['states'])}
    idx=indexed[start]
    ids=entry['normalizations'][idx]['path']
    assert verifier.path_valid(ids,idx,indexed[end],graph,3,0)
    route=[decode(graph['states'][i],4) for i in ids]
    stock_changed=[i for i in (0,3) if any(s[i]!=start[i] for s in route)]
    first=sorted(n for n in neighbors(start,0,3) if minima(n,3)[0].bit_count()==3)
    assert len(first)==4 and {i for n in first for i in range(4) if n[i]!=start[i]}=={0,3}
    symmetric=[r for r in product(range(1,8),repeat=4)
               if r[0]==r[3] and minima(r,3)[0].bit_count()==3]
    assert len(symmetric)==6 and all(all(n not in symmetric for n in neighbors(r,0,3)) for r in symmetric)
    options={}
    for tag,sites,k,ranks in [('either',{0,1,2,3},3,{3}),('first',{0,1,2},3,{3}),
                              ('last',{1,2,3},3,{3}),('neither',{1,2},3,{3}),
                              ('extra_label',{1,2},4,{3}),('one_unit_tolerance',{1,2},3,{2,3,4})]:
        path=shortest(start,end,sites,k,ranks)
        options[tag]=None if path is None else len(path)-1
    assert options['neither'] is None and all(options[t] for t in options if t!='neither')
    return dict(record=idx,stock_edits=len(ids)-1,stock_changed_common_sites=stock_changed,
                eligible_first_states=first,symmetric_states=len(symmetric),shortest_edits=options)


if __name__=='__main__':
    print(json.dumps(dict(census=census(),example=example()),indent=2,sort_keys=True))
