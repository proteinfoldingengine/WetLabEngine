"""Use a common physical naming for every archived three-by-three presentation."""
from itertools import permutations, product, combinations
import gzip
import hashlib
import json
from pathlib import Path
import sys

def edits(states, path, leaves, labels):
    word=[]
    for a,b in zip(path,path[1:]):
        (z,bit),=[(z,u^v) for z,(u,v) in enumerate(zip(states[a],states[b])) if u!=v]
        assert bit.bit_count()==1
        word.append((labels[z],leaves[bit.bit_length()-2],int(bool(states[b][z]&bit))))
    return tuple(word)

def run(raw):
    assert hashlib.sha256(raw).hexdigest()=='f2de35e7f7fea13621c332cae71dbdc69da63cf8dd806827601fa90b07145a25'
    e=next(e for e in json.loads(gzip.decompress(raw))['entries'] if e['m']==e['k']==3)
    states=e['graph']['states']
    lookup={tuple(st):i for i,st in enumerate(states)}
    maps=list(product(permutations(range(1,4)),permutations(range(3))))
    words={}
    for i,(leaves,labels) in enumerate(maps):
        for sid,rec in enumerate(e['normalizations']):
            if rec['path'] is None:
                continue
            def physical(st):
                cols=[1]*3
                for z,mask in enumerate(st):
                    cols[labels[z]]+=sum(1<<w for v,w in enumerate(leaves,1) if mask>>v&1)
                return lookup[tuple(cols)]
            start=physical(states[sid])
            end=physical(states[rec['path'][-1]])
            word=edits(states,rec['path'],leaves,labels)
            words[start,i]=(end,word,sid)
    best={}
    counts={}
    for s in range(len(states)):
        for i,j in combinations(range(len(maps)),2):
            end,a,sa=words[s,i];other,b,sb=words[s,j]
            n=next((t for t,(u,v) in enumerate(zip(a,b)) if u!=v), min(len(a),len(b)))
            if n==len(a)==len(b) or not any(not x[2] for x in a[:n]):
                continue
            x=a[n] if n<len(a) else None
            y=b[n] if n<len(b) else None
            for endpoint in ['any']+(['same'] if end==other else []):
                kinds=['all']
                if x and y:
                    if x[2]!=y[2]: kinds.append('opposite_signs')
                    if x[0]==y[0] and x[2]==y[2]==1 and x[1]!=y[1]: kinds.append('same_label_different_recipient')
                for kind in kinds:
                    k=endpoint+'_'+kind
                    counts[k]=counts.get(k,0)+1
                    if k in best and best[k]['prefix_length']>=n:
                        continue
                    best[k]=dict(prefix_length=n,start=s,physical_columns=states[s],prefix=a[:n],choices=[x,y],
                                  maps=[maps[i],maps[j]],archive_starts=[sa,sb],physical_ends=[end,other])
    return dict(inputs=len(states),presentations=len(maps),pair_counts=counts,longest=best)

if __name__=='__main__':
    print(json.dumps(run(Path(sys.argv[1]).read_bytes()),indent=2,sort_keys=True))
