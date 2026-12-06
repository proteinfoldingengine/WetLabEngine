"""Verify rank-one cuts and substitutions in all stored v16.43 star domains."""
from collections import Counter
from itertools import permutations
import gzip
import hashlib
import json
from math import factorial
from pathlib import Path
import sys


def events(path):
    changes=[]
    for a,b in zip(path,path[1:]):
        (z,bit),=[(z,u^v) for z,(u,v) in enumerate(zip(a,b)) if u!=v]
        assert bit.bit_count()==1
        changes.append((z,bit.bit_length()-1,int(bool(b[z]&bit))))
    return changes


def run(raw, stock):
    assert hashlib.sha256(raw).hexdigest()=='f2de35e7f7fea13621c332cae71dbdc69da63cf8dd806827601fa90b07145a25'
    totals=Counter()
    domains=[]
    examples={}
    for e in json.loads(gzip.decompress(raw))['entries']:
        m,k=e['m'],e['k']
        states=e['graph']['states']
        lookup={tuple(st):i for i,st in enumerate(states)}
        full=(1<<(m+1))-1
        count=Counter()
        for sid,st in enumerate(states):
            if full not in st:
                continue
            count['rank_one_inputs']+=1
            common=[j for j,col in enumerate(st) if col==full]
            supports=[{z for z,col in enumerate(st) if col>>v&1} for v in range(1,m+1)]
            ntrim=sum(len(s)-1 for s in supports)
            predicted=len(common)==1 and all(len(s)<=2 for s in supports)
            first_word=None
            identical=True
            outcomes=Counter()
            records=[]
            focal=m==k==3 and supports in ([{0,2},{1,2},{2}],[{0,1,2},{0,1,2},{2}])
            for pal in permutations(range(k)):
                idx=lookup[tuple(st[z] for z in pal)]
                rec=e['normalizations'][idx]
                assert rec['q']==1 and rec['path'][0]==idx
                encoded=[states[i] for i in rec['path']]
                if focal:
                    assert stock.normalize(states[idx],m,k,1)==encoded
                word=[(pal[z],v,sgn) for z,v,sgn in events(encoded)]
                opening=word[:ntrim]
                assert all(not x[2] for x in opening)
                survivor=next(z for z in pal if z in common)
                if first_word is None:
                    first_word=opening
                identical &= opening==first_word
                winner=pal[0]
                tail=word[ntrim:]
                expected=[] if survivor==winner else ([(winner,v,1) for v in range(1,m+1)]
                                                      +[(survivor,v,0) for v in range(1,m+1)])
                assert tail==expected and all(full in row for row in encoded)
                assert encoded[-1]==[full]+[1]*(k-1)
                outcomes[winner]+=1
                if focal:
                    records.append(dict(order=pal,index=idx,opening=opening,survivor=survivor,tail=tail))
            assert identical==predicted
            assert set(outcomes.values())=={factorial(k-1)} and len(outcomes)==k
            count['presentation_comparisons']+=factorial(k)
            if predicted:
                count['common_opening_inputs']+=1
                count['common_nonempty_opening_inputs']+=int(ntrim>0)
            if focal:
                examples[str(sid)]=records
        totals.update(count)
        domains.append(dict(m=m,k=k,counts=count))
    return dict(totals=totals,domains=domains,examples=examples)


if __name__=='__main__':
    sys.path.insert(0,sys.argv[1])
    import producer
    print(json.dumps(run(Path(sys.argv[2]).read_bytes(),producer),sort_keys=True,indent=2))
