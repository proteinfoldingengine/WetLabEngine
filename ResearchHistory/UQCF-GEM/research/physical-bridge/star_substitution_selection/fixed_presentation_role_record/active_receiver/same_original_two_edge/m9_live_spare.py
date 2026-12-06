"""Matched M9 inputs, with portable byte-exact inherited-file replay."""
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
starts=[]
with patch('subprocess.check_output',side_effect=source_bytes):
  for shift,y,at,cut,begin,end in [(2,4,78,80,144,146),(4,5,62,64,118,120)]:
    c=independent_guards(2,4,12,shift,1,'M9')
    r=native(c)
    errs=verify_record(c,r);assert not errs,errs
    root=r['nodes'][0];child=root[6]; L=r['nodes'][child]
    P=r['path']; N=r['nested_path']; b=r['facts']['parent_boundaries']
    starts.append(P[0])
    assert (b[cut],b[cut+1])==(begin,end+1)
    assert any(e==dict(child=child,x=3,y=y,start=begin,end=end) for e in r['facts']['clearance'])
    proj=lambda t:[N[t][j] for j in [child,*L]]
    assert proj(b[at])==[[2,3],[2],[3]]
    assert proj(b[at+1])==proj(b[cut])==[[2,3,y],[2],[3]]
    assert proj(begin+1)==[[2,3,y],[2],[3,y]]
    assert proj(end)==[[2,3,y],[2],[y]]
    assert proj(end+1)==[[2,y],[2],[y]]
    assert P[cut][6]==[2,3,y] and P[cut+1][6]==[2,y]
    assert P[at][6]==[2,3] and P[at+1][6]==[2,3,y]
    arms.append(dict(shift=shift,arrived=y,parent_arrival=at,parent_withdrawal=cut,
                     nested_clearance=[begin,end],leaf_write=[3,y],full_verifier=True))
assert starts[0]==starts[1]
print(json.dumps(dict(arms=arms,same_full_initial_parent=True),sort_keys=True))
