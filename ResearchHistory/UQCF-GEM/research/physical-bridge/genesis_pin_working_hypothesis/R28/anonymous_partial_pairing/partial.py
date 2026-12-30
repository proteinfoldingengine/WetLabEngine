"""F16/Q02-R28-ANONYMOUS-PARTIAL-PAIRING | Python 3.10+ | assertions required."""
from itertools import product, permutations
import json
from paired import R, F, V, endpoints, fit

def project(S,K):
    # Each face admits a set of 4-bit strings, containing both values of
    # the missing role. Extend them freely outside K, then intersect.
    return {s for s in range(16) if all(any(not ((s^t) & K) for t in group) for group in S)}

def direct(S):
    # Choose a local witness per face and read which roles have
    # a single switch value everywhere. Ignore the missing bit explicitly.
    choices=[{s&~(1<<k) for s in group} for k,group in enumerate(S)]
    agree=set()
    for turns in product(*choices):
        pos=neg=0
        for k,t in enumerate(turns):
            pos|=t
            neg|=~t&~(1<<k)&15
        agree.add(15^(pos&neg))
    return {K for K in range(16) if any(K&g==K for g in agree)}

def permute(S,p):
    def move(t): return sum(((t>>i)&1)<<p[i] for i in V)
    W=[None]*4
    for k in V: W[p[k]]={move(s) for s in S[k]}
    return W,move

def run():
    opts={r:list(endpoints(r)) for r in R}
    subsets={tuple(e for e in f if m>>e&1) for f in F for m in range(64)}
    good={r:{es for es in subsets if fit(opts[r],es)[1]} for r in R}
    records=[]
    for m in range(64):
        passed=[{r for r in R if tuple(e for e in f if m>>e&1) in good[r]} for f in F]
        sets=set()
        by_orientation=[]
        for a,b in product(range(2),repeat=2):
            S=[{s for u,v,s in group if (u,v)==(a,b)} for group in passed]
            assert all(all((s^(1<<k)) in group for s in group) for k,group in enumerate(S))
            results=[project(S,K) for K in range(16)]
            ok={K for K in range(16) if results[K]}
            assert ok==direct(S)
            by_orientation.append([sum(1<<s for s in group) for group in S])
            sets|=ok
            if a==b==0:
                for p in permutations(V):
                    W,move=permute(S,p)
                    for K in range(16):
                        assert {move(s) for s in results[K]}==project(W,move(K))
        assert 0 in sets
        assert (15 in sets)==bool(set.intersection(*passed))
        minimal=[k for k in range(16) if k not in sets and all((k^(1<<i)) in sets for i in V if k>>i&1)]
        triples=[len(set.intersection(*(passed[h] for h in V if h!=k))) for k in V]
        records.append(dict(mask=m,possible=sorted(sets),minimal=minimal,triples=triples,local=by_orientation))
    for r in records:
        for e in range(6):
            assert set(records[r['mask']|1<<e]['possible'])<=set(r['possible'])
    return records

if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,separators=(',',':')))
