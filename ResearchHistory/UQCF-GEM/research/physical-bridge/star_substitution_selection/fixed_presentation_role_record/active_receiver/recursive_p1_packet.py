"""Compare true primitive cuts on the trees carried by the v16.52 certificate."""
from collections import Counter, defaultdict
from itertools import combinations
import gzip
import hashlib
import json
from pathlib import Path
import sys

SOURCE = Path(__file__).resolve().parents[5]/'demos/v16.52-recursive-ternary-composition'
sys.path.insert(0,str(SOURCE))
import verifier


def run():
    raw = (SOURCE/'evidence/science/scientific/CERTIFICATE.json.gz').read_bytes()
    assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='bafc28846f2e1704bafb9e6f8ead15caa6ac89f3'
    doc=json.loads(gzip.decompress(raw))
    groups=defaultdict(list)
    for i,c in enumerate(doc['cases']):
        assert c['failure'] is None
        groups[c['spec']['tree'],tuple(c['start'])].append((i,c))
    stats=Counter()
    counts=Counter()
    examples={}
    local_counts=Counter()
    local_examples={}
    for (shape,initial),cases in groups.items():
        tree=verifier.SHAPES[shape]
        children,parents,_=verifier.topology(tree)
        subtrees=[1<<v for v in children]
        for v in sorted(parents,reverse=True):
            subtrees[parents[v]] |= subtrees[v]
        matches=defaultdict(list)
        local=defaultdict(list)
        later={}
        for index,c in cases:
            spec=c['spec']
            _,start,end=verifier.model(tree,spec['q'],spec['k'],spec['permutation'],spec['mode'])
            p=c['path']
            verifier.path_check(tree,spec['k'],spec['q'],p,start,end)
            custody=[[1<<v if mask & (1<<v) else 0 for v in children] for mask in initial]
            losses=[]
            for i,(a,b) in enumerate(zip(p,p[1:]),1):
                role,=[j for j,(u,w) in enumerate(zip(a,b)) if u!=w]
                v=(a[role]^b[role]).bit_length()-1
                if b[role] & 1<<v:
                    assert not custody[role][v]
                    continue
                receiver=parents[v]
                packet=custody[role][v]
                prior=tuple(row[receiver] for row in custody)
                branch=initial[role] & subtrees[v]
                unreceived=branch & ~prior[role]
                own=bool(prior[role] & (1<<receiver))
                assert packet == (unreceived if own else 0)
                if receiver:
                    stats['nonroot_cuts']+=1
                    if not own:
                        stats['nonroot_without_parent_original']+=1
                        if unreceived:
                            stats['wrong_without_parent_marker']+=1
                if receiver==0:
                    assert packet == (initial[role]&subtrees[v]&~prior[role])
                    stats['root_formula_cuts']+=1
                key=(tuple(a),role,v)
                matches[key].append((index,i,packet,prior))
                parent_view=tuple(j for j,mask in enumerate(a) if mask & (1<<receiver))
                source_view=tuple(j for j,mask in enumerate(a) if mask & (1<<v))
                for full_source in (False,True):
                    local[full_source,v,role,parent_view,source_view if full_source else (),prior].append(
                        (index,i,packet))
                losses.append((i,v,role,receiver,prior,packet))
                custody[role][receiver] |= packet
                custody[role][v]=0
                stats['losses']+=1
            stats['paths']+=1
            upcoming={}
            for i,v,role,receiver,prior,packet in reversed(losses):
                later[index,i]=upcoming.get((receiver,role))
                upcoming[v,role]=(i,prior,packet)
        for (full_source,v,role,pview,sview,prior),events in local.items():
            for same_call in (True,False):
                pools=defaultdict(list)
                for event in events:
                    pools[event[0] if same_call else None].append(event)
                label=('both_sites' if full_source else 'parent')+('_one_call' if same_call else '_pooled')
                for candidates in pools.values():
                    local_counts[label,'keys']+=1
                    found=set()
                    for left,right in combinations(candidates,2):
                        if left[2]==right[2]:
                            continue
                        assert parents[v]!=0
                        flags={'different_packet'}
                        if left[2].bit_count()!=right[2].bit_count():
                            flags.add('different_amount')
                        a,b=later[left[:2]],later[right[:2]]
                        if a is not None and b is not None and a[2]!=b[2] and (a[2]^b[2])&(left[2]^right[2]):
                            flags.add('different_onward_packet')
                            if a[1]==b[1]:
                                flags.add('same_grandparent_prior')
                        for flag in flags:
                            tag=label+'_'+flag
                            if tag not in local_examples:
                                local_examples[tag]=dict(shape=shape,initial=initial,source=v,role=role,
                                    parent=parents[v],prior=prior,parent_roles=pview,source_roles=sview,
                                    records=[dict(case=c,loss_frame=i,packet=packet,onward=later[c,i],
                                              spec=doc['cases'][c]['spec']) for c,i,packet in (left,right)])
                        found.update(flags)
                    for flag in found:
                        local_counts[label,flag]+=1
        for (table,role,v),instances in matches.items():
            parent=parents[v]
            for criterion in ('unrestricted','role_amount','all_amounts','all_identities'):
                pools=defaultdict(list)
                for c,i,packet,p in instances:
                    prior={'unrestricted':(), 'role_amount':p[role].bit_count(),
                           'all_amounts':tuple(x.bit_count() for x in p),'all_identities':p}[criterion]
                    pools[prior].append((c,i,packet,p))
                for group in pools.values():
                    counts[criterion,'keys']+=1
                    if len({rec[2] for rec in group})<2:
                        continue
                    counts[criterion,'different_packet']+=1
                    if len({rec[2].bit_count() for rec in group})>1:
                        counts[criterion,'different_amount']+=1
                    if any(len({q[2] for q in group if q[0]==c})>1 for c in {q[0] for q in group}):
                        counts[criterion,'within_one_call']+=1
                    if parent==0:
                        counts[criterion,'at_root']+=1
                    if criterion not in examples:
                        left=group[0]
                        right=next(q for q in group if q[2]!=left[2])
                        examples[criterion]=dict(shape=shape,initial=initial,table=table,role=role,
                          source=v,parent=parent,records=[dict(case=c,loss_frame=i,packet_mask=m,
                          receiver_masks=p,spec=doc['cases'][c]['spec']) for c,i,m,p in (left,right)])
    return dict(totals=dict(stats),local_metrics={k:{n:local_counts[k,n] for n in
                ('keys','different_packet','different_amount','different_onward_packet','same_grandparent_prior')}
                for k in ('both_sites_one_call','both_sites_pooled','parent_one_call','parent_pooled')},
                local_examples=local_examples,metrics={k:{n:counts[k,n] for n in
                ('keys','different_packet','different_amount','within_one_call','at_root')}
                for k in ('unrestricted','role_amount','all_amounts','all_identities')},examples=examples)


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
