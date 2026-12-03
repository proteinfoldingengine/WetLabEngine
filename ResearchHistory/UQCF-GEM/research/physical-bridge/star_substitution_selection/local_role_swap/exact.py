"""Shortest primitive paths with the case-3297 exterior fixed."""
import json
from collections import defaultdict,deque
from archive_test import cases, meet, verifier

def mask_at(state,v):
    return sum(1<<j for j,z in enumerate(state) if z>>v&1)

def solve(start,end,allowed,external,limit,initial,tree,q,full,idx):
    def admitted(row):
        root,l,r=row
        if not l or not r or (l|r)&~root or root&~allowed:
            return False
        return bool(root&external)+bool(l&r)<=limit

    def adjacent(row):
        for k in range(3):
            for j in range(9):
                bit=1<<j
                if allowed&bit:
                    nxt=list(row)
                    nxt[k]^=bit
                    if admitted(nxt):
                        yield tuple(nxt), (j,12+k,bool(nxt[k]&bit))
    def submasks(m):
        sub=m
        while sub:
            yield sub
            sub=(sub-1)&m
    # Enumerate every locally admissible nested table, independently of BFS reachability.
    domain=sum(1 for root in submasks(allowed) for l in submasks(root) for r in submasks(root)
               if admitted((root,l,r)))
    assert admitted(start) and admitted(end) and domain>=2
    assert len(set(submasks(allowed)))==(1<<allowed.bit_count())-1
    neighbors=list(adjacent(start))
    dist={start:0}
    prev=defaultdict(list)
    queue=deque([start])
    while queue:
        current=queue.popleft()
        d=dist[current]
        if end in dist and d>=dist[end]:
            break
        for nxt,op in adjacent(current):
            if nxt not in dist:
                dist[nxt]=d+1
                queue.append(nxt)
            if dist[nxt]==d+1:
                prev[nxt].append((current,op))

    def words(row):
        if row==start:
            yield []
        for last,op in prev[row]:
            for prefix in words(last):
                yield prefix+[op]
    routes=list(words(end)) if end in dist else []
    ranks=verifier.profile_check(tree,9,initial)
    peak_set=set()
    orig_support=set()
    for word in routes:
        path=[initial[:]]
        for j,v,add in word:
            table=path[-1][:]
            assert bool(table[j]>>v&1)!=add
            table[j]^=1<<v
            path.append(table)
        assert path[-1]==full[-1]
        verifier.path_check(tree,9,q,full[:idx]+path,full[0],full[-1])
        peak_set.add(max(sum(abs(a-b) for a,b in zip(verifier.profile_check(tree,9,s),ranks)) for s in path))
        orig_support.add(tuple(meet(full[:idx]+path)))
    return dict(admissible_tables=domain,distance=dist.get(end),shortest_paths=len(routes),
                reachable_if_disconnected=len(dist) if not routes else None,
                admissible_first_edits=sorted(op for _,op in neighbors),
                first_edits_on_shortest=sorted({tuple(w[0]) for w in routes}),
                first_losses_on_shortest=sorted({next(s for s in w if not s[-1]) for w in routes}),
                distinct_terminal_original_supports=sorted(orig_support),local_peaks=sorted(peak_set),
                example=routes[0] if routes else None)

def main():
    c=cases()[3297]
    full=c['path']
    idx=79
    start,end=full[idx],full[-1]
    spec=c['spec']
    tree=verifier.SHAPES[spec['tree']]
    ch,_,_=verifier.topology(tree)
    assert ch[12]==[13,14] and ch[0]==[1,8,12]
    exterior=mask_at(start,1)|mask_at(start,8)
    assert not mask_at(start,1)&mask_at(start,8)
    palette=mask_at(start,0)
    exact=palette&~exterior
    base=mask_at(start,12)
    get=lambda raw: tuple(mask_at(raw,v) for v in (12,13,14))
    modes={'exact_full':(palette,0),'exact_no_spare':(base,0),'unit_full':(palette,1),'unit_no_spare':(base,1)}
    return dict(exact_eligible_labels=[j for j in range(9) if exact>>j&1],
                routes={name:solve(get(start),get(end),labels,exterior,peak,start,tree,spec['q'],full,idx)
                        for name,(labels,peak) in modes.items()})

if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
