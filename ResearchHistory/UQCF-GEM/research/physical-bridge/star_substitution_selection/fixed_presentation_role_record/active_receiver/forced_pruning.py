"""Enumerate target-free deletion graphs and replay the positive stem through v16.52."""
from collections import Counter
from functools import lru_cache
from itertools import permutations, product
import json

from descendant_delivery import ARMS, EXACT, presentation, producer, verifier
from recursive_p1_packet import SOURCE
from importlib.util import module_from_spec, spec_from_file_location
from hashlib import sha1


def atomic_module():
    path=SOURCE.parent/'v16.26-consistency-increment-law/engine.py'
    raw=path.read_bytes()
    assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='c10ac57f988a439144e21898bd2b33ece0838a9b'
    spec=spec_from_file_location('atomic26',path)
    engine=module_from_spec(spec)
    spec.loader.exec_module(engine)
    return engine


ATOM=atomic_module()


def legal_successors(parents,state):
    views=[tuple(v for v in range(len(parents)) if mask & (1<<v)) for mask in state]
    for z,view in enumerate(views):
        for v in view:
            if not v:
                continue
            try:
                rec=ATOM.atomic(parents,views,z,v)
            except ValueError:
                continue
            yield z,v,tuple(sum(1<<j for j in row) for row in rec['after'])


def all_graphs():
    counts=Counter()
    for _,p in ATOM.shapes(4):
        if len(p)==1:
            continue
        leaves=[v for v in range(1,len(p)) if v not in p[1:]]
        full=(1<<len(p))-1
        allowed=[sum(1<<v for v in row) for row in ATOM.legal(p)]
        @lru_cache(None)
        def ends(state):
            succ=list(legal_successors(p,state))
            if not succ:
                return {state},1
            sinks=set()
            paths=0
            for _,_,s in succ:
                sub,n=ends(s)
                sinks.update(sub)
                paths+=n
            return sinks,paths
        for k in range(1,4):
            for state in product(allowed,repeat=k):
                union=0
                for mask in state:
                    union|=mask
                if union!=full:
                    continue
                pools=[tuple(z for z,mask in enumerate(state) if mask & (1<<v)) for v in leaves]
                sinks,paths=ends(state)
                predicted=set()
                for assignment in product(*pools):
                    state_min=[1]*k
                    for v,z in zip(leaves,assignment):
                        while v:
                            state_min[z]|=1<<v
                            v=p[v]
                    predicted.add(tuple(state_min))
                assert predicted==sinks
                counts['inputs']+=1
                counts['multiple_sinks']+=int(len(sinks)>1)
                if all(len(pool)==1 for pool in pools):
                    counts['singleton_leaf_inputs']+=1
                    terminal,=sinks
                    events={(z,v) for z,row in enumerate(state) for v in range(1,len(p))
                            if (row & ~terminal[z]) & (1<<v)}
                    @lru_cache(None)
                    def extensions(remaining):
                        if not remaining:
                            return 1
                        return sum(extensions(remaining-{(z,v)}) for z,v in remaining
                                   if all(j!=z or p[w]!=v for j,w in remaining))
                    assert extensions(frozenset(events))==paths
                    counts['positive_length_unique_path']+=int(bool(events) and paths==1)
                    extensions.cache_clear()
        ends.cache_clear()
    return dict(counts)


def entry_cuts():
    result={}
    for name,leaves in ARMS.items():
        roles=tuple(range(4))
        tree,names,state=presentation('ABC',False,False,roles,leaves)
        children,parents,_=verifier.topology(tree)
        p=tuple(parents.get(v,-1) for v in children)
        cuts=[(names[v],roles[z]) for z,v,_ in legal_successors(p,state)]
        result[name]=cuts
        expected={'A_only':{('A',1)},'B_only':{('B',2)},
                  'left_birth':{('A1',0),('A1',1)},'right_birth':{('A2',0),('A2',1)}}
        assert set(cuts)==expected[name]
    return result


def make_stem(depth,order,flips,roles):
    def spine(i):
        if i+1==depth:
            branches=[((),['tip']),((),['side'+str(i)])]
        else:
            branches=[spine(i+1),((),['side'+str(i)])]
        if flips[i]:
            branches.reverse()
        return tuple(t for t,n in branches),['A'+str(i)]+sum((n for t,n in branches),[])
    parts={'A':spine(0),'B':((),['B']),'C':((),['C'])}
    tree=tuple(parts[n][0] for n in order)
    names=['R']+sum((parts[n][1] for n in order),[])
    def held(n):
        if n=='R':return (0,1,2)
        if n.startswith('A'):return (0,1)
        return (2,) if n=='C' else (0,)
    start=[sum(1<<i for i,n in enumerate(names) if z in held(n)) for z in roles]
    return tree,names,start


def stem(depth):
    counts=Counter()
    witness=None
    for order,flips,roles in product(permutations('ABC'),product((False,True),repeat=depth),permutations(range(3))):
        tree,names,start=make_stem(depth,order,flips,roles)
        ch,par,_=verifier.topology(tree)
        ranks=verifier.profile_check(tree,3,start)
        _,_,end=verifier.model(tree,ranks,3)
        trace=[]
        path=producer.normalize(start,tree,3,ranks,trace=trace)
        verifier.path_check(tree,3,ranks,path,start,end)
        assert trace[0]['kind']=='anchor' and roles[trace[0]['label']]==0
        ledger=[[1<<i if row & (1<<i) else 0 for i in ch] for row in start]
        receipts=[]
        for i,(before,after) in enumerate(zip(path,path[1:]),1):
            z,=[z for z in range(3) if before[z]!=after[z]]
            bit=before[z]^after[z]
            site=bit.bit_length()-1
            if after[z]&bit:
                assert not ledger[z][site]
            else:
                packet=ledger[z][site]
                ledger[z][par[site]] |= packet
                ledger[z][site]=0
                if packet:
                    receipts.append((names[site],names[par[site]],roles[z],
                                     sorted(names[v] for v in ch if packet&(1<<v)),i))
            if len(receipts)==depth:
                break
        expected=[('A'+str(i),'A'+str(i-1) if i else 'R',1,
                   sorted('A'+str(j) for j in range(i,depth))) for i in reversed(range(depth))]
        assert [rec[:-1] for rec in receipts]==expected
        counts['presentations']+=1
        counts['first_primitive_was_gain']+=int(sum(w.bit_count() for w in path[1])>sum(w.bit_count() for w in start))
        if witness is None:
            parents=tuple(par.get(i,-1) for i in ch)
            cur=tuple(start)
            chain=[]
            grade=None
            while True:
                possible=list(legal_successors(parents,cur))
                if not possible:
                    break
                (z,v,nxt),=possible
                fine=[j for j in ch if cur[z]&(1<<j)]
                coarse=[j for j in ch if nxt[z]&(1<<j)]
                if grade is None:
                    grade=[int(j!=0) for j in fine]
                n=grade[fine.index(v)]
                grade=EXACT.push_between(parents,fine,coarse,grade)
                chain.append((names[v],roles[z],int(n)))
                cur=nxt
            assert chain==[(a,z,len(origins)) for a,b,z,origins in expected]
            assert grade==(depth,)
            witness=dict(deletion_only=chain,worker_receipts=receipts,
                         normalized_endpoint_matches_pruning_sink=list(cur)==end)
    return dict(depth=depth,counts=dict(counts),witness=witness)


if __name__=='__main__':
    print(json.dumps(dict(graphs=all_graphs(),entry_cuts=entry_cuts(),
                          stems=[stem(m) for m in range(1,6)]),sort_keys=True,indent=2))
