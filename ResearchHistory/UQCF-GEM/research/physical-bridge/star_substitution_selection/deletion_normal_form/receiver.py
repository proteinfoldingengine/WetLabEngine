"""Matched-total faithful never-present control, local selector read, and stock endpoint test."""
from itertools import permutations
import json
import sys
from model import deps,verifier,producer,direct_grade,initial_owners,transfer,move,rank,leaf_minimum,rows
from receipts import geometry,preparation,grades,set_bit,X
sys.path.insert(0,str(deps/'sibling_compensation'))
from anchor import first_read,representation


def take_loss(table,owners,site,par,tree,q):
    new=set_bit(table,X,site,False)
    assert rank(tree,new)==q
    old=grades(owners,table,verifier.cached_topology(tree)[0])
    next_grade=direct_grade(tree,table[X],new[X],old)
    transfer(owners,X,site,False,par)
    assert next_grade==grades(owners,new,verifier.cached_topology(tree)[0])
    return new


def nested_controls():
    tree,ch,par,ps,us,common=geometry()
    q=rank(tree,common)
    bottom=leaf_minimum(tree,common)
    results=[]
    for i,(p,u) in enumerate(zip(ps,us)):
        # Factual arm is prepared by an actual primitive P1 loss at the initially mixed tip.
        start,own=preparation('faithful',i,common,us,ch,par,tree,q)
        marked_start=initial_owners(start)
        # Withhold x from u in the other arm and place the same total at the other two sources' tips.
        never=set_bit(common,X,u,False)
        others=[v for v in us if v!=u]
        for v in others:
            never=set_bit(never,X,ch[v][2],True)
        counts=lambda t:[m.bit_count() for m in t]
        assert counts(start)==counts(never) and rank(tree,never)==q
        other_own=initial_owners(never)
        assert all({k for k,w in marked_start.items() if w==site}==
                   {k for k,w in other_own.items() if w==site} for site in ps)
        t=never
        for v in others:
            t=take_loss(t,other_own,ch[v][2],par,tree,q)
        # The two arms already agree in the complete holding table immediately after the marked cut.
        h=take_loss(common,own,u,par,tree,q)
        assert h==t
        never_aligned=t
        for v in others:
            h=take_loss(h,own,v,par,tree,q)
            t=take_loss(t,other_own,v,par,tree,q)
        assert h==t==bottom
        totals=[tuple(grades(a,h,ch).values()) for a in (own,other_own)]
        assert min(min(s) for s in totals)>0 and [sum(s) for s in totals]==[11,11]
        local=[[grades(a,h,ch)[k] for k in ps] for a in (own,other_own)]
        assert local[0][i]==3 and local[1][i]==1
        for k in range(3):
            if k!=i: assert local[0][k]==2 and local[1][k]==3
        # Reuse the actual selector at p in each arm, re-encoding the physical tree and name ordering.
        ranks=dict(zip(verifier.cached_topology(tree)[2],q))
        at_full=set()
        at_cut=set()
        changed=0
        for order in permutations(ch[p]):
            for palette in permutations(range(3)):
                rep=representation(ch,ranks,(0,p),order)
                before,_,_=first_read(common,rep,palette)
                after,actual_reads,edits=first_read(set_bit(common,X,u,False),rep,palette)
                absent,matched_reads,matched_edits=first_read(never_aligned,rep,palette)
                assert (absent,matched_reads,matched_edits)==(after,actual_reads,edits)
                endpoint,never_reads,other_edits=first_read(t,rep,palette)
                assert before[0]==after[0]==endpoint[0]==p
                assert after==endpoint and never_reads==actual_reads and edits==other_edits
                changed+=before!=after
                at_full.add(before);at_cut.add(after)
        results.append(dict(source=u,receiver=p,per_label_initial_totals=counts(never),never_start=never,
                            parent_grades_factual_and_never=local,identical_table_after_cut=True,
                            anchors_before=sorted(at_full),anchors_after=sorted(at_cut),
                            changed_of_36_presentations=changed))
    # All endpoint computations have identical inputs; run separate allocations to check the stock return.
    t1=producer.normalize(list(bottom),tree,3,list(q))
    t2=producer.normalize(list(tuple(h)),tree,3,list(q))
    assert t1==t2 and t1[-1]==verifier.model(tree,q,3)[2]
    verifier.path_check(tree,3,list(q),t1,list(bottom),t1[-1])
    baseline_rows=rows(bottom,ch)
    normal_rows=rows(t1[-1],ch)
    widths=producer.data(tree,q)[2]
    return dict(arms=results,stock_continuation=dict(edits=len(t1)-1,
        identical_physical_paths=True,final_equals_deletion_normal_form=tuple(t1[-1])==bottom,
        receiver_widths_required_by_stock=[widths[p] for p in ps],
        receiver_widths_required_by_fixed_leaves=[len(baseline_rows[p]) for p in ps],
        receiver_widths_at_stock_return=[len(normal_rows[p]) for p in ps],
        changed_singleton_leaf_rows=sum(baseline_rows[v]!=normal_rows[v] for v in ch if not ch[v])))


if __name__=='__main__':
    print(json.dumps(nested_controls(),sort_keys=True,indent=2))
