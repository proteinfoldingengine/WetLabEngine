"""Use uniform source units on actual intersections in the archived v16.23 push."""
from collections import Counter,defaultdict
from itertools import combinations
import json
from recover import A,B,LABELS,N,NAMES,PARENTS,REPO,U,V,anonymous,history,identity_replay,menu,original
worker=original('inherited_overlap',REPO/'ResearchHistory/UQCF-GEM/demos/v16.23-overlap-descent/engine.py',
                'b18f52109ccff9c7dc77542d3b8f3e5d5989102a')

def values(p,h):
    table={}
    for size in (1,2):
        for zs in combinations(LABELS,size):
            wanted=frozenset(zs)
            source=tuple(v for v,row in enumerate(h[0]) if wanted<=row)
            target=tuple(v for v,row in enumerate(h[-1]) if wanted<=row)
            grade=(1,)*len(source)
            direct=worker.push(p,source,target,grade)
            previous=source
            for rows in h[1:]:
                now=tuple(v for v,row in enumerate(rows) if wanted<=row)
                grade=worker.push(p,previous,now,grade)
                previous=now
            assert direct==grade
            for v,g in zip(target,grade):
                table[v,wanted]=int(g)
    return table

def choose(rows,grades):
    # A decoder checked on this finite compatible class, with no supplied site or role.
    decisions=[]
    for v,r in enumerate(rows):
        for a,b in combinations(sorted(r),2):
            joint=grades[v,frozenset((a,b))]
            if joint>=min(grades[v,frozenset((a,))],grades[v,frozenset((b,))]):
                continue
            c=r-{a,b}
            scores=[sum(grades[v,frozenset((z,x))] for x in c) for z in (a,b)]
            if scores[0]!=scores[1]:
                decisions.append((v,a if scores[0]<scores[1] else b))
    return decisions

def study():
    h=history()
    group=defaultdict(list)
    levels=[set(),set()]
    example=[]
    for p in anonymous(h,identity_replay(PARENTS[0],h)):
        g=values(p,h)
        sole,=menu(p,h[-1])
        assert choose(h[-1],g)==[sole[:2]]
        for i in (0,1):
            key=tuple(sorted((v,tuple(sorted(s)),k) for (v,s),k in g.items() if len(s)<=i+1))
            levels[i].add(key)
        group[key].append((p,sole[:2]))
        if p in PARENTS:
            example.append(dict(parent_of_U=NAMES[p[U]],loss=(NAMES[sole[0]],sole[1]),pairs={
                NAMES[v]:{'/'.join(zs):g[v,frozenset(zs)] for zs in combinations(('x','y','t'),2)}
                for v in (A,B)}))
    assert [len(z) for z in levels]==[1,2]
    groups=[]
    for entries in group.values():
        losses={s for p,s in entries}
        assert len(losses)==1
        loss,=losses
        groups.append(dict(source=NAMES[loss[0]],role=loss[1],trees=len(entries)))
    return dict(observation_classes=[len(z) for z in levels],groups=sorted(groups,key=lambda x:x['source']),
                examples=example)

if __name__=='__main__':
    print(json.dumps(study(),indent=2,sort_keys=True))
