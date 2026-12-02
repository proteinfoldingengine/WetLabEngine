"""Classify all label orders at the two matched inputs and localize priority dependence."""
from collections import Counter, defaultdict
from itertools import combinations, permutations
import json
from search import case_at, run, Trace


def common_probe(a,b):
    n=0
    for p,q in zip(reversed(a.roots),reversed(b.roots)):
        if p!=q:break
        n += 1
    answers=[]
    for i in range(len(a.roots)-n,len(a.roots)-1):
        j=i+len(b.roots)-len(a.roots)
        if set(a.roots[i][5])-set(a.roots[i+1][5])=={3}:
            answers.append(tuple(tuple(t for t,_,_ in trace.edits[z]) for trace,z in ((a,i),(b,j))))
    return any({left,right}=={(17,),(18,)} for left,right in answers)


def study():
    records={}
    counts=Counter()
    forced=[]
    for priority in permutations(range(5)):
        arms=[]
        for arm in (0,1):
            r,errors=run(case_at(arm,priority,1))
            assert not errors
            parent=r["facts"]["parent_record"]["facts"]
            assert parent["layers"]==[] and parent["preliminary_path"]==r["path"]
            t=Trace(arm,priority,1,r)
            arms.append(t)
        a,b=arms
        records[priority]=arms
        common=all(a.fine[0][v]==b.fine[0][v] for v in range(len(a.fine[0])) if v!=16)
        assert common==(2 not in priority[:2])
        if not common:continue
        counts["matched_initial_tips"]+=1
        last_pair=tuple(j for j in priority if j in (2,3,4))[-2:]
        pre=[next(i for i,rows in enumerate(t.roots) if len(rows[5])==2) for t in arms]
        for t,i in zip(arms,pre):assert set(t.roots[i][5])==set(last_pair)
        predicted=2 not in last_pair
        actual=common_probe(a,b)
        assert actual==predicted==(set(priority[:2])=={0,1} and priority[2]==2)
        if predicted:
            forced.append(priority)
            u,v=last_pair
            assert a.fine[pre[0]][17:19]==((v,),(u,)) and b.fine[pre[1]][17:19]==((u,),(v,))
        else:
            assert a.fine[pre[0]]==b.fine[pre[1]]
    natural=tuple(range(5))
    same_start=[o for o,p in records.items() if all(t.fine[0]==s.fine[0] for t,s in zip(p,records[natural]))]
    counts["same_physical_initial_states_as_displayed_pair"]=len(same_start)
    same_word=[]
    for arm in (0,1):
        groups=defaultdict(list)
        for order,arms in records.items():
            t=arms[arm];groups[(t.fine[0],tuple(t.roots))].append(t)
        same_word.append(dict(classes=len(groups),pairs=sum(len(v)*(len(v)-1)//2 for v in groups.values()),
                              different_fine_paths=sum(a.edits!=b.edits for group in groups.values()
                                                       for a,b in combinations(group,2))))
    # In physical order lists the two presentations exchange only the last two labels.
    orders=[(0,2,3,1,4),(0,2,3,4,1)]
    a,b=[records[o][0] for o in orders]
    assert a.fine[0]==b.fine[0] and a.roots==b.roots
    assert a.fine[:4]==b.fine[:4] and [v for v in range(len(a.fine[4])) if a.fine[4][v]!=b.fine[4][v]]==[14]
    assert a.edits[3]==((14,3,1),) and b.edits[3]==((14,3,4),)
    assert a.edits[4]==((14,1,4),) and b.edits[4]==()
    detail=dict(priorities=orders, parent_steps=len(a.roots)-1, parent_at_write=a.roots[3][4],
                tips_at_write=a.fine[3][14:16], earliest_clearances=[a.edits[3],b.edits[3]],
                next_clearances=[a.edits[4],b.edits[4]])
    return dict(counts=counts, successful_priorities=forced, matched_exact_starts=same_start,
                fixed_parent_path_groups=same_word, same_complete_word_example=detail)

if __name__=="__main__":
    print(json.dumps(study(),sort_keys=True,indent=2))
