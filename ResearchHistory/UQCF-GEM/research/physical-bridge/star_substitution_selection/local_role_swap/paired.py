"""All pairs of different single-swap controls, aligned on the unchanged suffix."""
import json
from collections import Counter
from itertools import combinations
from archive_test import cases,meet,owners,swap_intervals,verifier
from local_swap import transpose
from reader import token_replay

def main():
    count=Counter()
    examples={}
    for num,case in enumerate(cases()):
        recs=swap_intervals(case)
        if len(recs)<2:
            continue
        path=case['path']
        tree=verifier.SHAPES[case['spec']['tree']]
        ch,parents,_=verifier.topology(tree)
        variants=[]
        for rec in recs:
            l,h=rec['lo'],rec['hi']
            p=transpose(path[l],ch,rec['root'],rec['x'],rec['y'])
            alt=path[:l]+p+path[h+1:]
            origins,hist=token_replay(alt,parents)
            variants.append((rec,alt,hist,h-(l+len(p)-1)))
        for (a,pa,ha,da),(b,pb,hb,db) in combinations(variants,2):
            start=max(a['hi'],b['hi'])
            assert pa[start-da:]==pb[start-db:]==path[start:]
            count['pairs']+=1
            count['unequal_custody_at_alignment']+=ha[start-da]!=hb[start-db]
            hits=set()
            for i in range(start,len(path)-1):
                src,dst=path[i:i+2]
                j,=[j for j in range(len(src)) if src[j]!=dst[j]]
                if src[j]<dst[j]:
                    continue
                u=(src[j]^dst[j]).bit_length()-1
                v=parents[u]
                ia,ib=i-da,i-db
                def tally(hs,k,m,site):
                    return sum(label==m and own==site for (label,_),own in zip(origins,hs[k]))
                sent=[tally(ha,ia,j,u),tally(hb,ib,j,u)]
                if sent[0]==sent[1]:
                    continue
                prior=[tally(ha,ia,j,v),tally(hb,ib,j,v)]
                after=[tally(ha,ia+1,j,v),tally(hb,ib+1,j,v)]
                assert after==[s+p for s,p in zip(sent,prior)]
                tags=['different_transfer']
                if prior[0]==prior[1]:
                    tags.append('equal_label_prior')
                    if all(tally(ha,ia,m,v)==tally(hb,ib,m,v) for m in range(len(src))):
                        tags.append('equal_whole_prior')
                for tag in tags:
                    hits.add(tag)
                    count['edits_'+tag]+=1
                    if tag not in examples:
                        for k,calculated,pp in ((ia,0,pa),(ib,1,pb)):
                            owned=owners(case['start'],meet(pp[:k+1]),parents)
                            assert sum(m==j and site==u for (m,_),site in owned.items())==sent[calculated]
                            assert sum(m==j and site==v for (m,_),site in owned.items())==prior[calculated]
                        examples[tag]=dict(case=num,swaps=[a,b],common_suffix_from=start,base_cut_at=i,
                            control_indices=[ia,ib],source=u,receiver=v,label=j,originals_sent=sent,prior=prior,
                            posterior=after,table=src)
            for tag in hits:
                count['pairs_'+tag]+=1
    return dict(counts=count,examples=examples)

if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
