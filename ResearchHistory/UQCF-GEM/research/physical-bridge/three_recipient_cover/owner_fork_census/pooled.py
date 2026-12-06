"""Pool decisions across all inputs at fixed domain and fixed stock presentation."""
from collections import Counter, defaultdict
import gzip
import hashlib
import json
from pathlib import Path
import sys


def run(raw):
    assert hashlib.sha256(raw).hexdigest()=='f2de35e7f7fea13621c332cae71dbdc69da63cf8dd806827601fa90b07145a25'
    result=[]
    witnesses={}
    for e in json.loads(gzip.decompress(raw))['entries']:
        states=e['graph']['states']
        maps=defaultdict(dict)
        collisions=defaultdict(set)
        within=Counter()
        for sid,rec in enumerate(e['normalizations']):
            path=rec['path']
            if path is None:
                continue
            initial=tuple(states[sid])
            surviving=initial
            groups=defaultdict(list)
            for i,s in enumerate(path):
                surviving=tuple(x&y for x,y in zip(surviving,states[s]))
                dropped=tuple((x^y).bit_count() for x,y in zip(initial,surviving))
                d=sum(dropped)
                out=path[i+1] if i+1<len(path) else -1
                groups[s].append((d,out))
                for name,key in [('H',s),('D',(s,d)),('mass',(s,surviving,dropped)),('owners',(s,sid,surviving))]:
                    previous=maps[name].setdefault(key,(out,sid,i))
                    if previous[0]!=out:
                        collisions[name].add(key)
                        if name not in witnesses:
                            witnesses[name]=dict(m=e['m'],k=e['k'],common=s,columns=states[s],first=previous,
                                                 second=[out,sid,i],second_D=d,second_survivors=surviving,
                                                 second_displaced_by_label=dropped)
            for visits in groups.values():
                if len(set(o for d,o in visits))<2:
                    continue
                for b in range(9):
                    f=defaultdict(set)
                    for d,o in visits:
                        key=d if b==0 else bool(d) if b==1 else d%b
                        f[key].add(o)
                    if any(len(os)>1 for os in f.values()):
                        within[str(b)]+=1
        result.append(dict(m=e['m'],k=e['k'],pooled={n:[len(v),len(collisions[n])] for n,v in maps.items()},
                           within_unresolved_holdings_classes=within))
    return dict(domains=result,witnesses=witnesses)


if __name__=='__main__':
    print(json.dumps(run(Path(sys.argv[1]).read_bytes()),indent=2,sort_keys=True))
