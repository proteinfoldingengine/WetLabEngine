"""Keep leaf allocation fixed, let observed rows be any subset."""
from hierarchy import *
from functools import lru_cache
@lru_cache(None)
def assignments(L,n):
    possible=set()
    for k in range(2,n+2):
        for assignment in it.product(range(k),repeat=len(L)):
            possible.add(frozenset(frozenset(x for x,j in zip(L,assignment) if i==j) for i in range(k)))
    return possible
alltrees={n:list(parents(n)) for n in range(2,6)}
@lru_cache(None)
def ownership(obs,L,n):
    req={row.intersection(L) for row in obs}
    ok=all(not u&v for u,v in it.combinations(req,2))
    assert ok==any(req<=parts for parts in assignments(L,n))
    return ok
def partial(obs):
    H=profiles(obs)
    n=len(H)
    minimal={v for v,h in H.items() if not any(k<h for k in H.values())}
    distinct=len(set(H.values()))==n
    possible=set()
    for q,paths in alltrees[n]:
        if not agrees(obs,q): continue
        L=tuple(sorted(set(H)-set(q)))
        ok=ownership(obs,L,n)
        if distinct: assert ok==(set(L)==minimal)
        if ok: possible.add(q)
    return possible
C=Counter()
example=None
for obs,ps in groups.items():
    valid=partial(obs)
    assert ps<=valid
    if infer(obs) is not None:
        C['unique' if len(valid)==1 else 'multiple']+=1
        if example is None and len(valid)>1:
            example=(sorted(tuple(sorted(s)) for s in obs),sorted(ps),sorted(valid-ps)[:1])
    C['all_unique' if len(valid)==1 else 'all_multiple']+=1
print('partial counts on same pools',dict(C))
print('distinct ambiguous with partial observations',example)
for obs in (R,short):
    cand=partial(obs)
    brute=set()
    for q,paths in alltrees[5]:
        if not agrees(obs,q): continue
        leaves=sorted(set(range(5))-set(q))
        legal={frozenset(i for i in range(5) if i in row) for k in range(1,6)
               for row in it.combinations(range(5),k)
               if q.index(-1) in row and all(paths[i]<=set(row) for i in row)}
        for k in range(2,7):
            for alloc in it.product(range(k),repeat=len(leaves)):
                pool=set()
                for i in range(k):
                    own={l for l,j in zip(leaves,alloc) if i==j}
                    pool.update(s for s in legal if s.intersection(leaves)==own)
                if obs<=pool:
                    brute.add(q)
                    break
            if q in brute: break
    assert cand==brute
    print('rows',len(obs),'partial trees',sorted(cand))
