"""Test actual stock path segments against the unique unrestricted deletion endpoint."""
from collections import Counter
from functools import lru_cache
from pathlib import Path
import json
from model import certificate,verifier,rank,leaf_minimum,move,initial_owners,transfer,deps

@lru_cache(maxsize=160000)
def classify(tree,t,q):
    ch=verifier.cached_topology(tree)[0]
    for v,kids in ch.items():
        if not kids and sum((m>>v)&1 for m in t)!=1:
            return None
    if rank(tree,t)!=q:
        return None
    bottom=leaf_minimum(tree,t)
    if rank(tree,bottom)!=q or t==bottom:
        return None
    return bottom

def main():
    hits=json.loads((deps/'balanced_root_delivery'/'forks.json').read_text())['guard_witnesses']
    guards={(h['case'],h['loss_index']) for h in hits}
    counts=Counter()
    examples={}
    for n,c in enumerate(certificate()['cases']):
        s=c['spec'];tree=verifier.SHAPES[s['tree']];q=tuple(s['q'])
        par=verifier.cached_topology(tree)[1]
        path=c['path']
        live=initial_owners(path[0])
        positive=[]
        for pre,post in zip(path,path[1:]):
            j,v,add=move(pre,post)
            atoms=sum(l==j and site==v for (l,_),site in live.items()) if not add else 0
            positive.append(atoms)
            transfer(live,j,v,add,par)
        flags=set()
        for i,table in enumerate(path):
            bottom=classify(tree,tuple(table),q)
            if bottom is None:
                continue
            counts['eligible_frame_visits']+=1
            flags.add('eligible')
            distance=sum((a^b).bit_count() for a,b in zip(table,bottom))
            h=i+distance
            if (n,i) in guards:
                counts['eligible_starts_on_previous_guard_cut']+=1
            if h>=len(path) or tuple(path[h])!=bottom:
                continue
            assert all(not move(a,b)[2] for a,b in zip(path[i:h],path[i+1:h+1]))
            tags=['completed']
            if h==len(path)-1:
                tags.append('ends_at_stock_return')
            if sum(positive[i:h]):
                tags.append('carries_original')
                if h==len(path)-1:
                    tags.append('carries_original_at_return')
            if any((n,k) in guards for k in range(i,h)):
                tags.append('contains_previous_native_guard_cut')
            for tag in tags:
                counts[tag+'_windows']+=1
                flags.add(tag)
                score=(distance,n,i)
                if tag not in examples or score<examples[tag][0]:
                    examples[tag]=(score,dict(case=n,frames=[i,h],entry=table,endpoint=bottom,
                        edits=[move(a,b) for a,b in zip(path[i:h],path[i+1:h+1])],
                        amounts=positive[i:h],remaining=len(path)-1-h))
        counts.update('cases_'+t for t in flags)
    for t in ('contains_previous_native_guard_cut_windows','carries_original_at_return_windows'):
        counts.setdefault(t,0)
    return dict(counts=counts,examples={k:v[1] for k,v in examples.items()})

if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True,indent=2))
