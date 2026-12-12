"""Test the parent-wise trigger count against all loss edges and against interleaved histories."""
from collections import defaultdict
import allocations
import model_run as w

def multiple_parents():
    from experiment import freeze
    rows={};groups=[]
    for i,name in enumerate(('L','J')):
        labels=[3*i+x for x in range(3)]
        children=tuple(w.star(name+str(j),[x,x],rows) for j,x in enumerate(labels))
        for j in (1,2):rows[name+str(j)]=rows[name+str(j)]|{labels[0]}
        rows[name]=frozenset(labels)
        groups.append((name,children))
    tree=('T',tuple(groups));rows['T']=frozenset(range(6))
    words=0;by_histogram=defaultdict(set);height=set()
    def explore(raw,histogram):
        nonlocal words
        res=w.run(tree,raw)
        q=res['profile']
        assert (q['L']-1,q['J']-1)==histogram
        by_histogram[histogram].add(freeze(res['end']));words+=1
        height.add(max(q.values()))
        for site,x,new,rec in w.cuts(tree,raw):
            assert rec['trigger'] and rec['tau_after']==rec['tau_before']+1
            updated=list(histogram);updated['LJ'.index(site[0])]+=1
            explore(new,tuple(updated))
    explore(rows,(0,0))
    assert words==65 and len(by_histogram)==9 and all(len(s)==1 for s in by_histogram.values())
    assert len(set.union(*by_histogram.values()))==9
    return dict(histories_including_prefixes=words,distinct_parent_histograms=len(by_histogram),
                distinct_full_endpoints=9,same_global_height_for_single_left_or_right_loss=True,
                scalar_heights_seen=sorted(height))

def all_prior_losses(out):
    from experiment import freeze,save
    states,ends,edges=allocations.enumerate_states(3,3)
    outer,_=w.fixture();tree=outer[1][0]
    names=('U','V','R')
    normal={};initials={};records=[];canonical={}
    for state in states:
        count,board=state
        raw={'H':frozenset(range(6))}
        for i,n in enumerate(names):
            raw[n]=frozenset([3+i]+[x for x in range(3) if board[i]&(1<<x)])
            entries=[x for x in range(3) for _ in range(count[i][x])]+[i+3]
            for j,x in enumerate(entries):raw[n+'.'+str(j)]=frozenset([x])
        res=w.run(tree,raw)
        profile=tuple(res['profile'].items());f=freeze(res['end'])
        if profile not in canonical:
            assert not w.cuts(tree,res['end']) and w.run(tree,res['end'])['end']==res['end']
            canonical[profile]=f
        assert canonical[profile]==f
        normal[state]=(profile,f)
        initials[state]=raw
    assert len(set(canonical.values()))==len(canonical)
    n_changed=0;n_same=0
    for s in states:
        p,e=normal[s]
        available={(n,x):(u,r) for n,x,u,r in w.cuts(tree,initials[s])}
        for op,t in allocations.moves(s):
            if op[0]!='loss':continue
            _,i,x=op;u,r=available.pop((names[i],x));assert u==initials[t]
            q,f=normal[t]
            delta={v:b-a for (v,a),(z,b) in zip(p,q) if a!=b}
            assert delta==({'H':1} if r['trigger'] else {})
            assert (e!=f)==r['trigger']
            n_changed+=e!=f;n_same+=e==f
            records.append(dict(start=s,loss=op,target=t,trigger=r['trigger'],canonical_endpoint_changed=e!=f))
        assert not available
    assert n_changed+n_same==1944
    save(out,'normal_form_census.json.gz',records)
    return dict(states=len(states),loss_edges=n_same+n_changed,changed_full_endpoints=n_changed,
                identical_full_endpoints=n_same,distinct_profiles=len(canonical),quiescent_normal_forms=len(canonical))
