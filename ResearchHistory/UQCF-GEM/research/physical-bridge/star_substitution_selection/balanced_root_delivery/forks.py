"""Match whole tables before the first anchor and locate later stock vacancy guards."""
from collections import Counter,defaultdict
from itertools import combinations
import json
from pinned import certificate, verifier, initial_owners, transfer
from selector import eligible, first_read, representation, legal_losses, positive
from slot import run


def main():
    cohort=certificate()['cases']
    groups=defaultdict(list)
    counts=Counter()
    examples={}
    witnesses=[]
    for i,c in enumerate(cohort):
        spec=c['spec']; tree=verifier.SHAPES[spec['tree']]; q=tuple(spec['q'])
        ch,par,internal=verifier.cached_topology(tree)
        ranks=dict(zip(internal,q))
        if not eligible(ch,par,ranks,c['start']):
            continue
        _,_,prefix=first_read(c['start'],representation(ch,ranks))
        live=initial_owners(c['start'])
        selected=[]
        for k,s in enumerate(c['path'][:len(prefix)+1]):
            if tuple(verifier.profile_check(tree,len(s),s))==q:
                cuts=legal_losses(tree,q,tuple(s))
                choices=positive(cuts,live)
                if len(choices)==1:
                    cut=choices[0]
                    next_edit=prefix[k] if k<len(prefix) else None
                    taken=next_edit==(*cut,False)
                    groups[(spec['tree'],q,tuple(s))].append((i,k,cut,taken))
                    if taken:
                        selected.append((k,*cut))
            if k<len(prefix):
                transfer(live,*prefix[k],par)
        if not selected:
            continue
        calls=run(c)
        for k,j,v in selected:
            matches=[]
            for rec in calls:
                h=rec['start']
                if not k<h<len(prefix) or rec['dst']!=j:
                    continue
                # An ancestor re-acquiring the label with zero original grade is still a legal counterfactual parent.
                w=v
                while w!=rec['root'] and w in par:
                    w=par[w]
                if w!=rec['root'] or any(s[j] >> v & 1 for s in c['path'][k+1:h+1]):
                    continue
                state=c['path'][h][:]
                state[j] |= 1<<v
                try:
                    profile=verifier.profile_check(tree,len(state),state)
                except verifier.InterfaceNotPreserved:
                    continue
                if sum(abs(a-b) for a,b in zip(profile,q))>1:
                    continue
                matches.append([h,rec['root'],rec['src'],rec['dst'],profile])
            if matches:
                counts['selected_losses_with_subsequent_preanchor_vacancy_guard']+=1
                key='admitted_restore'
                record=dict(case=i,loss_index=k,label=j,site=v,later_guard=matches[0],anchor_index=len(prefix))
                witnesses.append(record)
                if key not in examples:
                    examples[key]=record
    for (shape,q,table),rows in groups.items():
        by_cut=defaultdict(list)
        for r in rows:by_cut[r[2]].append(r)
        if len(by_cut)<2:
            continue
        counts['same_table_different_unique_cut_groups']+=1
        flags=set()
        for aa,bb in combinations(by_cut.values(),2):
            for a in aa:
                for b in bb:
                    u,ia,ca,ta=a;v,ib,cb,tb=b
                    tags=['different_unique']
                    if ca[1]!=cb[1]:
                        tags.append('different_sites')
                    if ta and tb:
                        tags.append('both_taken')
                        if ca[1]!=cb[1]:
                            tags.append('different_sites_both_taken')
                    sa,sb=cohort[u]['start'],cohort[v]['start']
                    if [z.bit_count() for z in sa]==[z.bit_count() for z in sb]:
                        tags.append('equal_totals')
                        if ta and tb:
                            tags.append('equal_totals_both_taken')
                    if sa==sb:
                        tags.append('equal_start')
                        if ta and tb:tags.append('equal_start_both_taken')
                    for tag in tags:
                        counts['pairs_'+tag]+=1
                        flags.add(tag)
                        if tag not in examples:
                            examples[tag]=dict(shape=shape,q=q,table=table,visits=[a,b])
        counts.update('groups_'+t for t in flags)
    for tag in ('same_table_different_unique_cut_groups','pairs_both_taken','pairs_equal_start_both_taken'):
        counts.setdefault(tag,0)
    return dict(counts=counts,examples=examples,guard_witnesses=witnesses)


if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True,indent=2))
