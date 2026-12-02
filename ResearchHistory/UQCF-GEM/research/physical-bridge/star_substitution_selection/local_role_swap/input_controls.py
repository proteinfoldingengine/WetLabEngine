"""Find a shared actual cut with equal receiver prior across one-cell preparations."""
import json
import sys
from collections import Counter,defaultdict
from pathlib import Path
from archive_test import verifier
from symmetry import moves_and_priors,originals
from slot import run
other=Path(sys.argv[3]) if len(sys.argv)>3 else Path(__file__).resolve().parent.parent/'equal_rank_record'
sys.path.insert(0,str(other))
from census import certified,prepared

def analyze(domain):
    runs=defaultdict(list)
    counts=Counter()
    examples={}
    for n,shape,q,path,error in domain:
        assert error is None
        tree=verifier.SHAPES[shape]
        ch,parents,_=verifier.cached_topology(tree)
        event_index=defaultdict(list)
        for idx,j,u,z,pr in moves_and_priors(path,parents,len(ch)):
            event_index[(tuple(path[idx]),j,u)].append((idx,z,pr))
        key=(shape,q,len(path[0]))
        runs[(key,tuple(path[0]))].append((n,path,event_index))
    for (key,start),list_a in runs.items():
        shape,q,k=key
        tree=verifier.SHAPES[shape]
        ch,parents,_=verifier.cached_topology(tree)
        for role,mask in enumerate(start):
            for site in ch:
                if not mask>>site&1:
                    continue
                quiet=list(start)
                quiet[role]^=1<<site
                for a,pa,aa in list_a:
                    for b,pb,bb in runs.get((key,tuple(quiet)),()):
                        counts['distinct_input_pairs']+=1
                        tags_seen=set()
                        for state,j,u in aa.keys()&bb.keys():
                            if j==role:
                                continue
                            for i,za,pra in aa[(state,j,u)]:
                                for h,zb,prb in bb[(state,j,u)]:
                                    counts['matched_other_label_losses']+=1
                                    if za==zb:
                                        continue
                                    p=parents[u]
                                    tags=['unequal_sent']
                                    if pra[j]==prb[j]:
                                        tags.append('equal_label_prior')
                                        if pra==prb:
                                            tags.append('equal_full_prior')
                                            if site not in (p,u):
                                                tags.append('initial_cell_remote')
                                                if pa[i:]==pb[h:]:
                                                    tags.append('remote_and_identical_suffix')
                                    counts.update('edits_'+tag for tag in tags)
                                    tags_seen.update(tags)
                                    for tag in tags:
                                        score=(a,b,i,h)
                                        if tag in examples and score>=examples[tag][0]:
                                            continue
                                        values=[originals(pp,index,j,u,ch,parents) for pp,index in ((pa,i),(pb,h))]
                                        assert values==[[za,pra[j],za+pra[j]],[zb,prb[j],zb+prb[j]]]
                                        records=[]
                                        for pp,index in ((pa,i),(pb,h)):
                                            spec=dict(tree=shape,k=k,q=q)
                                            case=dict(start=pp[0],spec=spec,path=pp)
                                            instance=next((r for r in run(case) if r['overlap']<=index<r['end']),None)
                                            records.append(instance if instance else 'child root trim')
                                            verifier.path_check(tree,k,list(q),pp,pp[0],verifier.model(tree,q,k)[2])
                                        examples[tag]=(score,dict(cases=[a,b],indices=[i,h],marked_input=(role,site),
                                                source=u,parent=p,label=j,common_table=state,
                                                source_parent_before_after=values,full_parent_priors=[pra,prb],
                                                identical_suffix=pa[i:]==pb[h:],primitives=records,
                                                common_endpoint=pa[-1]==pb[-1]))
                        counts.update('pairs_'+tag for tag in tags_seen)
    return dict(counts=counts,examples={k:v[1] for k,v in examples.items()})

if __name__=='__main__':
    print(json.dumps(dict(campaign=analyze(certified()),prepared=analyze(prepared())),indent=2,sort_keys=True))
