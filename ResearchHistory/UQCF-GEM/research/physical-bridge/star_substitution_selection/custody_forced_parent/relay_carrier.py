"""Exhaust the named nesting constraints and replay each rank-compatible relay."""
from itertools import combinations,product
from pathlib import Path
import json
import sys

from first_anchor_input import edits
from silent_repair_case25 import pinned

NAMES='RAUVZBC'
ROWS=('xyzw','xyz','xy','xy','z','xy','w')
LABELS='xyzw'


def census(frames, ranked):
    rows=[list(map(set,f)) for f in frames]
    choices=[[u for u in range(7) if u!=v and all(r[v]<=r[u] for r in rows)] for v in range(1,7)]
    trees=[]
    for assignment in product(*choices):
        par=(-1,*assignment)
        kids=[[i for i,p in enumerate(par) if p==u] for u in range(7)]
        if any(len(k) not in (0,2,3) for k in kids):
            continue
        seen={0}
        for _ in range(6):
            seen.update(i for i,p in enumerate(par) if p in seen)
        if len(seen)!=7:
            continue
        if ranked:
            def rank(cs,r):
                if not cs:
                    return 0
                return next(k for k in range(1,5) if any(all(r[c].intersection(s) for c in cs)
                            for s in combinations(LABELS,k)))
            if any([rank(cs,r) for cs in kids]!=[2,2,0,0,0,0,0] for r in rows):
                continue
        trees.append(par)
    return trees


def run(root):
    sub='v16.52-recursive-ternary-composition/'
    w=pinned(root,'worker',sub+'producer.py','90108c926299ca7cb66dca6acc4530bafcdb4a7e')
    sys.path.insert(0,str(root/'ResearchHistory/UQCF-GEM/demos'/sub))
    check=pinned(root,'check',sub+'verifier.py','93fb1a7f40e304fc8fd05767a086b912cf4288a6')
    cut=pinned(root,'cut','v16.26-consistency-increment-law/engine.py','c10ac57f988a439144e21898bd2b33ece0838a9b')
    verify=pinned(root,'cutcheck','v16.26-consistency-increment-law/verify.py','91cd1e507e955683e744fbdbb0745cac19d66cb3')
    marked=list(ROWS)
    marked[5]+='w'
    arms=[]
    for lost in 'xy':
        final=list(ROWS)
        final[5]=final[5].replace(lost,'')
        panels={}
        for name,frames in [('before_marker_loss',[marked]),('after_marker_loss',[ROWS]),('post_only',[final]),('ordinary',[ROWS,final]),('marker_only',[marked,ROWS]),('marked',[marked,ROWS,final])]:
            panels[name]=[len(census(frames,fixed)) for fixed in (False,True)]
        ordinary=census([ROWS,final],True)
        forced,=census([marked,ROWS,final],False)
        assert forced==(-1,0,1,1,1,0,0) and len(ordinary)==3
        def verify_cut(par,rows,role):
            views=[[i for i,r in enumerate(rows) if z in r] for z in LABELS]
            rec=cut.atomic(par,views,LABELS.index(role),5)
            verify.verify_atomic(rec)
            return NAMES[rec['parent']]
        assert verify_cut(forced,marked,'w')=='R'
        unranked=census([ROWS,final],False)
        assert [p for p in unranked if p[5]==0]==[forced]
        # Before the source intervention, exchanging x and y fixes all rows.
        for r in (marked,ROWS):
            assert all(('x' in row)==('y' in row) for row in r)
        replays=[]
        for par in ordinary:
            visit=[]
            def layout(v):
                visit.append(v)
                return tuple(layout(i) for i,p in enumerate(par) if p==v)
            tree=layout(0)
            start=[sum(1<<k for k,i in enumerate(visit) if z in final[i]) for z in LABELS]
            path=w.normalize(start,tree,4,[2,2])
            check.path_check(tree,4,[2,2],path,start,check.model(tree,[2,2],4)[2])
            first={}
            for z,v,sign in edits(path):
                site=visit[v]
                if site in (2,3) and site not in first:
                    first[site]=(LABELS[z],sign,NAMES[par[site]])
            assert set(first)=={2,3}
            replays.append(dict(outer_leaf=next(NAMES[i] for i in (2,3,5) if par[i]==0),
                                source_receiver=verify_cut(par,ROWS,lost),
                                first_twin_edits={NAMES[i]:first[i] for i in sorted(first)}))
        arms.append(dict(lost=lost,counts_without_and_with_ranks=panels,replays=replays))
    return arms


if __name__=='__main__':
    print(json.dumps(run(Path(sys.argv[1])),indent=2))
