"""Run the same real suffix after a single local transposition and measure actual cut increments."""
import json
import sys
from collections import Counter
from pathlib import Path
from types import ModuleType
from archive_test import cases,meet,owners,producer,swap_intervals,verifier
from local_swap import transpose
from reader import token_replay
from slot import run

def alternate_module():
    body=Path(producer.__file__).read_text()
    pivot='    pivot=next(n for n,c in enumerate(owner) if c!=owner[i]);cross(i,pivot);cross(j,pivot);cross(i,pivot)'
    assert body.count(pivot)==1
    insertion='''    if use_local():
     revised=transpose(current,nodes,owner[i],flat[i],flat[j])
     for state in revised[1:]:
      current[:]=state;path.append(current[:])
     flat[i],flat[j]=flat[j],flat[i]
    else:
 '''
    module=ModuleType("single_local_swap_control")
    exec(compile(body.replace(pivot,insertion+pivot),'<single_local_swap_control>','exec'),module.__dict__)
    module.transpose=transpose
    return module

def main():
    module=alternate_module()
    counts=Counter()
    examples={}
    for number,c in enumerate(cases()):
        swaps=swap_intervals(c)
        if not swaps:
            continue
        spec=c['spec']
        tree=verifier.SHAPES[spec['tree']]
        children,parents,_=verifier.topology(tree)
        N=len(children)
        path=c['path']
        calls=run(c)
        origins,H=token_replay(path,parents)
        for ord_,s in enumerate(swaps):
            l,h=s['lo'],s['hi']
            idx=-1
            def chosen():
                nonlocal idx
                idx+=1
                return idx==ord_
            module.use_local=chosen
            alt=module.normalize(c['start'],tree,spec['k'],spec['q'])
            local=transpose(path[l],children,s['root'],s['x'],s['y'])
            t=l+len(local)-1
            assert alt==path[:l]+local+path[h+1:] and idx+1==len(swaps)
            counts['rerun_single_swap_controls']+=1
            if meet(path[:h+1])==meet(alt[:t+1]):
                continue
            _,J=token_replay(alt,parents)
            assert H[h]!=J[t] and alt[t:]==path[h:]
            counts['eligible_custody_contrasts']+=1
            types=set()
            for i in range(h,len(path)-1):
                raw,nxt=path[i:i+2]
                j,= [k for k,(a,b) in enumerate(zip(raw,nxt)) if a!=b]
                if raw[j]<nxt[j]:
                    continue
                u=(raw[j]^nxt[j]).bit_length()-1
                p=parents[u]
                b=t+i-h
                def grade(history,k,label,site):
                    return sum(l==label and own==site for (l,_),own in zip(origins,history[k]))
                src=[grade(Z,k,j,u) for Z,k in [(H,i),(J,b)]]
                if src[0]==src[1]:
                    continue
                before=[grade(Z,k,j,p) for Z,k in [(H,i),(J,b)]]
                after=[grade(Z,k+1,j,p) for Z,k in [(H,i),(J,b)]]
                assert after==[a+b_ for a,b_ in zip(before,src)]
                types.add('unequal_transferred_grade')
                counts['all_unequal_transfer_edits']+=1
                if before[0]==before[1]:
                    types.add('equal_prior_for_label')
                    counts['all_equal_label_prior_edits']+=1
                    if all(grade(H,i,m,p)==grade(J,b,m,p) for m in range(len(raw))):
                        types.add('equal_prior_all_labels')
                        counts['all_equal_whole_prior_edits']+=1
                helper=next((z for z in calls if z['overlap']<=i<z['end']),None)
                record=dict(case=number,swap_start=l,swap_end=h,stock_index=i,local_index=b,
                            label=j,source=u,parent=p,source_grade=src,parent_before=before,parent_after=after,
                            helper=helper,table=raw)
                # Always store a witness satisfying the specific condition named.
                tags=['unequal_transfer']
                if before[0]==before[1]:
                    tags.append('equal_label_prior')
                    if all(grade(H,i,m,p)==grade(J,b,m,p) for m in range(len(raw))):
                        tags.append('equal_whole_prior')
                for tag in tags:
                    if tag not in examples:
                        for hist,k,arm in ((path,i,0),(alt,b,1)):
                            own=owners(c['start'],meet(hist[:k+1]),parents)
                            assert sum(role==j and v==u for (role,_),v in own.items())==src[arm]
                            assert sum(role==j and v==p for (role,_),v in own.items())==before[arm]
                        examples[tag]=record
            for tag in types:
                counts['controls_with_'+tag]+=1
            counts['coalesced_by_endpoint']+=H[-1]==J[-1]
    return dict(counts=counts,examples=examples)

if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
