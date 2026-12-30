"""Python 3.10+, no external libraries. Run without -O."""
from itertools import combinations
from math import comb


def build(k,t):
    # 0,1,2,3 stand for a,b,c,d. Pair the vertices that can be swapped.
    E, short, layers, n = set(), [], [], 4
    for src,count in [(0,t),(1,t+1)]:
        for _ in range(count):
            short.append((n,n+1))
            for u in (0,1):
                E.update([(src,n+u),(n+u,2+u)])
            n += 2
    for _ in range(k-1):
        layers.append([(n+2*i,n+2*i+1) for i in range(t+1)])
        n += 2*(t+1)
    for u in (0,1):
        chain = [[p[u] for p in layer] for layer in layers] + [[2+u]]
        if u == 1:
            chain.insert(0,[0])
        for left,right in zip(chain,chain[1:]):
            E.update((i,j) for i in left for j in right)
    assert n == 4*t+6+2*(k-1)*(t+1)
    return range(n), E | {(0,2),(1,3)}, E | {(0,3),(1,2)}, E, short, layers


def degrees(V,E):
    return [(sum(j==v for i,j in E),sum(i==v for i,j in E)) for v in V]


def closure(V,E,lost=()):
    adj = [[] for _ in V]
    for i,j in E:
        if i not in lost and j not in lost:
            adj[i].append(j)
    R = set()
    for i in V:
        todo = list(adj[i])
        while todo:
            v = todo.pop()
            if (i,v) not in R:
                R.add((i,v))
                todo.extend(adj[v])
        assert (i,i) not in R
    return R


def paths(V,E,k):
    count = 0
    for src in V:
        x = [int(i==src) for i in V]
        for _ in range(k):
            y = [0]*len(V)
            for i,j in E:
                y[j] += x[i]
            x = y
        count += sum(x[j] for i,j in E if i==src)
    return count


def subsets(k,V,G,H,short,layers):
    perms = []
    for gap in range(k-1):
        p = list(V)
        for i,j in [(2,3)] + short + [q for layer in layers[gap+1:] for q in layer]:
            p[i],p[j] = j,i
        assert all(p[p[i]]==i for i in V)
        perms.append(p)
    perms.append(V)
    rows = [set(x for q in layer for x in q) for layer in layers]
    def key(S):
        if S.isdisjoint((0,1)) or S.isdisjoint((2,3)):
            return -1
        return next(i for i,L in enumerate(rows) if S.isdisjoint(L))
    deg = degrees(V,G)
    assert all(deg[i]==deg[p[i]] for p in perms for i in V)
    bad = [{(i,j) for i in V for j in V if ((i,j) in G)!=((p[i],p[j]) in H)}
           for p in perms]
    total = 0
    for s in range(1,k+1):
        for vertices in combinations(V,s):
            S = set(vertices)
            g = key(S)
            assert key({perms[g][i] for i in S})==g
            assert not any(i in S and j in S for i,j in bad[g])
            total += 1
    assert total==sum(comb(len(V),r) for r in range(1,k+1))
    return total


def run(k,t,exhaustive):
    V,G,H,base,short,layers = build(k,t)
    assert degrees(V,G)==degrees(V,H)
    R = closure(V,G)
    assert R==closure(V,H)==closure(V,base)
    assert base=={(i,j) for i,j in R if not any(
        (i,v) in R and (v,j) in R for v in V)}
    cut = tuple(i for i,j in short[:t])
    counts = [0,0]
    for size in range(1,t+1):
        for D in combinations(V,size):
            target = {(i,j) for i,j in R if i not in D and j not in D}
            for g,E in enumerate((G,H)):
                observed = closure(V,E,D)
                missing = target-observed
                assert observed <= target
                assert missing==({(0,2)} if g and D==cut else set())
                counts[g] += len(missing)
    W = [paths(V,E,k) for E in (G,H)]
    assert W[1]-W[0]==(t+1)**(k-1)
    total = subsets(k,V,G,H,short,layers) if exhaustive else '-'
    print(k,t,len(V),len(G),total,comb(len(V),t),*counts,*W)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    print('k t vertices edges subsets_checked size_t_deletions lost_G lost_H paths_G paths_H')
    for k in range(2,9):
        run(k,2,k<=5)
    run(4,1,True)
    run(3,3,True)
