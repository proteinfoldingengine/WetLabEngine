"""Classical control. Check the delayed-deletion theorem for four leaves."""
from collections import Counter
from itertools import product, permutations

if not __debug__:
    raise RuntimeError("Run without -O")
D = 4
ALL = (1 << D)-1
BITS = [1 << i for i in range(D)]
SIZE = int.bit_count

def kind(a,b):
    return SIZE(a), SIZE(b), SIZE(a & b)

def acyclic(rule):
    edges = {(a,b) for a,b,_ in rule}
    while edges:
        src = {a for a,b in edges}
        rem = {(a,b) for a,b in edges if b in src}
        if rem == edges:
            return False
        edges = rem
    return True

def delay_test(rule):
    # Diagonal orbits are removed by the caller.
    m = max((a for a,b,c in rule if c < a), default=0)
    active = [(a,b,c) for a,b,c in rule if max(a,b) <= m]
    s, t = [a for a,b,c in active], [b for a,b,c in active]
    safe = not active or max(s) < min(t) or max(t) < min(s)
    return safe, m, active

def witness(rule, m, active):
    # Construct and replay a real failing sequence. Preserve bit 1 until the end.
    e = next(p for p in product(active, repeat=2) if p[0][1] >= p[1][0])
    f = next(p for p in product(active, repeat=2) if p[0][1] <= p[1][0])
    word = e + f
    first = (1 << word[0][0])-1
    a = first
    masks = range(1, ALL+1, 2)
    pairs = []
    for k, edge in enumerate(word):
        b = next(b for b in masks if kind(a,b)==edge)
        pairs.append((a,b))
        size = word[(k+1)%4][0]
        a = next(z for z in masks if SIZE(z)==size and (not (z & ~b) or not (b & ~z)))
    # An involution exchanges first and last and fixes bit 1.
    perm = next(p for p in permutations(BITS) if p[0]==1
                and sum(p[i] for i in range(D) if a & BITS[i])==first
                and sum(p[i] for i in range(D) if first & BITS[i])==a)
    def rename(v):
        return sum(perm[i] for i in range(D) if v & BITS[i])
    pairs += [(rename(a),rename(b)) for a,b in pairs]
    n = len(pairs)
    initial = [next(z for z in masks if SIZE(z)==m and not ((a|pairs[i-1][1]) & ~z))
               for i,(a,b) in enumerate(pairs)]
    # All leaf-free helpers (meaning free of leaf 1) may remain idle.
    state = initial + list(range(2, ALL+1, 2))
    pending = set()
    def read(i,j,x):
        assert i != j and state[i] & state[j] & x and kind(state[i],state[j]) in rule
        pending.add((i,x))
    def commit(i,x):
        pending.remove((i,x))
        assert state[i] & x
        state[i] ^= x
    for i, a in enumerate(initial):
        for x in BITS[1:]:
            if a & x:
                j = next(j for j in range(n,len(state)) if state[j] & x and kind(a,state[j]) in rule)
                read(i,j,x)
    # Schedule the reads. A smaller desired row must be read later.
    todo = set(range(n))
    while todo:
        i = next(i for i in sorted(todo) if all(not ((d & ~x) and j in todo)
                 for d,x,j in [(pairs[i-1][1],pairs[i][0],(i-1)%n),
                               (pairs[(i+1)%n][0],pairs[i][1],(i+1)%n)]))
        j = (i+1)%n
        for h, wanted in zip((i,j), pairs[i]):
            for x in BITS[1:]:
                if (state[h] & ~wanted) & x:
                    commit(h,x)
            assert state[h] == wanted
        read(i,j,1)
        todo.remove(i)
    for i in range(n):
        commit(i,1)
    assert all(not z & 1 for z in state)

def main():
    # Ordered holder types modulo all relabelings of the 3 nonfocus leaves.
    types = sorted({kind(a,b) for a,b in product(range(1,ALL+1,2),repeat=2)})
    rest = [r for r in types if r[0]!=r[1] or r[0]!=r[2]]
    assert len(types)==20 and len(rest)==16
    total = Counter()
    for mask in range(1<<len(rest)):
        rule = [r for i,r in enumerate(rest) if mask >> i & 1]
        safe, m, active = delay_test(rule)
        snap = acyclic(rule)
        assert not safe or snap
        total[snap,safe] += 1
        if not safe:
            witness(rule, m, active)
    print("leaves=4 rule bits=20 includes 4 identical-type bits")
    print("unsafe by duplicate rows", 2**len(types)-2**len(rest))
    print("remaining", sum(total.values()), "delayed loss traces replayed", total[False,False]+total[True,False])
    print("unsafe on snapshot among remaining",total[False,False])
    print("snapshot safe, delayed unsafe",total[True,False])
    print("safe on both by proof", total[True,True])
    assert delay_test([e for e in rest if e[2]==e[0]])[0]
    assert not delay_test([e for e in rest if e[2]==e[1]])[0]

if __name__=="__main__":
    main()
