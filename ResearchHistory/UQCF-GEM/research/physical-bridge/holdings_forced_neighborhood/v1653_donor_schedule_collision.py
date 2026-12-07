"""Same guards, start, root-edit multiset, endpoint, and receiver; different source precedence."""
from collections import Counter
from itertools import combinations,product
import sys,json
from v1653_terminal_role_relay import *

def region_finish(a,O):
    # The same final per-child adapter as normalize_four. Only the rank-checked
    # counterfactual root schedule differs. The archived normalizer is used
    # itself for each final child call.
    out=[list(a)];cur=list(a)
    for i,c in enumerate(C):
        p.require_exact_parent(cur,N,Q[0])
        region=p.vertices(N,c);bits=sum(1<<v for v in region)
        pal=[j for j in O if j in s(cur,c)]
        raw=[sum(1<<b for b,v in enumerate(region) if cur[j]>>v&1) for j in pal]
        inner=p.normalize(raw,T[i],len(pal),[Q[i+1]])
        for q in inner[1:]:
            cur=[z&~bits for z in cur]
            for j,m in zip(pal,q):
                cur[j]|=sum(1<<v for b,v in enumerate(region) if m>>b&1)
            out.append(cur[:])
    return out

def observed(path):
    out=[]
    for f in path:
        a=tuple(tuple(sorted(s(f,c))) for c in [R]+RLEAF)
        if not out or out[-1]!=a:out.append(a)
    return out

def root_ops(path,start):
    proj=[(i,roots(f)) for i,f in enumerate(path) if i>=start and (i==start or roots(f)!=roots(path[i-1]))]
    edits=[(i,j,label,label in new) for (_,a),(i,b) in pairwise(proj)
           for j,(old,new) in enumerate(zip(a,b)) for label in old^new]
    assert len(edits)+1==len(proj)
    return proj,edits

def vary(O,real,ref,altrow):
    start,cut,gain=ref['root_frames'];x=ref['label']
    proj,edits=root_ops(real,start)
    assert edits[:2]==[(cut,0,x,False),(gain,2,x,True)]
    assert leaf(real[start],x)==SLEAF
    i=next(k for k,z in enumerate(edits) if z[1:]==(altrow,x,False))
    keep=edits[1:i]+edits[i+1:]
    rows=[]
    for pos in range(len(keep)+1):
        trial=[(cut,altrow,x,False)]+keep[:pos]+[(edits[i][0],0,x,False)]+keep[pos:]
        assert Counter(e[1:] for e in trial)==Counter(e[1:] for e in edits)
        route=[proj[0][1]]
        for _,j,l,add in trial:
            nxt=[x.copy() for x in route[-1]]
            assert (l in nxt[j])!=add
            if add:nxt[j].add(l)
            else:nxt[j].remove(l)
            route.append(nxt)
        assert route[-1]==proj[-1][1]
        tr=[]
        try:
            lift=p.lift_root_path(real[start],T,Q,route,O,tr)
        except p.ConstructionFailure:
            continue
        final=real[:start]+lift+region_finish(lift[-1],O)[1:]
        n=v.path_check(T,len(P),Q,[[a[j] for j in O] for a in final],[START[j] for j in O],END)
        assert n==1 and final[0]==real[0] and final[-1]==real[-1]
        assert [(j,l,add) for _,j,l,add in root_ops(final,start)[1]]==[q[1:] for q in trial]
        if observed(final)!=observed(real):continue
        receiver=ref['first_leaf']
        first=next(h for h in range(start,len(final)) if x in s(final[h],receiver))
        source_cut=next(h for h in range(start,len(final)) if x not in s(final[h],SOURCE))
        alternate_cut=next(h for h in range(start,len(final)) if x not in s(final[h],C[altrow]))
        root_receipt=next(h for h in range(start,len(final)) if x in s(final[h],R))
        if not alternate_cut<root_receipt<first<source_cut:continue
        assert leaf(final[alternate_cut-1],x)==SLEAF
        assert all(set(SLEAF)<=set(leaf(q,x)) for q in final[start:first+1])
        assert leaf(final[first],x)==SLEAF+[receiver]
        assert any(e['kind']=='fixed_root_clearance' and e['child']==R and e['x']==0 and e['y']==x for e in tr)
        rows.append(dict(insertion=pos,alternate_cut=alternate_cut,root_receipt=root_receipt,
                         leaf_write=first,old_source_cut=source_cut,
                         coverage_at_write=leaf(final[first],x),frames=len(final)))
    return rows

def observer_control():
    calls=[]
    def observe(f,event,arg):
        if event=='call' and f.f_code.co_name=='transfer' and f.f_code.co_filename==cover.__file__:
            b=f.f_back.f_locals
            calls.append((f.f_back.f_lineno,f.f_locals['x'],f.f_locals['j'],dict(b['goals']),dict(b['owners'])))
    sys.setprofile(observe)
    try:
        out=p.normalize(START,T,len(P),Q,O0,[])
    finally:
        sys.setprofile(None)
    assert out==full(START,O0)[0]
    c=[(line,x,j,goal[x],own[x]) for line,x,j,goal,own in calls if x==3]
    assert c==[(30,3,0,0,2)]
    return c

def rank(holders):
    for k in range(1,len(holders)+1):
        if any(set.union(*ss)==set(range(4)) for ss in combinations(holders,k)):return k
    raise AssertionError("uncovered root")

def rank_controls():
    counts=Counter()
    # A fixed exact sanity check on the general proof, not a frequency estimate.
    for miss in product(range(4),repeat=5):
        h=[set(range(4))-{r} for r in miss]
        if set.union(*h)!=set(range(4)):continue
        assert rank(h)==2
        counts['nonempty_partitions']+=1
        for x,r in enumerate(miss):
            anti=[a.copy() for a in h];anti[x].add(r)
            assert rank(anti)==1
            counts['receiver_first_rank1']+=1
            for j in set(range(4))-{r}:
                q=[a.copy() for a in h];q[x].remove(j)
                if set.union(*q)!=set(range(4)):continue
                assert rank(q)==2
                q[x].add(r)
                assert rank(q)==2
                counts['nonempty_release_gain_rank2']+=1
    assert counts=={'nonempty_partitions':1020,'receiver_first_rank1':5100,'nonempty_release_gain_rank2':15240}
    return counts

def work():
    stable=[]
    for O in permutations(P):
        real,cases=run(START,O)
        if not cases:continue
        assert len(cases)==1
        for donor in [1,3]:
            rows=vary(O,real,cases[0],donor)
            assert rows
            stable.append(dict(order=O,donor=donor,examples=rows,real_leaf=cases[0]['first_leaf_write'],real_source=cases[0]['root_frames'][1]))
    assert len(stable)==8
    assert [len(a["examples"]) for a in stable]==[6,5,5,4,6,5,5,4]
    assert all(row["frames"]==len(full(START,a["order"])[0]) for a in stable for row in a["examples"])
    return dict(cases=stable,stock_selector=observer_control(),rank_control=rank_controls())
if __name__=='__main__':print(json.dumps(work(),sort_keys=True))
