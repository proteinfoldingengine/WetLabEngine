"""Test whether the persistent leaf distinguishes a selected loss from an admissible bypass or genuine absence."""
from collections import Counter,defaultdict
from pathlib import Path
import json
import sys
from model import certificate,deps,verifier,move,initial_owners,transfer
sys.path.insert(0,str(deps/'completed_role_read'))
from slot import run


def owners_after(start,path,par):
    a=initial_owners(start)
    for s,t in zip(path,path[1:]):
        transfer(a,*move(s,t),par)
    return a


def get_record(c,r,u,leaves):
    sp=c['spec'];path=c['path'];h=r['start']
    ch=verifier.cached_topology(verifier.SHAPES[sp['tree']])[0]
    region={r['root']}
    for v in ch:
        if v in region:
            region.update(ch[v])
    reg=sum(1<<v for v in region)
    scope=tuple(m&reg for m in path[h])
    family=sp['tree'],tuple(sp['q']),len(path[0]),r['root'],r['src'],r['dst'],tuple(r['used']),u
    assert set(leaves)<=set(r['used'])
    return family,scope


def main():
    base=certificate()['cases']
    witness=json.loads(Path(__file__).with_name('guards.json').read_text())['witnesses']
    cnt=Counter()
    controls=[]
    targets=defaultdict(list)
    for idx,w in enumerate(witness):
        n,k,j,u,h=w['case'],w['frame'],w['label'],w['source'],w['later_guard_start']
        c=base[n];sp=c['spec'];tree=verifier.SHAPES[sp['tree']]
        ch,par,_=verifier.cached_topology(tree);path=c['path']
        leaves=w['guard_written_terminal_leaves_continuously_held']
        helper,=[r for r in run(c) if r['start']==h and r['dst']==j]
        family,scope=get_record(c,helper,u,leaves)
        targets[family[:-1]].append((idx,family[-1],scope,tuple(path[h]),leaves))
        regain=next(i for i in range(k+1,len(path)-1) if move(path[i],path[i+1])==(j,u,True))
        assert h<=regain<helper['overlap']
        # Copy the original edit stream except for the cancelling loss and gain.
        alt=[path[0][:]]
        for i,(s,t) in enumerate(zip(path,path[1:])):
            if i in (k,regain):
                continue
            l,v,add=move(s,t)
            row=alt[-1][:]
            assert bool(row[l]>>v&1)!=add
            row[l]^=1<<v
            alt.append(row)
        assert alt[:k+1]==path[:k+1] and alt[regain-1:]==path[regain+1:]
        rec=dict(case=n,loss=k,regain=regain,guard=h,restored_site=u,terminal_leaves=leaves,
                 immediate_cancel=regain==k+1)
        try:
            peak=verifier.path_check(tree,len(path[0]),sp['q'],alt,c['start'],path[-1])
        except verifier.InterfaceNotPreserved as exc:
            rec.update(admitted=False,reason=str(exc))
        else:
            orig=owners_after(c['start'],path[:k+1],par)
            packet=[token for token,site in orig.items() if token[0]==j and site==u]
            native=owners_after(c['start'],path,par)
            other=owners_after(c['start'],alt,par)
            assert len({other[t] for t in packet})==1
            rec.update(admitted=True,peaks=peak,packet_size=len(packet),native_owner=native[packet[0]],
                       bypass_owner=other[packet[0]],all_different_originals=sum(native[t]!=other[t] for t in native))
            cnt['admitted_bypass']+=1
            cnt['admitted_immediate_pair']+=regain==k+1
            cnt['packet_different_at_return']+=rec['native_owner']!=rec['bypass_owner']
            cnt['packet_retained_at_source_in_bypass']+=rec['bypass_owner']==u
            cnt['exactly_packet_differs_at_return']+=set(packet)=={t for t in native if native[t]!=other[t]}
        controls.append(rec)
    found=defaultdict(set);pairs=Counter();examples={};numerical=[]
    for n,c in enumerate(base):
        sp=c['spec'];path=c['path']
        for r in run(c):
            key=(sp['tree'],tuple(sp['q']),len(path[0]),r['root'],r['src'],r['dst'],tuple(r['used']))
            want=targets.get(key)
            if not want: continue
            h=r['start'];j=r['dst']
            for idx,u,scope,table,leaves in want:
                if any(t[j]>>u&1 for t in path[:h+1]): continue
                if not all(all(t[j]>>v&1 for t in path[r['overlap']:]) for v in leaves):continue
                _,local=get_record(c,r,u,leaves)
                tags=['same_helper_and_persistent_leaf']
                if local==scope:
                    tags.append('same_full_subtree_table')
                    target=witness[idx]
                    focal=base[target['case']]
                    ch,par,_=verifier.cached_topology(verifier.SHAPES[sp['tree']])
                    p=par[u]
                    inside={p}
                    for v in ch:
                        if v in inside:
                            inside.update(ch[v])
                    mask=sum(1<<v for v in inside)
                    parent_view_equal=all(not ((a^b)&mask) for a,b in zip(table,path[h]))
                    if parent_view_equal:
                        tags.append('same_full_receiving_parent_subtree')
                    def at_parent(case,time):
                        own=owners_after(case['start'],case['path'][:time+1],par)
                        return sorted(t for t,site in own.items() if site==p)
                    prior=at_parent(focal,target['frame'])
                    entry=at_parent(focal,target['later_guard_start'])
                    never=at_parent(c,h)
                    ids=lambda a:[orig for label,orig in a if label==j]
                    numerical.append(dict(focal=target['case'],loss=target['frame'],other=n,other_guard=h,
                        receiving_parent=p,label=j,source=u,terminal_leaves=leaves,
                        original_ids_before_loss=ids(prior),original_ids_at_guard=ids(entry),
                        other_original_ids_at_guard=ids(never),same_parent_physical_subtree=parent_view_equal))
                if tuple(path[h])==table:
                    tags.append('same_global_table')
                    target=witness[idx]
                    if path[h:]==base[target['case']]['path'][target['later_guard_start']:]:
                        tags.append('same_global_table_and_suffix')
                for tag in tags:
                    found[tag].add(idx);pairs[tag]+=1
                    examples.setdefault(tag,dict(focal_case=witness[idx]['case'],loss=witness[idx]['frame'],
                        focal_guard=witness[idx]['later_guard_start'],alternative_case=n,alternative_guard=h,
                        destination_label=j,guard_scope=r['root'],site_never_held=u,permanent_leaves=leaves))
    tags=('same_helper_and_persistent_leaf','same_full_subtree_table','same_full_receiving_parent_subtree','same_global_table','same_global_table_and_suffix')
    return dict(bypass_counts=cnt,bypasses=controls,
                stock_prior_absence={tag:dict(focal_witnesses=len(found[tag]),ordered_comparisons=pairs[tag]) for tag in tags},
                stock_examples=examples,local_matches=numerical)


if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
