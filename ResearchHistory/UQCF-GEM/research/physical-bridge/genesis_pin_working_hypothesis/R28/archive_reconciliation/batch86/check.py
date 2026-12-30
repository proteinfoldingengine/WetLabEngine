"""Batch 86. Python 3.10+. Run with assertions enabled."""
from itertools import product
assert __debug__
trees=cases=cuts=0
for n in range(2,6):
 for parents in product(*(range(i) for i in range(1,n))):
    trees+=1
    p=(-1,)+parents
    V=set(range(n))
    children=[{x for x in V if p[x]==y} for y in V]
    internal=set(parents)
    def paths(x):
        while x>=0:
            yield x
            x=p[x]
    paths_by_x=[list(paths(x)) for x in range(n)]
    proper=[]
    for bits in product((0,1),repeat=n-1):
        Z={0}|{i for i,b in enumerate(bits,1) if b}
        if Z==V or any(p[x] not in Z for x in Z-{0}): continue
        proper.append((Z,[next(t for t in path if t in Z) for path in paths_by_x]))
    for w in product((-1,0,1),repeat=n):
        cases+=1
        sub=list(w)
        for x in reversed(range(1,n)): sub[p[x]]+=sub[x]
        local=[abs(sum(sub[x] for x,b in zip(ch,bits) if b))
               for ch in children for bits in product((0,1),repeat=len(ch)) if any(bits)]
        scores=[]
        single=set()
        for Z,r in proper:
            cuts+=1
            gain={y:sum(w[x] for x in V-Z if r[x]==y) for y in Z}
            assert all(gain[y]==sum(sub[x] for x in children[y]-Z) for y in Z)
            scores.append(max(map(abs,gain.values())))
            changed={y for y in Z if gain[y]}
            if len(changed)==1: single.update(changed)
            if min(w)>=0:
                assert sum(gain.values())==sum(w[x] for x in V-Z)
        assert min(scores)==min(local)
        if min(local)>0: assert single==internal
        if min(w)>=0: assert min(scores)==min(w[x] for x in V-internal)
print(trees,cases,cuts)
