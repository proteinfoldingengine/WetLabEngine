"""Replay only unchanged M5 balancing, without intractable generic tau at k=36."""
import collections,itertools,json,math,subprocess,sys
from pathlib import Path
f=Path(sys.argv[1]).resolve()
for n,h in {'mechanisms.py':'ab3541cba29d5e1ebd4fe6c56128daf020c1a81f','model.py':'a4a6407990c36084ab3b6e8e7da9022a4f9d63a8'}.items():
    assert subprocess.check_output(['git','hash-object',str(f/n)],text=True).strip()==h
sys.path.insert(0,str(f))
from mechanisms import group_parts,group_core,balance_route

def components(rows):
    triples={e for e in rows if len(e)==3}
    V=set().union(*triples); groups=[]
    while V:
        Q={next(iter(V))}
        while True:
            R=Q.union(*(e for e in triples if e&Q))
            if R==Q:break
            Q=R
        groups.append(frozenset(Q)); V-=Q
    assert triples=={frozenset(e) for Q in groups for e in itertools.combinations(Q,3)}
    return groups

def closure(arcs):
    for L in range(3,6):
        for ring in itertools.permutations(range(5),L):
            if all((ring[i-1],u) in arcs for i,u in enumerate(ring)):
                return True
    return False

def run(order):
    sizes=[(3,7,7,7,12)[i] for i in order]
    gs=group_parts(sizes)
    ref=group_parts([3,7,7,7,12])
    take={a:b for j,G in enumerate(gs) for a,b in zip(sorted(G),sorted(ref[order[j]]))}
    decoded=lambda rows:[frozenset(take[x] for x in e) for e in rows]
    start=group_core(gs,3,False)
    assert set(decoded(start))==set(group_core(ref,3,False)) and len(start)==326
    path,recs=balance_route(start,{'h':3,'k':36,'form':'module','sizes':sizes})
    final=recs[-1]['end']
    G=[set(q) for q in gs]
    history=collections.Counter(); labels=[]
    for r in recs:
        i,j,u=(r[k] for k in ('source','destination','label'))
        basis=group_core([b-{u} for b in G],3,False)
        assert sum(len(b-{u})-2 for b in G)==25
        backbone=set(basis)
        for w in path[r['start']:r['end']+1]:
            assert min(map(len,w))>=3 and backbone<=set(w)
            assert all(e in backbone or u in e for e in w)
        G[i].remove(u);G[j].add(u)
        assert set(group_core(G,3,False))=={e for e in path[r['end']] if len(e)==3}
        assert all(len(e)==3 or len(e)==36 for e in path[r['end']])
        labels.append(take[u]);history[order[i],order[j]]+=1
    end=components(decoded(path[final]))
    config=sorted(((sum(len(a&b) for a,b in zip(ref,B)),B)
                   for B in itertools.permutations(end)),key=lambda x:x[0],reverse=True)
    score,aligned=config[0]; second=config[1][0];assert score>second
    flow=collections.Counter({(i,j):len(a&b) for i,a in enumerate(ref)
                              for j,b in enumerate(aligned) if i!=j and a&b})
    net=lambda counts: {(i,j):n-counts[j,i] for (i,j),n in counts.items() if n>counts[j,i]}
    ser=lambda x: sorted((chr(65+i),chr(65+j),n) for (i,j),n in x.items())
    return dict(moves=len(recs),distinct_movers=len(set(labels)),before_rename=final,
                fully_returned_edits=len(path)-1, alignment=[score,second],
                historical_net=ser(net(history)),retained_net=ser(net(flow)),
                cycle=closure(net(flow))),path[-1]
front,A=run(list(range(5)))
back,B=run(list(reversed(range(5))))
assert front['before_rename']==4898 and front['moves']==front['distinct_movers']==11
assert front['historical_net']==front['retained_net']==[('A','D',1),('B','A',1),('D','B',1),('E','A',4)]
assert front['alignment']==[25,23] and front['cycle']
assert back['before_rename']==4910 and not back['cycle']
assert A==B
print(json.dumps({'forward':front,'reverse':back,'same_canonical_table':True},sort_keys=True))
