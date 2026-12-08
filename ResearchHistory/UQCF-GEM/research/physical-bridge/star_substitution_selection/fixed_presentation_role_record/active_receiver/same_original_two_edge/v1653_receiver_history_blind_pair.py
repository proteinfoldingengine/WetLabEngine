import hashlib,json,sys
from collections import Counter
from itertools import permutations
from pathlib import Path
ROOT=next(p for p in Path(__file__).resolve().parents if (p/"demos/v16.53-four-child-boundary").is_dir())
ARCH=ROOT/"demos/v16.53-four-child-boundary"
PINS={"producer.py":"0501a1b32c0a660646ff95ecbb8a37a8f2e04b80","verifier.py":"54e23706c170d0bb82c1b78161290145b6b99af7","cover.py":"7680cbacb22eac984f5377ad0b679e95b4632785","coverage.py":"e90576a0285357f62ca2f9d9cac872b2a226e823","feasibility.py":"9e995e21c9a477034a2fd4be615e28a2551b0bf9"}
for n,h in PINS.items():
    b=(ARCH/n).read_bytes()
    assert hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==h,n
sys.path.insert(0,str(ARCH))
import producer as p,verifier as v
def row(h,c):
    return {j for j,z in enumerate(h) if z>>c&1}
def check():
  T=p.TREES['E'];q=[2,3];k=5;N=p.layout(T);Q,L=N[0];old=p.replace_role
  A=p.initial(T,k,q,'identity','compact')
  def flip(x):return [x[0],x[1],x[4],x[3],x[2]]
  B=flip(A)
  assert A==[15,19,35,65,1] and B==[15,19,1,65,35]
  assert row(A,L)==row(B,L)=={3}
  def run(h,O):
    calls=[]
    def log(cur,n,c,x,y,path):
      a=len(path)-1
      ret=old(cur,n,c,x,y,path)
      calls.append((c,x,y,a,len(path)-1))
      return ret
    plain=p.normalize(h,T,k,q,order=O)
    p.replace_role=log
    try: raw=p.normalize(h,T,k,q,order=O)
    finally:p.replace_role=old
    assert plain==raw
    v.path_check(T,k,q,raw,h,p.canonical(T,k,q,O))
    cross=next(((j,c) for j,c in enumerate(calls) if c[0]==L and p.coordinate(raw[c[3]],N[0])==1),None)
    if cross is None:return raw,None
    j,rec=cross;c,x,y,a,b=rec
    assert j and calls[j-1][:3]==(Q,y,x) and calls[j-1][4]==a
    assert row(raw[a+1],L)-row(raw[a],L)=={y}
    rawprefix=raw[:a+1]
    # Give the analyst exact primitive ticks plus all columns held by L and both ranks.
    view=[(tuple((i,s[i]) for i in sorted(row(s,L))),
           p.coordinate(s,N[0]),p.coordinate(s,N[Q])) for s in rawprefix]
    return raw,(a,y,view,calls[j-1][3])
  counts=Counter();witness={}
  for O in permutations(range(k)):
    a,ac=run(A,O);b,bc=run(B,O)
    assert a[-1]==b[-1]
    if ac is None or bc is None:
      counts["missing_either_cross"]+=1
      continue
    counts["both_cross"]+=1
    i,y,V,ai=ac;j,z,W,bj=bc
    if a[i]==b[j]:
      counts["same_pause"]+=1
      if y!=z:
        counts["same_pause_different_writes"]+=1
        if V==W:
          counts["same_ticked_view"]+=1
          assert i==j
          if a[:i+1]==[flip(s) for s in b[:j+1]]:
            counts["full_prefix_equivariant"]+=1
    if O==(0,1,3,4,2):
      assert i==j==14 and ai==bj==10 and V==W and y==2 and z==4
      assert a[:17]==[flip(s) for s in b[:17]]
      assert [v.profile_check(T,k,s) for s in a[:15]]==[v.profile_check(T,k,s) for s in b[:15]]
      assert all(row(s,L)=={3} for s in a[:15]+b[:15])
      assert a[i]==b[j]==[15,19,1,99,1] and a[-1]==b[-1]==[15,19,1,35,65]
      witness=dict(order=O,first_write_labels=[y,z],common_view=V,first_cross_begins_at=[ai,bj],
         prior_step_count=[i,j],stock_first_states=[A,B],common_current=a[i],common_final=a[-1],
         first_write_states=[a[i+1],b[j+1]],before_source_cross=[a[ai],b[bj]],
         prefixes=[a[:i+1],b[:j+1]])
  assert counts=={"missing_either_cross":48,"both_cross":72,"same_pause":40,
                  "same_pause_different_writes":24,"same_ticked_view":12,"full_prefix_equivariant":12}
  assert witness
  return dict(all_paired_calls=120,counts=dict(counts),witness=witness)
if __name__=="__main__":
 print(json.dumps(check(),sort_keys=True))
