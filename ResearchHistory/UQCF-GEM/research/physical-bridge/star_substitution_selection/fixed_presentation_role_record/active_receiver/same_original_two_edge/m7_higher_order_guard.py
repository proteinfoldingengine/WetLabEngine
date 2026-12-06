"""M7 nonisomorphic matched-pair cover guard, with original stock and independent exact covers."""
from pathlib import Path
from itertools import combinations,permutations
from collections import Counter,defaultdict
import json, subprocess,sys
d=Path(sys.argv[1]).resolve()
expected={'model.py':'a4a6407990c36084ab3b6e8e7da9022a4f9d63a8',
          'mechanisms.py':'ab3541cba29d5e1ebd4fe6c56128daf020c1a81f',
          'verifier.py':'e19999dfd46cd134d8191a59da7b8bf2cdb74b43'}
for n,oid in expected.items():
    assert subprocess.check_output(['git','hash-object',str(d/n)],text=True).strip()==oid
sys.path.insert(0,str(d))
from mechanisms import splitting
from verifier import item,verify_record,_primitive
from model import state
A=[[1,6],[1,7],[0,2],[2,3],[2,4,5],[0,3]]
B=[[1,6],[1,7],[3,4],[2,3],[2,4,5],[0,3]]
p=dict(a=[2,2,2,2,3,2],k=13)
def gram(V):
    return [[len(set(a)&set(b)) for a in V] for b in V]
def support(V):
    return Counter(tuple(j for j,row in enumerate(V) if x in row)
                   for x in sorted(set().union(*map(set,V))))
def covers(V):
    U=sorted(set().union(*map(set,V)))
    for n in range(1,len(U)+1):
        C=[c for c in combinations(U,n) if all(set(row).intersection(c) for row in V)]
        if C:return n,C
def augment(V,i,x):
    assert x not in V[i]
    return [sorted([*r,x]) if j==i else r for j,r in enumerate(V)]
assert gram(A)==gram(B) and A[:2]==B[:2]
assert set().union(*map(set,A))==set().union(*map(set,B))==set(range(8))
a,b=support(A),support(B)
assert [k for k in a if len(k)>2]==[(2,3,4)] and [k for k in b if len(k)>2]==[(2,3,5)]
for order in permutations(range(6)):
    shifted=Counter({tuple(sorted(order[i] for i in I)):n for I,n in a.items()})
    assert shifted!=b
assert covers(A)[0]==covers(B)[0]==3
frozen=[]
for i in (4,5):
    P,Q=[augment(X,i,1) for X in (A,B)]
    assert A[i]==B[i] and gram(P)==gram(Q)
    claim=[(3,2),(2,3)][i-4]
    rec=[]
    for old,new,want in zip((A,B),(P,Q),claim):
        err,val=_primitive([state(old),state(new)],p,3,4)
        actual,winners=covers(new)
        assert actual==want and val==[3,want]
        assert err==(['lower hitting guard'] if want==2 else [])
        rec.append(dict(min_cover=actual,all_minimum_covers=winners,guard_message=err))
    frozen.append(dict(row=i,label=1,verifier_candidate_not_full_stock=True,matched_post_graph=gram(P),arms=rec))

counts=Counter();fixed=[]
for phi in permutations(range(5)):
    transform=lambda x:phi[x] if x<5 else x
    tables=[[sorted(transform(x) for x in r) for r in V] for V in (A,B)]
    # Rank-based legality is unchanged by relabeling the whole paired experiment.
    for s,V in enumerate(tables):
      for idx in (4,5):
        C=augment(V,idx,transform(1))
        want=[(3,2),(2,3)][idx-4][s]
        e,val=_primitive([state(V),state(C)],p,3,4)
        assert val==[3,want] and e==(['lower hitting guard'] if want==2 else [])
    occ=[]
    for arm,V in enumerate(tables):
        c=item('M7','split_path',13,p['a'],4,V,{})
        r=splitting(c)
        assert not (err:=verify_record(c,r)),err
        assert r['path'][:3]==r['facts']['left_path'][:3]
        [event,*_]=r['facts']['left_splits']
        occ.append(event['choice'][1]==0)
        if phi==tuple(range(5)):
            assert event['choice']==([0,2,8] if arm==0 else [1,0,8])
            fixed.append(dict(arm=arm,event=event,actual_prefix=r['path'][:3]))
    counts[''.join('R' if x else '-' for x in occ)]+=1
assert counts=={'--':84,'RR':24,'-R':6,'R-':6}
print(json.dumps(dict(initial=[A,B],initial_weighted=gram(A),guard_trials=frozen,
                      global_row_label_isomorphism=False,exact_stock_verified=240,
                      priority_census=counts,reference_stock=fixed),sort_keys=True))
