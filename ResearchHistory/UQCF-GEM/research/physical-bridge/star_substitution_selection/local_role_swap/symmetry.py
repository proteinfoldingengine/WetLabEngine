"""Compare unchanged stock invocations related by a symmetry of the complete initial table."""
import hashlib
import json
import sys
from collections import Counter,defaultdict
from itertools import combinations
from pathlib import Path
from archive_test import cases,producer,verifier
from reader import token_replay

source=Path(sys.argv[1]).resolve()
location=source.parents[1]/'foundational-closure-verification'
data=(location/'lineage.py').read_bytes()
assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()=='e95e3e978779164dd91f09b80e3389247e6320c2'
sys.path.insert(0,str(location))
from lineage import Carrier,Pruning

def moves_and_priors(path,parents,n):
    grade=[[int(bool(mask>>v&1)) for v in range(n)] for mask in path[0]]
    rows=[]
    for k,(s,t) in enumerate(zip(path,path[1:])):
        j,=[i for i,(a,b) in enumerate(zip(s,t)) if a!=b]
        v=(s[j]^t[j]).bit_length()-1
        if s[j]>t[j]:
            p=parents[v]
            rows.append((k,j,v,grade[j][v],tuple(line[p] for line in grade)))
            grade[j][p]+=grade[j][v]
            grade[j][v]=0
    return rows

def originals(path,idx,j,v,ch,parents):
    origins,trace=token_replay(path[:idx+2],parents)
    src=trace[idx]
    dst=trace[idx+1]
    p=parents[v]
    addresses={0:()}
    for a in sorted(ch):
        for slot,b in enumerate(ch[a]):
            addresses[b]=addresses[a]+(slot,)
    def keys(mask):
        return tuple(addresses[i] for i in sorted(ch) if mask>>i&1)
    fine=Carrier('original-custody-label-'+str(j),keys(path[idx][j]))
    coarse=Carrier(fine.genesis,keys(path[idx+1][j]))
    vals=Counter(addresses[o] for (label,_),o in zip(origins,src) if label==j)
    actual=Counter(addresses[o] for (label,_),o in zip(origins,dst) if label==j)
    answer=Pruning(fine,coarse).aggregate([vals[a] for a in fine.keys])
    assert answer==tuple(actual[a] for a in coarse.keys)
    return [vals[addresses[v]],vals[addresses[p]],actual[addresses[p]]]

def main():
    cnt=Counter()
    example={}
    for num,case in enumerate(cases()):
        path=case['path']
        s=case['spec']
        tree=verifier.SHAPES[s['tree']]
        ch,par,internal=verifier.cached_topology(tree)
        n=len(ch)
        def block(v):
            return [v]+[u for c in ch[v] for u in block(c)]
        def shape(v):
            return tuple(shape(c) for c in ch[v])
        rows=moves_and_priors(path,par,n)
        index=defaultdict(list)
        for k,j,v,z,p in rows:
            index[tuple(path[k]),j,v].append((k,z,p))
        profile=dict(zip(internal,s['q']))
        for cs in ch.values():
            for a,b in combinations(cs,2):
                if shape(a)!=shape(b):
                    continue
                left,right=block(a),block(b)
                if any(profile.get(l)!=profile.get(r) for l,r in zip(left,right)):
                    continue
                lo=sum(1<<v for v in left)
                hi=sum(1<<v for v in right)
                d=b-a
                def perm(z):
                    return (z&~(lo|hi))|((z&lo)<<d)|((z&hi)>>d)
                if [perm(z) for z in path[0]]!=path[0]:
                    continue
                cnt['eligible_case_symmetries']+=1
                physical=list(range(n))
                for l,r in zip(left,right):
                    physical[l],physical[r]=r,l
                memo={z:perm(z) for row in path for z in row}
                flipped=[tuple(memo[z] for z in row) for row in path]
                # Stock ordered encoding of both preparations and trees is identical by the symmetry.
                for i,j,v,z,pr in rows:
                    site=physical[v]
                    for k,source_grade,prior in index.get((flipped[i],j,site),()):
                        cnt['matched_visits_same_table_and_loss']+=1
                        if source_grade==z:
                            continue
                        cnt['mismatched_sent_grade']+=1
                        tags=['different_sent_grade']
                        if prior[j]==pr[j]:
                            cnt['equal_label_prior']+=1
                            tags.append('equal_label_prior')
                            if prior==pr:
                                cnt['equal_full_prior']+=1
                                tags.append('equal_full_prior')
                            if len(path)-k==len(flipped)-i and all(tuple(u)==w for u,w in zip(path[k:],flipped[i:])):
                                cnt['equal_label_prior_and_complete_suffix']+=1
                                tags.append('equal_label_prior_and_suffix')
                        for tag in tags:
                            if tag in example:
                                continue
                            stock=producer.normalize(case['start'],tree,s['k'],s['q'])
                            assert stock==path
                            mirror=[list(row) for row in flipped]
                            verifier.path_check(tree,s['k'],s['q'],mirror,case['start'],[perm(z) for z in path[-1]])
                            results=[originals(seq,m,j,site,ch,par) for seq,m in ((path,k),(mirror,i))]
                            assert results==[[source_grade,prior[j],source_grade+prior[j]],[z,pr[j],z+pr[j]]]
                            example[tag]=dict(case=num,swapped_children=[a,b],frames=[k,i],label=j,site=site,
                                receiver=par[site],table=path[k],source_prior_parent_prior_parent_after=results,
                                parent_full_priors=[prior,pr])
    return dict(counts=cnt,examples=example)

if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
