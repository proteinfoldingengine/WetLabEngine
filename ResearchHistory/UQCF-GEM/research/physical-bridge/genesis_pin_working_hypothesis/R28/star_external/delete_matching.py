"""Run next to verify.py. Keep original pair identities as comparison sets."""
from verify import N, V, W, pairs, dist, near, require
from collections import Counter
def external():
    result = {}
    for x in W:
        d = dist(x)
        require(len(d)==len(V))
        for p in pairs:
            if x not in p:
                result[x,p] = near(d,p)
    return result

before = external()
for u,v in pairs:
    N[u].remove(v)
    N[v].remove(u)
require(sum(map(len,N.values()))==20736)
after = external()
require(len(before)==18240 and before==after)
print("distance changes after deleting all 96 matching edges",Counter(after[k]-before[k] for k in before))
