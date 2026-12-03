"""Verify receiver boundary at all registered root/leaf/label presentations."""
from collections import Counter
from itertools import combinations, permutations, product
import json
from pathlib import Path
import sys

sys.path.insert(0,sys.argv[1])
import producer as p
import verifier as v

def cover(rows):
    for size in range(1,5):
        if any(all(set(choice)&r for r in rows) for choice in combinations(range(4),size)):
            return size
    raise AssertionError(rows)

def run(b):
    S,R,D=1,2,6
    leaves=(3,4,5)
    prior=dict(enumerate([set(range(4)),{b},{0,1,2},{0,2},{1,2},{2},{3}]))
    count=Counter()
    lasting=Counter()
    end_colors=Counter()
    marks=[]
    example=None
    for children,order,palette in product(permutations((S,R,D)), permutations(leaves), permutations(range(4))):
        sites=[0]
        shape=[]
        for site in children:
            sites.append(site)
            shape.append(((),(),()) if site==R else ())
            if site==R:
                sites.extend(order)
        tree=tuple(shape)
        q=[2,1]
        def encode(rows):
            return [sum(1<<i for i,site in enumerate(sites) if z in rows[site]) for z in palette]
        def read(state,site):
            return {palette[j] for j,mask in enumerate(state) if mask>>sites.index(site)&1}
        start=encode(prior)
        if b in (0,1):
            precursor=encode(dict(prior)|{S:{0,1}})
            assert v.profile_check(tree,4,precursor)==q
            assert sum((a^c).bit_count() for a,c in zip(start,precursor))==1
        trace=[]
        path=p.normalize(start,tree,4,q,trace=trace)
        endpoint=v.model(tree,q,4)[2]
        peak=v.path_check(tree,4,q,path,start,endpoint)
        anchor=next(t for t in trace if t['kind']=='anchor')
        assert palette[anchor['label']]==b and {children[i] for i in anchor['pair']}=={S,R}
        at=next(t['end'] for t in trace if t['kind']=='child_normalization' and t['child']==sites.index(R))
        def completed(st):
            return all(read(st,site)=={b} for site in (R,*leaves))
        first=next(i for i,st in enumerate(path) if completed(st))
        assert completed(path[at]) and first<=at
        assert read(path[at],D)=={3} and read(path[at],S)=={b}
        count['verified']+=1
        count['same_at_full_return']+=completed(path[-1])
        count['first_completion_at_child_boundary']+=first==at
        count['all_three_labels_acquired_by_every_tip_before_boundary']+=all(
            any(z in read(st,site) for st in path[:at+1]) for site in leaves for z in (0,1,2))
        for site in leaves:
            if b in prior[site]:
                continue
            gain=next(i for i,st in enumerate(path) if b in read(st,site))
            if b!=2:
                first_loss=next(i for i,st in enumerate(path) if 2 not in read(st,site))
                assert gain<first_loss
            count['initially_missing_tip_reads']+=1
            if all(b in read(st,site) for st in path[gain:at+1]):
                count['first_gain_continuous_to_child_boundary']+=1
            if all(b in read(st,site) for st in path[gain:]):
                count['first_gain_continuous_to_full_return']+=1
        final,=read(path[-1],R)
        end_colors[final]+=1
        lasting[peak]+=1
        marks.append(at)
        if example is None:
            example=dict(sites=sites,palette=palette,frame=at,total_edits=len(path)-1,
                         terminal_color=final,first_complete=first)
    relaxed=[i for i in range(4) if cover([{i},{b},{3}])==2]
    assert set(relaxed)=={b,3}
    return dict(counts=count,terminal_colors=end_colors,peaks=lasting,boundary_range=[min(marks),max(marks)],
                constraint_survivors=sorted(set(relaxed)&prior[R]),if_new_root_label_allowed=relaxed,
                parent_rank_if_keep_2=cover([{2},{b},{3}]),example=example)

if __name__=='__main__':
    print(json.dumps({b:run(b) for b in range(3)},indent=2,sort_keys=True))
