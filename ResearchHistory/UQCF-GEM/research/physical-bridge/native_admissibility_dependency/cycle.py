"""Run with Python 3.10+ and assertions enabled."""
from itertools import permutations, product
from collections import Counter
from functools import cache
from hashlib import sha1
from pathlib import Path
import importlib.util
path=Path(__file__).resolve().parents[1]/'kl_leaf_access/stock/atomic.py'
raw=path.read_bytes()
assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='c10ac57f988a439144e21898bd2b33ece0838a9b'
spec=importlib.util.spec_from_file_location('atomic',path)
a=importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)
for n in range(1,5):
    nodes=tuple(range(n))
    arcs=list(permutations(nodes,2))
    subsets=[{i for i in nodes if m>>i&1} for m in range(1,1<<n)]
    polygons=[set(zip(q,q[1:]+q[:1])) for k in range(2,n+1) for q in permutations(nodes,k)]
    safe=robust=0
    for m in range(1<<len(arcs)):
        edges={e for j,e in enumerate(arcs) if m>>j&1}
        survivors=[S-{i for i,j in edges if i in S and j in S} for S in subsets]
        assert all(survivors)==(not any(c<=edges for c in polygons))
        robust+=all(survivors)
        if survivors[-1]:
            safe+=1
            s=[(0,1)]*n
            for i in nodes:
                if i not in survivors[-1]:
                    s=a.atomic((-1,0),s,i,1)['after']
            assert {i for i in nodes if 1 in s[i]}==survivors[-1]
    print(n,'holders, graphs',1<<len(arcs),'safe now',safe,'all subsets',robust,'safe now only',safe-robust)
