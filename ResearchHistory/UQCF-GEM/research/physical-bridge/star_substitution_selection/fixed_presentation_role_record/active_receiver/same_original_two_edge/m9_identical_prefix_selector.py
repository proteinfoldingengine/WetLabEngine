"""M9 receiver memory through parent support return; byte-pinned stock replay."""
import hashlib,json,subprocess,sys
from pathlib import Path
from unittest.mock import patch
d=Path(sys.argv[1]).resolve()
v=d.parent/'v16.53-four-child-boundary'
expected={d/'model.py':'a4a6407990c36084ab3b6e8e7da9022a4f9d63a8',
 d/'mechanisms.py':'ab3541cba29d5e1ebd4fe6c56128daf020c1a81f',
 d/'verifier.py':'e19999dfd46cd134d8191a59da7b8bf2cdb74b43',
 d/'inherited_binding.py':'528d40b034d670b1ace3c4d75d84d62df3cef923',
 v/'producer.py':'0501a1b32c0a660646ff95ecbb8a37a8f2e04b80',
 v/'feasibility.py':'9e995e21c9a477034a2fd4be615e28a2551b0bf9'}
for path,oid in expected.items():
    assert subprocess.check_output(['git','hash-object',str(path)],text=True).strip()==oid
sys.path.insert(0,str(d))
from mechanisms import native
from verifier import independent_guards,verify_record
from inherited_binding import PARENT,BASE
stock=subprocess.check_output
git_bytes={('git','show',PARENT+':'+BASE+name):(v/name).read_bytes()
           for name in ('producer.py','feasibility.py')}
def source_bytes(argv,*a,**kw):
    if tuple(argv) in git_bytes:
        assert not a and not kw
        return git_bytes[tuple(argv)]
    return stock(argv,*a,**kw)

from model import tau
from verifier import _primitive, verify_nested
from itertools import product
from inherited_binding import load_clearance

from math import comb
from itertools import product

def edit(a,b):
    changes=[(i,x,x in v) for i,(u,v) in enumerate(zip(a,b))
             for x in sorted(set(u)^set(v))]
    assert len(changes)==1
    return changes[0]

results=[]
with patch('subprocess.check_output',side_effect=source_bytes):
  for h,q,t,m in [(2,3,12,26),(2,4,29,69),(3,3,19,45),(3,4,55,143)]:
    cases=[independent_guards(h,q,2*comb(h+q-2,h),sh,1,'M9') for sh in (1,2)]
    A,B=cases
    assert A['identity'][:3]==B['identity'][:3]
    plan0,plan1=A['identity'][3],B['identity'][3]
    assert {k for k in plan0 if plan0[k]!=plan1[k]}=={'shift','target'}
    assert (plan0['shift'],plan1['shift'])==(1,2) and plan0['target']!=plan1['target']
    records=[native(c) for c in cases]
    for c,r in zip(cases,records):
        assert not (errors:=verify_record(c,r)),errors
    A,B=records
    assert A['nodes']==B['nodes'] and A['targets']==B['targets']
    assert A['path'][:t+1]==B['path'][:t+1]
    bounds=[r['facts']['parent_boundaries'] for r in records]
    assert bounds[0][:t+1]==bounds[1][:t+1] and bounds[0][t]==m
    assert A['nested_path'][:m+1]==B['nested_path'][:m+1]
    assert [x for x in A['facts']['clearance'] if x['end']<=m]==[x for x in B['facts']['clearance'] if x['end']<=m]
    assert A['path'][-1]!=B['path'][-1]
    arms=[]
    for r,b in zip(records,bounds):
        i,x,add=edit(*r['path'][t:t+2])
        assert i==1
        ch=r['nodes'][0][i]
        leaves=r['nodes'][ch]
        owned=lambda n:[r['nested_path'][n][v] for v in [ch,*leaves]]
        e=[e for e in r['facts']['clearance'] if e['start']==m]
        arms.append(dict(edit=[i,x,add],frames=[m,b[t+1]],leaf_trace=[owned(k) for k in range(m,b[t+1]+1)],clearance=e))
    assert arms[0]['edit']==[1,h,False] and arms[1]['edit']==[1,h+1,True]
    assert arms[0]['frames']==[m,m+3] and arms[1]['frames']==[m,m+1]
    assert arms[0]['leaf_trace'][0]==arms[1]['leaf_trace'][0]==[list(range(h+1)),*[[v] for v in range(h-1)],[h]]
    assert arms[0]['clearance']==[dict(child=A['nodes'][0][1],x=h,y=h-1,start=m,end=m+2)]
    assert arms[1]['clearance']==[]
    results.append(dict(h=h,q=q,complete_equal_parent_prefix=t,complete_equal_nested_prefix=m,
                        equal_prior_clearance_events=True,complete_verifier=True,arms=arms,
                        common_full_nested_state=A['nested_path'][m]))
print(json.dumps(results,sort_keys=True))
