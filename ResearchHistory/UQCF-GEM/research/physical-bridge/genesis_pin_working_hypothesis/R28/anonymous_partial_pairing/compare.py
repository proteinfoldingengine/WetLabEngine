"""Independent cross-check via the signed #769 representative sets, standard library."""
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
from collections import Counter

if not __debug__:
    raise RuntimeError("assertions required")
raw=Path("KEYS769.json").read_bytes()
assert sha256(raw).hexdigest()=="1d53f20bdb5e42535b1a1f368118003ab6b3abde63f92b8789ceb65adec2d741"
keys=json.loads(raw)["keys"]
records=json.loads(Path("partial.json").read_text())
V=range(4)
assert [r["mask"] for r in records]==list(range(64))
assert all(set(keys[1<<i])==set(keys[0]) for i in range(6))
assert set(keys[0])=={f"{x:02b}:{s}" for x in V for s in range(16)}
faces=(56,38,21,11)  # 123,023,013,012 in edge bit order 01,02,03,12,13,23
total=0
counts=Counter()
for m,r in enumerate(records):
    # Other faces have at most one edge in common, hence impose no condition.
    local=[set(keys[m&f]) for f in faces]
    assert set.intersection(*local)==set(keys[m])
    assert [len(set.intersection(*(local[h] for h in V if h!=k))) for k in V]==r['triples']
    expected=[]
    for x in V:
        expected.append([sum(1<<s for s in range(16) if f"{x:02b}:{s}" in group)
                         for group in local])
    assert expected==r['local']
    yes=[]
    for K in range(16):
        # Remove ignored switch bits directly in the original representative keys.
        projection=[{(key[:2], int(key[3:]) & K) for key in group} for group in local]
        if set.intersection(*projection):
            yes.append(K)
    assert yes==r['possible']
    minimal=[k for k in range(16) if k not in yes and
             all(h in yes for h in range(16) if h!=k and h&k==h)]
    assert minimal==r['minimal']
    total+=len(yes)
    cost=8-max(k.bit_count() for k in yes)
    counts[cost]+=1
    if minimal:
        print('mask',m,'minimal incompatible role sets',minimal,'paired cost with fixed axes',cost)
assert total==855 and counts=={4:45,5:13,6:1,7:4,8:1}
print("Feasible",total,"infeasible",1024-total,"fixed-axes costs",sorted(counts.items()))
