"""Intervene on one peer before acquisition; preserve the running stock call and original units."""
from collections import Counter
from itertools import permutations
import json
import sys
from receiver import (C,COUNT,G,H,K,L,NODES,TGT,TREE,U,V,W,check,edit,join,last_visit,
                      owners,peer_change,preparation,receipts,stock,table)


def execute(order,change):
    context={}
    clearances=[]
    reads=[]
    def observe(frame,event,_):
        if event!="call":
            return
        code=frame.f_code
        args=frame.f_locals
        if code is stock.lift_root_path.__code__:
            outer=frame.f_back.f_locals
            state=args["state"]
            path=outer["path"]
            assert state is outer["current"] and state==path[-1]
            f=table(state,COUNT)
            x,=set(f[G])&set(f[H])
            y,=set(f[G])-{x}
            assert f[L]==[y] and y not in f[H] and C not in f[V]
            context.update(intervention_frame=len(path)-1,old_shared=x,other=y,
                           parent_word=args["root_path"],base=list(state))
            if change:
                # The only external intervention. Same protected branch, pending word, stack and order.
                other=peer_change(state,x,y)
                stock.replace_role(state,NODES,H,x,y,path)
                stock.replace_role(state,NODES,L,y,x,path)
                assert state==other and len(path)-1==context["intervention_frame"]+6
        elif code is stock.clear_role.__code__:
            clearances.append((args["child"],args["x"],args["y"]))
        elif code is stock.normalize.__code__:
            caller=frame.f_back
            if caller.f_code is not stock._normalize.__code__:
                return
            a=caller.f_locals
            if a["t"]!=TREE[-1] or a["c"]!=a["children"][0]:
                return
            up=caller.f_back
            while up and up.f_code.co_name!="child_call":
                up=up.f_back
            assert up and up.f_locals["c"]==V
            labels=up.f_locals["labels"]
            reads.append([labels[a["anchor"]],[labels[j] for j in a["labels"]]])
    previous=sys.getprofile()
    try:
        sys.setprofile(observe)
        path=stock.normalize(preparation(),TREE,K,TGT,order)
    finally:
        sys.setprofile(previous)
    assert len(reads)==2
    check(path,order)
    return path,context,clearances,reads


def study():
    counts=Counter()
    example=None
    by_grade=Counter()
    badge={}
    for order in permutations(range(K)):
        a,ctx,calls,reads=execute(order,False)
        assert a==stock.normalize(preparation(),TREE,K,TGT,order)
        k=last_visit(a)
        if reads[-1][0]!=C:continue
        b,variant,calls2,reads2=execute(order,True)
        j=last_visit(b)
        assert ctx==variant and calls==calls2 and reads[0]==reads2[0]
        assert reads2[-1][0]!=C
        original=ctx["intervention_frame"]
        assert a[:original+1]==b[:original+1] and a[-1]==b[-1]
        # The peer change preserves every root move, including its physical label.
        root_trace=lambda path:[(t,x,s) for st in range(1,len(path)) for _,t,x,s in [edit(path,st)] if t in NODES[0]]
        assert root_trace(a)==root_trace(b)
        assert table(b[j],COUNT)==table(peer_change(a[k],C,reads2[-1][0]),COUNT)
        ka,ha=owners(a)
        kb,hb=owners(b)
        assert ka==kb and ha[k]==hb[j]
        counts["same_cut_sequence_same_protected_state_and_custody"]+=1
        absent=not any(m[C] & (1<<G) and m[C] & (1<<H) for m in b[:j+1])
        counts["control_never_shared_c_on_selected_pair_through_read"]+=absent
        never=not any(m[C] & (1<<G) and m[C] & (1<<H) for m in b)
        counts["control_never_shared_c_on_selected_pair_in_entire_call"]+=never
        counts["terminal_mark_and_no_joint_c_anywhere_in_control_call"]+=never and ha[-1]!=hb[-1]
        counts["protected_originals_differ_at_return"]+=ha[-1]!=hb[-1]
        # Every original still in G arose there or at a descendant; all four are in ka.
        other_label=reads2[-1][0]
        group=(G,U,W)
        def mass(owners_at):
            return sum(z==other_label and loc in group for (_,z),loc in zip(ka,owners_at))
        m=mass(ha[k])
        terminal=table(a[-1],COUNT)
        slot=next((slot for slot,t in enumerate((U,W)) if other_label in terminal[t]),None)
        predicted=(m if slot==1 else 0,m if slot==0 else 0)
        assert (mass(ha[-1]),mass(hb[-1]))==predicted
        assert (ha[-1]!=hb[-1])==(m>0 and slot is not None)
        by_grade[str((m,slot,predicted))]+=1
        if abs(predicted[0]-predicted[1]) and (slot not in badge):
            badge[slot]=dict(order=order,c=C,other=other_label,mass_at_read=m,terminal_slot=slot,
                             final_subtree_grades=predicted,tip_sites=[U,W])

        counts["both_no_prior_overlap_in_control_and_terminal_custody_difference"]+=absent and ha[-1]!=hb[-1]
        aq=[edit(a,s)[1:] for s in range(k+1,len(a)) if edit(a,s)[1] in (G,U,W)]
        bq=[edit(b,s)[1:] for s in range(j+1,len(b)) if edit(b,s)[1] in (G,U,W)]
        counts["different_protected_branch_edit_sequence"]+=aq!=bq
        li,lj=join(a,b)
        if ha[li]!=hb[lj]:
            counts["custody_difference_when_full_holdings_join"]+=1
            counts["common_continuing_edge_with_different_custody"]+=li<len(a)-1
            later=False
            for delta in range(1,len(a)-li):
                _,site,z,sign=edit(a,li+delta)
                if sign!="-":
                    continue
                n1=sum(kz==z and loc==site for (_,kz),loc in zip(ka,ha[li+delta-1]))
                n2=sum(kz==z and loc==site for (_,kz),loc in zip(kb,hb[lj+delta-1]))
                later |= n1!=n2
            counts["common_later_loss_carries_different_protected_grade"]+=later
        counts["terminal_difference_with_factual_G_edits"]+=ha[-1]!=hb[-1] and bool(aq)
        if absent and ha[-1]!=hb[-1] and (example is None or (not example["actual"]["local_edits"] and aq)):
            for p in (a,b):owners(p,checked=True)
            joined=join(a,b)
            def events(path):
                return [edit(path,s) for s in range(1,len(path)) if edit(path,s)[2]==C and edit(path,s)[1] in (V,G,H,L)]
            def summary(path,entry,selected,history,edits):
                return dict(read_frame=entry,anchor_and_child_palette=selected,local_edits=edits,
                            at_read=history[entry],at_return=history[-1],steps=len(path)-1,
                            c_events=events(path))
            example=dict(order=order,peer_edit_frames=[original+1,original+6],
                         peer_edits=[edit(b,s) for s in range(original+1,original+7)],
                         common_clearances=calls,protected_originals=ka,join=joined,
                         actual=summary(a,k,reads[-1],ha,aq),intervention=summary(b,j,reads2[-1],hb,bq),
                         common_terminal=table(a[-1],COUNT))
    return dict(counts=counts,example=example,grade_census=by_grade,grade_examples=badge)


if __name__=="__main__":
    print(json.dumps(study(),indent=2,sort_keys=True))
