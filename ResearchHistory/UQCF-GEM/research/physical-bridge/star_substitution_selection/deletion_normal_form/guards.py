"""Determine where the originals of all 42 stock guard witnesses finish under maximal exact-rank deletion."""
from collections import Counter
from itertools import product
import json
from model import certificate, verifier, rows, rank, leaf_minimum, successors, initial_owners, move, transfer, deps
from rank_certificates import minimal


def ends(tree,state,q):
    ch,par,internal=verifier.cached_topology(tree)
    n=len(ch)
    live=rows(state,ch)
    floor=leaf_minimum(tree,state)
    if rank(tree,floor)==q:
        return (floor,)
    forced=sum(m<<(n*j) for j,m in enumerate(floor))
    current=(forced,)
    for v,need in zip(internal,q):
        choices=[]
        for assignment in product(*(live[c] for c in ch[v])):
            if len(set(assignment))!=need:
                continue
            packed=forced
            for c,j in zip(ch[v],assignment):
                while c:
                    packed|=1<<(n*j+c)
                    c=par[c]
            choices.append(packed)
        current=minimal(a|b for a in current for b in minimal(choices))
    return tuple(tuple((s>>(n*j))&((1<<n)-1) for j in range(len(state))) for s in current)


def main():
    hits=json.loads((deps/'balanced_root_delivery'/'forks.json').read_text())['guard_witnesses']
    corpus=certificate()['cases']
    cnt=Counter()
    witnesses=[]
    for hit in hits:
        number,k,j,u=hit['case'],hit['loss_index'],hit['label'],hit['site']
        c=corpus[number];sp=c['spec'];q=tuple(sp['q'])
        tree=verifier.SHAPES[sp['tree']]
        ch,par,_=verifier.cached_topology(tree);p=par[u]
        state=tuple(c['path'][k]);normal=ends(tree,state,q)
        owners=set()
        for t in normal:
            assert rank(tree,t)==q and not successors(tree,t,q)
            v=u
            while not t[j]>>v&1:
                v=par[v]
            owners.add(v)
        assert move(c['path'][k],c['path'][k+1])==(j,u,False)
        a=initial_owners(c['start'])
        for old,new in zip(c['path'][:k],c['path'][1:k+1]):
            transfer(a,*move(old,new),par)
        packet={t for t,v in a.items() if t[0]==j and v==u}
        assert packet
        for old,new in zip(c['path'][k:],c['path'][k+1:]):
            transfer(a,*move(old,new),par)
        native={a[t] for t in packet}
        assert len(native)==1
        cnt['guarded_cuts']+=1
        cnt['loss_required_in_every_maximal_deletion']+=u not in owners
        cnt['packet_must_remain_at_immediate_receiver']+=owners=={p}
        cnt['packet_must_move_above_immediate_receiver']+=not ({p,u}&owners)
        cnt['terminal_owner_unique']+=len(owners)==1
        cnt['stock_packet_ends_at_immediate_receiver']+=native=={p}
        cnt['stock_packet_ends_at_allowed_deletion_terminal_owner']+=native<=owners
        # At stock return singleton leaves determine every surviving nonroot holding.
        stock_end=tuple(c['path'][-1])
        assert leaf_minimum(tree,stock_end)==stock_end
        region={p}
        for v in ch:
            if par.get(v) in region:
                region.add(v)
        leaves=[v for v in region if not ch[v]]
        support_before={v for v in leaves if state[j]>>v&1}
        support_final={v for v in leaves if stock_end[j]>>v&1}
        assert support_final
        cnt['no_initial_supporting_leaf_below_parent']+=not support_before
        cnt['final_leaves_disjoint_from_pre_cut_label_support']+=not bool(support_before&support_final)
        # The original helper writes the destination at each used vertex, then erases the source there.
        h,scope,src,dst,_=hit['later_guard']
        sub={scope}
        for v in ch:
            if par.get(v) in sub:
                sub.add(v)
        used=[v for v in sub if c['path'][h][src]>>v&1]
        gained=set()
        for pre,post in zip(c['path'][h:h+len(used)],c['path'][h+1:h+len(used)+1]):
            lab,v,add=move(pre,post)
            assert lab==j==dst and add
            gained.add(v)
        assert gained==set(used)
        persistent_leaves=[v for v in sorted(gained & support_final) if
                           all(snap[j]>>v&1 for snap in c['path'][h+len(used):])]
        cnt['guard_writes_terminal_leaf_continuously_preserved']+=bool(persistent_leaves)
        cnt['guard_writes_new_terminal_leaf_continuously_preserved']+=bool(set(persistent_leaves)-support_before)
        witnesses.append(dict(case=number,frame=k,label=j,source=u,parent=p,
                              packet_size=len(packet),possible_terminal_owners=sorted(owners),
                              number_exact_terminals=len(normal),stock_ending_owner=next(iter(native)),
                              parent_supporting_leaves_before=sorted(support_before),
                              parent_supporting_leaves_at_return=sorted(support_final),
                              later_guard_start=h,guard_written_terminal_leaves_continuously_held=persistent_leaves))
    return dict(counts=cnt,witnesses=witnesses)


if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
