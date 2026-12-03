"""All legal one-unit relocations from the archived rank-one initial tables."""
from collections import Counter, defaultdict
from itertools import combinations
import json
from pinned import (certificate, producer, verifier, move, transfer, initial_owners, root_ids, typed_step)


def compare(tree, q, first, second, path, j, a, b):
    ch, par, _ = verifier.cached_topology(tree)
    k = len(first)
    assert [m.bit_count() for m in first] == [m.bit_count() for m in second]
    s = sum(not mask >> v & 1 for mask in first for v in ch[0])
    trace_a, trace_b = [], []
    assert producer.normalize(first,tree,k,q,trace=trace_a) == path
    alt = producer.normalize(second,tree,k,q,trace=trace_b)
    assert alt[s:] == path[s:] and trace_a == trace_b
    assert all(move(x,y)[2] for pp in (path,alt) for x,y in zip(pp[:s],pp[1:s+1]))
    peaks = [verifier.path_check(tree,k,q,p,p[0],path[-1]) for p in (path,alt)]
    oa, ob = initial_owners(first),initial_owners(second)
    common = oa.keys() & ob.keys()
    assert oa.keys()-ob.keys() == {(j,a)} and ob.keys()-oa.keys() == {(j,b)}
    initial = [root_ids(oa), root_ids(ob)]
    assert initial[0] == initial[1]
    lost = set()
    witness = None
    for index in range(s,len(path)-1):
        m,v,add = move(path[index],path[index+1])
        if not add and m == j and v in (a,b) and v not in lost and not lost:
            assert root_ids(oa)==root_ids(ob)
            left = typed_step(path[index],path[index+1],oa,j,ch)
            right = typed_step(path[index],path[index+1],ob,j,ch)
            assert left[0] == right[0] and abs(left[1]-right[1]) == 1
            witness = dict(frame=index, first_loss=v, parent_prior=sorted(root_ids(oa)),
                           parent_before_after=[left,right], before=path[index],after=path[index+1],
                           sent=[left[1]-left[0],right[1]-right[0]])
        transfer(oa,m,v,add,par)
        transfer(ob,m,v,add,par)
        if not add and m==j and v in (a,b):
            lost.add(v)
        assert all(oa[t]==ob[t] for t in common)
        assert oa[j,a] == (0 if a in lost else a) and ob[j,b] == (0 if b in lost else b)
        ra,rb = root_ids(oa),root_ids(ob)
        assert len(ra)-len(rb) == int(a in lost)-int(b in lost)
    return dict(expansion_steps=s, trace_events_equal=len(trace_a), verifier_peaks=peaks, witness=witness,
                released=sorted(lost), net_root_difference=len(root_ids(oa))-len(root_ids(ob)),
                terminal_owners_of_moved_unit=[oa[j,a],ob[j,b]], original_totals=[m.bit_count() for m in first])


def solve():
    cases = certificate()['cases']
    archived = defaultdict(list)
    buckets = defaultdict(dict)
    counts, examples = Counter(), {}
    for i,c in enumerate(cases):
        s=c['spec']
        if s['q'][0] != 1:
            continue
        counts['archive_rank_one_rows'] += 1
        key=(s['tree'],tuple(s['q']),tuple(c['start']))
        archived[key].append(i)
        ch=verifier.cached_topology(verifier.SHAPES[s['tree']])[0]
        immediate=sum(1<<v for v in ch[0])
        family=(s['tree'],tuple(s['q']),tuple(m & ~immediate for m in c['start']),
                tuple(m.bit_count() for m in c['start']))
        buckets[family][tuple(c['start'])]=i
    counts['distinct_archived_starts'] = len(archived)
    counts['distinct_natural_pairs_same_descendants_and_label_totals'] = sum(len(v)*(len(v)-1)//2 for v in buckets.values())
    seen=set()
    for (shape,rank,raw),ids in archived.items():
        tree=verifier.SHAPES[shape]
        q=list(rank)
        ch,_,_=verifier.cached_topology(tree)
        i=ids[0]
        c=cases[i]
        for j,mask in enumerate(raw):
            for a in ch[0]:
                if not mask >> a & 1 or any(mask >> sub & 1 for sub in ch[a]):
                    continue
                for b in ch[0]:
                    if mask >> b & 1:
                        continue
                    start=list(raw)
                    alt=start[:]
                    alt[j]^=(1<<a)|(1<<b)
                    key=(shape,rank,*sorted((raw,tuple(alt))))
                    if key in seen:
                        continue
                    try:
                        alt_q=verifier.profile_check(tree,len(alt),alt)
                    except verifier.InterfaceNotPreserved:
                        continue
                    if alt_q!=q:
                        continue
                    seen.add(key)
                    natural=archived.get((shape,rank,tuple(alt)),[])
                    finding=compare(tree,q,start,alt,c['path'],j,a,b)
                    counts['admissible_distinct_pairs']+=1
                    counts['also_both_archived']+=bool(natural)
                    tags=['all']
                    if finding['witness']:
                        tags.append('first_contrast')
                        if finding['net_root_difference']:
                            tags.append('persistent_grade')
                        else:
                            tags.append('coalesced_grade')
                            # Identity of the differing original remains visible even once grades agree.
                            assert len(finding['released']) == 2
                    else:
                        tags.append('neither_released')
                    if natural:
                        tags += ['archived_'+t for t in tags]
                    for tag in tags:
                        counts[tag]+=1
                        score=(len(c['path']),i,j,a,b)
                        if tag not in examples or score < examples[tag][0]:
                            examples[tag]=(score,dict(archive_cases=ids,other_archive_cases=natural,shape=shape,
                                rank=q,source_label=j,sites=[a,b],start=start,other_start=alt,steps=len(c['path'])-1,**finding))
    for tag in ('admissible_distinct_pairs','also_both_archived','persistent_grade','neither_released','coalesced_grade'):
        counts.setdefault(tag,0)
    return dict(counts=counts,examples={k:v[1] for k,v in examples.items()})


if __name__=='__main__':
    print(json.dumps(solve(),sort_keys=True,indent=2))
