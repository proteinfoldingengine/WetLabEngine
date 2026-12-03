"""Pinned v16.53 replay and observation of the outer four-child lift."""
from collections import defaultdict
import gzip
from hashlib import sha1
import json
from pathlib import Path
import sys

SOURCE = Path(sys.argv[1]).resolve()
PINS = {
    'producer.py': '0501a1b32c0a660646ff95ecbb8a37a8f2e04b80',
    'verifier.py': '54e23706c170d0bb82c1b78161290145b6b99af7',
    'coverage.py': 'e90576a0285357f62ca2f9d9cac872b2a226e823',
    'cover.py': '7680cbacb22eac984f5377ad0b679e95b4632785',
    'feasibility.py': '9e995e21c9a477034a2fd4be615e28a2551b0bf9',
    'evidence/science/scientific/CERTIFICATE.json.gz': '9dd2e4445bca36dfe59f10fc7b7debd1ee2bc81e',
}
for name, expected in PINS.items():
    raw = (SOURCE / name).read_bytes()
    assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest() == expected, name
sys.path.insert(0, str(SOURCE))
import producer as worker
import verifier


def archive():
    raw = (SOURCE/'evidence/science/scientific/CERTIFICATE.json.gz').read_bytes()
    return json.loads(gzip.decompress(raw))


def edit(a, b):
    j, = (j for j, (u,v) in enumerate(zip(a,b)) if u!=v)
    mask = a[j]^b[j]
    assert mask.bit_count()==1
    return j, mask.bit_length()-1, bool(b[j]&mask)


def holdings(state, v):
    return [j for j,mask in enumerate(state) if mask>>v&1]


def canonical_boundary(tree,q,start):
    ch, _, internal = verifier.topology(tree)
    rank = dict(zip(internal,q))
    state = list(start)
    for c,branch in zip(ch[0],tree):
        region = worker.vertices(ch,c)
        labels = holdings(start,c)
        subq = [rank[v] for v in region if v in rank]
        _,_,end = verifier.model(branch,subq,len(labels))
        area = sum(1<<v for v in region)
        state = [mask & ~area for mask in state]
        for j,local in zip(labels,end):
            for i,v in enumerate(region):
                if local>>i&1:
                    state[j] |= 1<<v
    return state


def observe(tree, q, start):
    result = {}
    previous = sys.getprofile()
    def hook(frame, event, arg):
        if frame.f_code is not worker.lift_root_path.__code__:
            return
        caller = frame.f_back
        if caller.f_code is not worker.normalize_four.__code__ or caller.f_locals['t'] is not tree:
            return
        if event == 'call':
            assert not result
            result['boundary'] = len(caller.f_locals['path'])-1
            result['state'] = tuple(frame.f_locals['state'])
            result['roots'] = tuple(tuple(tuple(sorted(s)) for s in row) for row in frame.f_locals['root_path'])
        elif event == 'return' and arg is not None:
            result['lift_end'] = result['boundary'] + len(arg)-1
    trace = []
    try:
        sys.setprofile(hook)
        path = worker.normalize(start,tree,len(start),q,trace=trace)
    finally:
        sys.setprofile(previous)
    expected = verifier.model(tree,q,len(start))[2]
    result['peak'] = verifier.path_check(tree,len(start),q,path,list(start),expected)
    assert list(result['state']) == path[result['boundary']] == canonical_boundary(tree,q,start)
    result['path'] = path
    result['clear'] = [(t['child'],t['x'],t['y']) for t in trace if t['kind']=='fixed_root_clearance']
    return result


def packets(path, parent):
    """Initial units retain their label and birth address. Gains carry zero."""
    owned = defaultdict(set)
    for j,mask in enumerate(path[0]):
        for v in range(mask.bit_length()):
            if mask>>v&1:
                owned[j,v].add(v)
    transfers = {}
    for n,(a,b) in enumerate(zip(path,path[1:]),1):
        j,v,gain = edit(a,b)
        if gain:
            assert not owned[j,v]
        else:
            payload = owned[j,v]
            transfers[n] = (j,v,tuple(sorted(payload)))
            owned[j,parent[v]].update(payload)
            owned[j,v] = set()
    return transfers, owned
