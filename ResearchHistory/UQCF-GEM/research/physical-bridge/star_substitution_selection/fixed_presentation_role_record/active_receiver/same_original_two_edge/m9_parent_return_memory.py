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

arms=[]
with patch('subprocess.check_output',side_effect=source_bytes):
  for rev,shift,restore,at,first in [(0,5,37,43,3),(1,1,27,33,2)]:
    c=independent_guards(2,3,6,shift,rev,'M9')
    r=native(c)
    assert not (errors:=verify_record(c,r)),errors
    P,N=r['path'],r['nested_path']
    b=r['facts']['parent_boundaries']
    i=4; ch=r['nodes'][0][i]; L=r['nodes'][ch]
    assert (ch,L)==(13,[14,15])
    entire=[N[t] for t in b]
    owned=lambda f:(P[f][i],*[entire[f][j] for j in L])
    full=list(range(5))
    assert owned(0)==(full,[0],[1])
    depart=next(t for t,v in enumerate(P) if v[i]!=full)
    assert (depart,restore)==((5,37) if first==3 else (3,27))
    assert all(P[t][i]!=full for t in range(depart,restore))
    assert all(owned(t)==(full,[first],[4]) for t in range(restore,at+1))
    assert [P[t][i] for t in range(at,at+4)]==[full,[0,1,3,4],[0,1,4],[0,1]]
    events={e['start']:e for e in r['facts']['clearance']}
    e=events.get(b[at])
    if first==3:
      assert e is None and b[at+1]==b[at]+1
      assert owned(at+1)==([0,1,3,4],[3],[4])
    else:
      assert e==dict(child=13,x=2,y=0,start=61,end=63)
      assert (b[at],b[at+1])==(61,64)
      assert [N[t][14] for t in range(61,65)]==[[2],[0,2],[0],[0]]
      assert owned(at+1)==([0,1,3,4],[0],[4])
    assert owned(at+2)==([0,1,4],[0],[4])
    assert owned(at+3)==([0,1],[0],[1])
    arms.append(dict(reversal=rev,shift=shift,initial_full_nested=entire[0],
      full_parent_at_probe=P[at],restored_at=restore,probe_at=at,
      prior_leaf_value=first,clearance=e,post_probe_local=owned(at+1),
      common_local_next=owned(at+2),common_local_after_3_withdrawals=owned(at+3)))
assert arms[0]['initial_full_nested']==arms[1]['initial_full_nested']
assert arms[0]['full_parent_at_probe']!=arms[1]['full_parent_at_probe']
print(json.dumps(dict(arms=arms,source_origin_read=False,local_parent_restored=True,
   full_verifier=True,whole_parent_at_probe_equal=False),sort_keys=True))
