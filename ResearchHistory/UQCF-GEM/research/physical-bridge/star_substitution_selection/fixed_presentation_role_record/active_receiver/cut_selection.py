"""Erase the source address and measure the legal choices in the v16.52 archive."""
from collections import Counter, defaultdict
from functools import lru_cache
import gzip
import hashlib
import json

from recursive_p1_packet import SOURCE, verifier
import producer


def sites(bits):
    while bits:
        bit=bits & -bits
        yield bit.bit_length()-1
        bits ^= bit


def run():
    raw=(SOURCE/'evidence/science/scientific/CERTIFICATE.json.gz').read_bytes()
    assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='bafc28846f2e1704bafb9e6f8ead15caa6ac89f3'
    doc=json.loads(gzip.decompress(raw))
    buckets=defaultdict(Counter)
    stats=Counter()
    routes={}
    deep_inputs=defaultdict(set)
    for ci,c in enumerate(doc['cases']):
        spec=c['spec']
        tree=verifier.SHAPES[spec['tree']]
        children,parents,internal=verifier.topology(tree)
        path=c['path']
        _,start,goal=verifier.model(tree,spec['q'],spec['k'],spec['permutation'],spec['mode'])
        verifier.path_check(tree,spec['k'],spec['q'],path,start,goal)
        initial=tuple(start)
        sub=[1<<v for v in children]
        for v in sorted(parents,reverse=True):
            sub[parents[v]] |= sub[v]
        children_masks=tuple(sum(1<<w for w in children[v]) for v in children)
        def legal_mask(view):
            return sum(1<<v for v in sites(view & ~1) if not view & children_masks[v])
        leafmask=lru_cache(None)(legal_mask)
        owner=[[1<<v if view & (1<<v) else 0 for v in children] for view in initial]
        removed=[0]*len(initial)
        root_moves=[]
        for i,table in enumerate(path):
            repeated=covered=0
            for view in table:
                repeated |= covered & view
                covered |= view
            candidates=[leafmask(view) & repeated for view in table]
            viable=[mask & original & ~gone for mask,original,gone in zip(candidates,initial,removed)]
            num=sum(mask.bit_count() for mask in candidates)
            positive=sum(mask.bit_count() for mask in viable)
            kind='stop'
            if i+1<len(path):
                after=path[i+1]
                z,=[j for j in range(len(table)) if table[j]!=after[j]]
                bit=table[z]^after[z]
                v=bit.bit_length()-1
                p=parents[v]
                plus=bool(after[z] & bit)
                if p==0:
                    root_moves.append((children[0].index(v),z,1 if plus else -1))
                if plus:
                    assert not owner[z][v]
                    kind='gain'
                else:
                    assert candidates[z]&bit
                    actual=owner[z][v]
                    branch=initial[z]&sub[v]
                    forecast=branch if viable[z]&bit else 0
                    assert forecast==actual
                    kind='positive_loss' if actual else 'empty_loss'
                    stats[kind]+=1
                    sibs=sum(1<<w for w in children[p])
                    local=sum((m&sibs).bit_count() for m in viable)
                    buckets['at_executed_loss_parent'][('0','1','many')[min(local,2)],kind]+=1
                    removed[z]|=bit
                    owner[z][p]|=actual
                    owner[z][v]=0
            for mode,count in (('legal',num),('positive',positive)):
                key=('0','1','many')[min(count,2)],kind
                buckets['all_'+mode][key]+=1
                if i==0:
                    buckets['entry_'+mode][key]+=1
            stats['observations']+=1
        _,rank,width=producer.data(tree,spec['q'])
        key=(len(initial),rank[0],tuple(width[v] for v in children[0]),
             tuple(tuple(j for j,view in enumerate(initial) if view & (1<<v)) for v in children[0]))
        root_moves=tuple(root_moves)
        if key in routes:
            assert routes[key]==root_moves
        routes[key]=root_moves
        deep_inputs[key].add((spec['tree'],initial,tuple(spec['q'])))
        stats['calls']+=1
        leafmask.cache_clear()
    stats['shallow_keys']=len(routes)
    stats['shallow_keys_with_different_deep_inputs']=sum(len(v)>1 for v in deep_inputs.values())
    return dict(stats=dict(stats),choices={label:{n:{k:b[n,k] for k in
                ('gain','empty_loss','positive_loss','stop')} for n in ('0','1','many')}
                for label,b in buckets.items()})


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
