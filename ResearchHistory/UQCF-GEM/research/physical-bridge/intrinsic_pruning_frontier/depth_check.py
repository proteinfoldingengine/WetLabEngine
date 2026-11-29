"""Recover spine identities from the parent tree and verify all prefix-product edges."""
import itertools
import math


def verify_depth(rows):
    assert [(r["depth"],r["branches"]) for r in rows] == [(d,b) for d in range(1,9) for b in (1,2)]
    for row in rows:
        d,b = row["depth"],row["branches"]
        p = row["parents"]
        assert p[0]==-1 and all(0<=parent<v for v,parent in enumerate(p) if v)
        kids = [[v for v,parent in enumerate(p) if u==parent] for u in range(len(p))]
        assert all(len(ch) in (0,2) for ch in kids)
        spines = []
        for v in kids[0]:
            if not kids[v]:
                continue
            spine=[v]
            while True:
                internal=[u for u in kids[spine[-1]] if kids[u]]
                if not internal:
                    break
                w, = internal
                spine.append(w)
            assert len(spine)==d
            spines.append(spine)
        assert len(spines)==b
        def mask(remaining):
            return 1+sum(1<<v for spine,size in zip(spines,remaining) for v in spine[:size])
        assert row["start_b"]==mask([d]*b) and row["terminals"]==[1]
        assert row["states"]==(d+1)**b and row["path_count"]==math.factorial(b*d)//(math.factorial(d)**b)
        assert row["length"]==b*d
        edges=[]
        for remaining in itertools.product(range(d+1),repeat=b):
            s = mask(remaining)
            for i,size in enumerate(remaining):
                if size:
                    v = spines[i][size-1]
                    edges.append([s,s^(1<<v),v,False,0])
        assert sorted(edges)==row["edges"]
        assert row["initial_one_response"]==([[a[-1],1,False] for a in spines] if d>1 else [])
        if b==1:
            assert row["stepwise"]==[[mask([i]),spines[0][i-1]] for i in range(d,1,-1)]
            assert row["stop"]==dict(rows=mask([1]),available_deletions=[spines[0][0]])
        else:
            assert row["stepwise"] is None and row["stop"] is None
