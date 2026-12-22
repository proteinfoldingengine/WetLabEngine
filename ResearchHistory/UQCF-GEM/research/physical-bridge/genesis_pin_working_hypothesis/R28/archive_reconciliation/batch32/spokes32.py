"""Two new controls for the row/column family in A5. Python 3.12, assertions on."""
from functools import cache
from itertools import combinations
import json


def tau(X):
    """Solve the hitting problem on actual supports, preserving duplicated slots."""
    hits = {}
    for i,r in enumerate(X):
        for x in r:
            hits[x] = hits.get(x,0) | (1 << i)
    masks = set(hits.values())
    @cache
    def solve(left):
        if not left:
            return 0
        return 1 + min(solve(left & ~h) for h in masks if h & (left & -left))
    return solve((1 << len(X))-1)


def replay(m, directed):
    # Zero-based rows and columns, duplicate at slot m.
    P = {(i,j) for i in range(m) for j in range(m)}
    ids = [*range(m),0]
    A = [{(i,j) for j in range(m)} for i in ids]
    C = [{(j,i) for j in range(m)} for i in ids]
    X = [r.copy() for r in A]
    assert m >= 6 and tau(X) == tau(C) == m
    target = {(i,x) for i in range(m+1) for x in A[i] ^ C[i]}
    remaining = target.copy()
    edits = peak = 0
    levels = set()
    balanced = set()
    def toggle(i,x,adding):
        nonlocal peak, edits
        assert x in P and adding == (x not in X[i])
        if directed:
            remaining.remove((i,x))
            assert adding == (x in C[i])
        X[i] ^= {x}
        edits += 1
        assert len(X[i]) >= m
        t = tau(X)
        levels.add(t)
        assert m-1 <= t <= m
        o = sum(r == a for r,a in zip(X,A))
        n = sum(r == c for r,c in zip(X,C))
        d = m+1-o-n
        assert t <= max(o,n)+d
        if o == n:
            balanced.add(d)
            assert d >= m-3
        peak = max(peak,d)
    def replace(i,goal):
        for x in sorted(goal-X[i]):
            toggle(i,x,True)
        for x in sorted(X[i]-goal):
            toggle(i,x,False)
        assert X[i] == goal
    def exchange(i,old,new):
        toggle(i,new,True)
        toggle(i,old,False)

    replace(m,C[m])
    if directed:
        # Freeze R0, R1, C0 during interior swaps. Then update the two spokes.
        for i,j in combinations(range(2,m),2):
            toggle(i,(j,i),True)
            toggle(j,(i,j),True)
            toggle(i,(i,j),False)
            toggle(j,(j,i),False)
        for i in range(2,m):
            exchange(i,(i,0),(0,i))
        exchange(2,(2,1),(1,2))
        assert X[2] == C[2]
        replace(1,C[1])
        for i in range(3,m):
            exchange(i,(i,1),(1,i))
    else:
        replace(3,C[3])
        # Fixed rows 0,1 and columns 0,3. Slot 2 will carry the transfer.
        rows, cols = A[0] | A[1], C[0] | C[3]
        moving = [2,*range(4,m)]
        def pack(pool,goals):
            # Disjoint m-sets can move within this pool. If the required
            # label is occupied, move its current owner to a spare first.
            def free():
                used = set().union(*(X[i] for i in moving))
                assert used <= pool and len(used) == m*(m-3)
                return pool-used
            def agreement():
                return sum(len(X[i] & goals[i]) for i in moving)
            assert len(free()) == m
            assert len(set().union(*goals.values())) == m*(m-3)
            for i in moving:
                while goals[i]-X[i]:
                    before = agreement()
                    x = min(goals[i]-X[i])
                    owner = next((j for j in moving if x in X[j]), None)
                    if owner is not None:
                        assert x not in goals[owner]
                        exchange(owner,x,min(free()))
                    assert x in free()
                    exchange(i,min(X[i]-goals[i]),x)
                    assert agreement() > before
            assert all(X[i] == goals[i] for i in moving)
        rect = sorted(P-(rows|cols))
        assert len(rect) == m*(m-4)+4
        goals = {i: set(rect[(i-4)*m:(i-3)*m]) for i in range(4,m)}
        goals[2] = set(sorted(cols-rows)[:m])
        pack(P-rows,goals)
        opposite = set(sorted(rows-cols)[:m])
        assert len(X[2]) == len(opposite) == m
        assert not (X[2] | opposite) & (rows & cols)
        replace(2,opposite)
        pack(P-cols,{i:C[i] for i in moving})
        replace(1,C[1])

    replace(0,C[0])
    assert X == C and levels == {m-1,m} and balanced
    if directed:
        assert not remaining and edits == len(target) == 2*(m*m-1) and peak == m-2
    else:
        assert edits > len(target) and peak == m-3
    return dict(edits=edits, levels=sorted(levels), peak_departures=peak,
                balanced_departures=sorted(balanced))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    print(json.dumps({m:dict(directed=replay(m,True), temporary=replay(m,False))
                      for m in (6,7,8,12)}, indent=2, sort_keys=True))
