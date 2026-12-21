"""Exact state graph on receiver permissions and per-branch label multiplicities."""
from collections import Counter, deque
from itertools import combinations, product

def masks(counts):
    return tuple(sum(1<<j for j,v in enumerate(row) if v) for row in counts)

def square_free(permissions):
    return all((u&v).bit_count()<=1 for u,v in combinations(permissions,2))

def moves(state):
    counts,permissions=state
    for i,j in combinations(range(len(counts)),2):
        common=permissions[i]&permissions[j]
        types=[t for t in range(len(counts[0])) if common>>t&1]
        for x in types:
            for y in types:
                if x==y or not counts[i][x] or not counts[j][y]:continue
                nxt=[list(row) for row in counts]
                nxt[i][x]-=1;nxt[j][y]-=1
                nxt[i][y]+=1;nxt[j][x]+=1
                yield ("exchange",i,j,x,y),(tuple(tuple(row) for row in nxt),permissions)
    for i,row in enumerate(counts):
        for j,val in enumerate(row):
            if val==0 and permissions[i]>>j&1:
                yield ("loss",i,j),(counts,permissions[:i]+(permissions[i]^(1<<j),)+permissions[i+1:])

def enumerate_states(m,k):
    initial=(((1,)*k,)*m,((1<<k)-1,)*m)
    ids={initial:0};queue=deque([initial])
    ends=set();nedges=0
    while queue:
        state=queue.popleft()
        transitions=list(moves(state))
        nedges+=len(transitions)
        if not transitions:ends.add(state)
        for op,dst in transitions:
            if dst not in ids:
                ids[dst]=len(ids);queue.append(dst)
    return ids,ends,nedges

def compositions(total,n):
    if n==1:
        yield (total,);return
    for x in range(total+1):
        for tail in compositions(total-x,n-1):
            yield (x,)+tail

def tables(m,k):
    def visit(rows,remaining):
        if len(rows)==m-1:
            yield rows+(remaining,)
        else:
            for row in compositions(k,k):
                rest=tuple(a-b for a,b in zip(remaining,row))
                if min(rest)>=0:yield from visit(rows+(row,),rest)
    yield from visit((),(m,)*k)

def independent_ends(m,k):
    return {(s,masks(s)) for s in tables(m,k) if square_free(masks(s))}

if __name__=="__main__":
    for m,k in ((2,1),(2,2),(2,3),(2,4),(2,5),(2,6),(3,2),(3,3)):
        ids,ends,e=enumerate_states(m,k)
        assert ends==independent_ends(m,k)
        print(m,k,len(ids),e,len(ends),Counter(tuple(sorted(p.bit_count() for p in s)) for c,s in ends))
