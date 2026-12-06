"""Replay the same-endpoint witness in the original worker; compare all physical tables."""
import gzip
import json
import sys
from pathlib import Path

sys.path.insert(0,sys.argv[1])
import producer
d=json.loads(gzip.decompress(Path(sys.argv[2]).read_bytes()))
e=next(e for e in d['entries'] if e['m']==e['k']==3)
states=e['graph']['states']
paths=[]
for sid,leaves in [(114,(1,2,3)),(214,(1,3,2))]:
    rec=e['normalizations'][sid]
    path=producer.normalize(states[sid],3,3,rec['q'])
    assert path==[states[i] for i in rec['path']]
    paths.append([[1+sum(1<<w for v,w in enumerate(leaves,1) if mask>>v&1)
                   for mask in state] for state in path])
a,b=paths
assert a[:6]==b[:6] and a[6]!=b[6] and a[-1]==b[-1]
assert a[6][0]^a[5][0]==1<<2 and b[6][0]^b[5][0]==1<<3
print(json.dumps({'common':a[:6], 'next':[a[6],b[6]],'endpoint':a[-1]},indent=2))
