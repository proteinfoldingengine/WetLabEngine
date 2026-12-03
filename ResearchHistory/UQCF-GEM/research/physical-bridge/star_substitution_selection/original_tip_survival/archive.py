"""Scan original certificates for terminal survival and common pre-anchor states."""
from collections import Counter, defaultdict
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
import gzip
import json
from pathlib import Path
import sys

REPO=Path(sys.argv[1]).resolve()
DEMOS=REPO/'ResearchHistory/UQCF-GEM/demos'
BASE=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else DEMOS/'v16.52-recursive-ternary-composition'
FOUR=DEMOS/'v16.53-four-child-boundary'
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from preanchor import ledger, stock, table
CERT='evidence/science/scientific/CERTIFICATE.json.gz'


def checked(path,digest):
    raw=path.read_bytes()
    assert sha256(raw).hexdigest()==digest
    return json.loads(gzip.decompress(raw))


def surviving(path,tree):
    nodes=stock.layout(tree)
    tip_mask=sum(1<<t for t,cs in enumerate(nodes) if not cs)
    def covered(columns):
        joined=0
        for col in columns:
            joined|=col
        return joined&tip_mask==tip_mask
    start,end=path[0],path[-1]
    eligible=covered([a&b for a,b in zip(start,end)])
    live=list(start)
    for current in path[1:]:
        live=[a&b for a,b in zip(live,current)]
    return eligible,covered(live)


def moves(path,nodes):
    parent={c:v for v,cs in enumerate(nodes) for c in cs}
    owners={(s,z):[s] for z,col in enumerate(path[0]) for s in range(len(nodes)) if col>>s&1}
    result=[]
    for a,b in zip(path,path[1:]):
        z,=[j for j in range(len(a)) if a[j]!=b[j]]
        delta=a[z]^b[z]
        assert delta.bit_count()==1
        s=delta.bit_length()-1
        if b[z]&delta:
            owners[s,z]=[]
            result.append((s,z,'+',()))
        else:
            orig=tuple(sorted(owners.pop((s,z))))
            owners[parent[s],z].extend(orig)
            result.append((s,z,'-',orig))
    return result


def anchor_frame(mod,r):
    spec=r['spec']
    tree=mod.TREES[spec['tree']]
    nodes,target,_=mod.data(tree,spec['q'])
    if not any(len(nodes[v])==3 and vq==2 for v,vq in target.items()):
        return None
    found=[]
    def observe(f,event,arg):
        if event!='call' or f.f_code is not mod.normalize.__code__:
            return
        a=f.f_locals
        if len(a['t'])!=3 or a['q'][0]!=2:
            return
        total=0
        up=f.f_back
        while up:
            if up.f_code is mod._normalize.__code__:
                total+=len(up.f_locals['path'])-1
            up=up.f_back
        found.append(total)
        sys.setprofile(None)
    previous=sys.getprofile()
    try:
        sys.setprofile(observe)
        p=mod.normalize(r['start'],tree,spec['k'],spec['q'])
    finally:
        sys.setprofile(previous)
    assert p==r['path'] and len(found)==1
    return found[0]


def census():
    three=checked(BASE/CERT,'374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9')['cases']
    four=checked(FOUR/CERT,'bad1d22fb839dcf904fda3acdb4defc63bc1eeda3a6c680528d434aaa66128d1')['records']
    assert sha256((BASE/'producer.py').read_bytes()).hexdigest() == 'be2e9d565127a97a5c40b8dc90b4c7e317001e738e240edfaf994f08b2adbc17'
    spec=spec_from_file_location('archived_recursive_three',BASE/'producer.py')
    mod=module_from_spec(spec)
    spec.loader.exec_module(mod)
    stats=defaultdict(Counter)
    groups=defaultdict(list)
    recs={}
    for j,r in enumerate(three):
        assert r['failure'] is None
        spec=r['spec']
        tree=mod.TREES[spec['tree']]
        path=r['path']
        elig,ok=surviving(path,tree)
        count=stats['v16.52']
        count['cases']+=1
        count['terminal_tip_assignment_available_initially']+=elig
        count['all_tips_retain_original']+=ok
        count['possible_at_same_endpoint_but_lost_during_run']+=elig and not ok
        a=anchor_frame(mod,r)
        if a is None:
            continue
        count['first_ternary_read_present']+=1
        if not a:
            continue
        count['has_pre_read_edits']+=1
        es=moves(path[:a+1],mod.layout(tree))
        count['has_pre_read_positive_transfer']+=any(e[3] for e in es)
        recs[j]=(r,a,es)
        key=(spec['tree'],tuple(spec['q']),spec['k'])
        next_pos=None
        for i in reversed(range(a)):
            if es[i][3]:
                next_pos=i
            if next_pos is not None:
                groups[key,tuple(path[i])].append((j,i,next_pos))
    for r in four:
        if r['identity'][0]!='N' or r.get('status')!='ok':
            continue
        eligible,ok=surviving(r['path'],r['tree'])
        c=stats['v16.53_nested']
        c['cases']+=1
        c['terminal_tip_assignment_available_initially']+=eligible
        c['all_tips_retain_original']+=ok
        c['possible_at_same_endpoint_but_lost_during_run']+=eligible and not ok

    examples={}
    census=Counter(dict.fromkeys(('different_first_positive_same_full_suffix',
                                 'different_transferred_origins_same_full_suffix',
                                 'different_next_move_and_first_positive',
                                 'same_initial_table_different_next_and_first_positive'),0))
    for entries in groups.values():
        for (j,i,p),(k,h,v) in combinations(entries,2):
            ra,a,ea=recs[j]
            rb,b,eb=recs[k]
            first=ea[p][:2]!=eb[v][:2]
            different_packet=ea[p][3]!=eb[v][3]
            same_path=ra['path'][i:]==rb['path'][h:]
            different_next=ea[i][:3]!=eb[h][:3]
            tests={
                'different_first_positive_same_full_suffix':first and same_path,
                'different_transferred_origins_same_full_suffix':different_packet and same_path,
                'different_next_move_and_first_positive':different_next and first,
                'same_initial_table_different_next_and_first_positive':ra['start']==rb['start'] and different_next and first,
            }
            for tag,hit in tests.items():
                if not hit:
                    continue
                census[tag]+=1
                small=(len(ra['path'])+len(rb['path']),j,k,i,h)
                if tag in examples and small>=examples[tag][0]:
                    continue
                examples[tag]=(small,dict(indices=[j,k],specs=[ra['spec'],rb['spec']],frames=[i,h],
                                 first_anchor=[a,b],common_state=ra['path'][i],next_edits=[ea[i],eb[h]],
                                 first_positive_frames=[p+1,v+1],first_positive=[ea[p],eb[v]],
                                 common_full_future=same_path,same_initial=ra['start']==rb['start']))
    for _,ex in examples.values():
        for idx in ex['indices']:
            r,a,es=recs[idx]
            nodes=mod.layout(mod.TREES[r['spec']['tree']])
            assert ledger([table(raw,len(nodes)) for raw in r['path'][:a+1]],nodes)==es
    return dict(cases=stats,preanchor_frame_pairs=census,examples={k:v[1] for k,v in examples.items()})


if __name__=='__main__':
    print(json.dumps(census(),indent=2,sort_keys=True))
