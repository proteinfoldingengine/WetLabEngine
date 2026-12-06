"""Replay M7 split-path, neither split-local nor an externally selected event."""
from pathlib import Path
from itertools import combinations, product, permutations
from collections import Counter
import json, subprocess,sys
d=Path(sys.argv[1]).resolve()
expected={'model.py':'a4a6407990c36084ab3b6e8e7da9022a4f9d63a8',
          'mechanisms.py':'ab3541cba29d5e1ebd4fe6c56128daf020c1a81f',
          'verifier.py':'e19999dfd46cd134d8191a59da7b8bf2cdb74b43'}
for n,oid in expected.items():
    assert subprocess.check_output(['git','hash-object',str(d/n)],text=True).strip()==oid
sys.path.insert(0,str(d))
from mechanisms import splitting, splitting_route
from verifier import item,verify_record

def frozen_predict(rows,k):
    occupied=set().union(*map(set,rows))
    first_holder_moves=[(x,i) for x in sorted(occupied)
                        for i in [j for j,r in enumerate(rows) if x in r][:-1]]
    spares=iter(sorted(set(range(k))-occupied))
    return [dict(choice=[x,i,next(spares)],start=2*j,end=2*j+2)
            for j,(x,i) in enumerate(first_holder_moves)]

arms=[]
for order in permutations(range(4)):
    receiver=order.index(0)
    pair=[[[0,1],source,[3],[4]] for source in [[0,2],[2,3]]]
    assert pair[0][0]==pair[1][0] and all(pair[0][i]==pair[1][i] for i in [0,2,3])
    assert set(pair[0][1])^set(pair[1][1])=={0,3}
    for mode,raw in enumerate(pair):
      rows=[raw[i] for i in order]
      assert set().union(*map(set,rows))==set(range(5))
      assert sorted(Counter(x for v in rows for x in v).values())==[1,1,1,1,2]
      c=item('M7','split_path',6,[len(v) for v in rows],4,rows,{})
      r=splitting(c)
      assert not (errors:=verify_record(c,r)),errors
      assert r['facts']['layers']==[]
      [event]=r['facts']['left_splits']
      assert [event]==frozen_predict(rows,6)
      x,i,y=event['choice']; assert [x,y]==[0 if mode==0 else 3,5]
      assert i==min(j for j,v in enumerate(rows) if x in v)
      assert r['path'][:3]==r['facts']['left_path'][:3] and r['tau'][:3]==[3,3,4]
      assert r['path'][-1]==[[5-x for x in sorted(v,reverse=True)] for v in rows]
      got=[p[receiver] for p in r['path'][:3]]
      want=[[0,1],[0,1,5],[1,5]] if mode==0 and order.index(0)<order.index(1) else [[0,1]]*3
      assert got==want
      arms.append(dict(order=order,source=raw[1],receiver_slot=receiver,receiver_trace=got,
                       actual_event=event,full_verifier=True,no_clipping=True))
rename_checks=0
for phi in permutations(range(6)):
    for raw,x,i in (([[0,1],[0,2],[3],[4]],0,0),([[0,1],[2,3],[3],[4]],3,1)):
        rows=[sorted(phi[z] for z in r) for r in raw]
        c=item('M7','split_path',6,[2,2,1,1],4,rows,{})
        out=splitting(c)
        assert not (errors:=verify_record(c,out)),errors
        assert out['facts']['layers']==[]
        assert out['facts']['left_splits']==[dict(choice=[phi[x],i,phi[5]],start=0,end=2)]
        assert out['path'][:3]==out['facts']['left_path'][:3]
        rename_checks+=1
assert rename_checks==1440
assert sum(a['receiver_trace'][0]!=a['receiver_trace'][-1] for a in arms)==12
comparisons=0
for rows in product(list(combinations(range(4),2)),repeat=3):
    a=[2]*len(rows);k=sum(a);_,events=splitting_route(rows,dict(a=a,k=k))
    assert events==frozen_predict(rows,k)
    comparisons+=1
assert comparisons==216
print(json.dumps(dict(arms=arms,frozen_prediction_comparisons=comparisons,numeric_renaming_full_runs=rename_checks),sort_keys=True))
