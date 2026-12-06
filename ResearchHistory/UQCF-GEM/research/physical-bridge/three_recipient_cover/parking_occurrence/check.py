"""Check stored physical paths, without modifying the stock worker."""
from itertools import permutations
import gzip
import hashlib
import json
from pathlib import Path
import sys

def check(raw):
    assert hashlib.sha256(raw).hexdigest() == 'f2de35e7f7fea13621c332cae71dbdc69da63cf8dd806827601fa90b07145a25'
    results = []
    for e in json.loads(gzip.decompress(raw))['entries']:
        m,k=e['m'],e['k']
        if m not in (2,3) or k!=m+1:
            continue
        graph=e['graph']
        states=graph['states']
        index={tuple(s):i for i,s in enumerate(states)}
        for row in permutations(range(m)):
            if row==tuple(range(m)):
                continue
            cols=[1]*k
            for leaf,label in enumerate(row,1):
                cols[label]|=1<<leaf
            source=next(i for i in range(m) if row[i]!=i)
            a=row[source]
            peer=row.index(source)
            path=e['normalizations'][index[tuple(cols)]]['path']
            parked=cols.copy()
            parked[m]|=1<<(source+1)
            parked[a]^=1<<(source+1)
            pid=index[tuple(parked)]
            assert path[2]==pid and states[path[1]][m]==parked[m]
            quiet=e['normalizations'][pid]['path']
            assert path[-1]==quiet[-1]
            for word in (path,quiet):
                assert all(graph['attained_profiles'][graph['profile_ids'][i]][0]==m for i in word)
                assert all(sum((x^y).bit_count() for x,y in zip(states[i],states[j]))==1 for i,j in zip(word,word[1:]))
            def added(state_id):
                nxt=states[state_id]
                diff=[(j,(u^v).bit_length()-1) for j,(u,v) in enumerate(zip(parked,nxt)) if u!=v and v>u]
                (label,leaf),=diff
                return label,leaf
            assert added(path[3])==(a,peer+1) and added(quiet[1])==(a,source+1)
            assert [z for z in range(m) if parked[z]==1]==[a]
            # Exploratory observation after the registered comparison.
            assert quiet[:5] == [pid, quiet[1], path[0], quiet[1], pid]
            assert quiet[4:] == path[2:]
            results.append(dict(m=m,start=path[0],common=pid,active_next=path[3],quiet_next=quiet[1],
                                label=a,source=source+1,active_peer=peer+1,end=path[-1]))
    assert len(results)==6
    return results

if __name__=='__main__':
    print(json.dumps(check(Path(sys.argv[1]).read_bytes()),indent=2))
