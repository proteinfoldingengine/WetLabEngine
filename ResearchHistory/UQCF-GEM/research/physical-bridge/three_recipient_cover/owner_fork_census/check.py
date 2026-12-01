"""Audit same-run fibers of two observations against original indexed path bytes."""
from collections import Counter, defaultdict
import gzip
import hashlib
import json
from pathlib import Path
import sys


def analyze(raw):
    assert hashlib.sha256(raw).hexdigest() == 'f2de35e7f7fea13621c332cae71dbdc69da63cf8dd806827601fa90b07145a25'
    domains = []
    first = longest = None
    for entry in json.loads(gzip.decompress(raw))['entries']:
        m,k = entry['m'],entry['k']
        states = entry['graph']['states']
        count = Counter()
        for sid, record in enumerate(entry['normalizations']):
            path = record['path']
            if path is None:
                count['null'] += 1
                continue
            assert path[0] == sid == record['state']
            count['runs'] += 1
            count['visits'] += len(path)
            bare, rich = defaultdict(list), defaultdict(list)
            survivors = tuple(states[sid])
            for t,h in enumerate(path):
                survivors = tuple(a & b for a,b in zip(survivors,states[h]))
                bare[h].append(t)
                rich[h,survivors].append(t)
            def outcome(t):
                return path[t+1] if t+1 < len(path) else None
            for name,classes in [('bare',bare),('owner',rich)]:
                forks=[ts for ts in classes.values() if len({outcome(t) for t in ts})>1]
                count[name+'_fork_classes']+=len(forks)
                count[name+'_fork_runs']+=bool(forks)
                if name=='bare':
                    continue
                for ts in forks:
                    for j,b in enumerate(ts):
                        for a in ts[:j]:
                            if outcome(a)==outcome(b):
                                continue
                            n=1
                            while n<=a and path[a-n]==path[b-n]:
                                n+=1
                            count['suffix_'+str(n)]+=1
                            if first is None or n>longest['common_suffix_states']:
                                owners={(z,v):v for z,mask in enumerate(states[sid]) for v in range(m+1) if mask>>v&1}
                                snapshots=[]
                                for t,h in enumerate(path[:b+1]):
                                    if t:
                                        old,new=states[path[t-1]],states[h]
                                        flips=[(z,v) for z in range(k) for v in range(m+1) if (old[z]^new[z])>>v&1]
                                        (z,v),=flips
                                        if not new[z]>>v&1 and (z,v) in owners:
                                            owners[z,v]=0
                                    if t in (a,b):
                                        snapshots.append(owners.copy())
                                assert snapshots[0]==snapshots[1]
                                witness=dict(m=m,k=k,start=sid,visits=[a,b],table=states[path[a]],
                                             outcomes=[outcome(a),outcome(b)],path=path,
                                             successor_columns=[states[h] if h is not None else None for h in (outcome(a),outcome(b))],
                                             owners=sorted([*key,val] for key,val in owners.items()),
                                             common_suffix_states=n)
                                if first is None:
                                    first=witness
                                longest=witness
        domains.append(dict(m=m,k=k,counts=dict(count)))
    totals=sum((Counter(d['counts']) for d in domains),Counter())
    return dict(domains=domains,totals=totals,first=first,longest=longest)


if __name__=='__main__':
    print(json.dumps(analyze(Path(sys.argv[1]).read_bytes()),indent=2,sort_keys=True))
