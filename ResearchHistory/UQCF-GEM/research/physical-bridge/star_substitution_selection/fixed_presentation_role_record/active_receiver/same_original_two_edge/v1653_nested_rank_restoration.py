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
    tree=p.TREES['E'];q=[2,3];N=p.layout(tree);Q,L=N[0];old=p.replace_role
    assert (Q,L)==(1,6)
    all_stats=Counter();arch=Counter();match={}
    for k in (4,5):
      for init in ('identity','reversal','cyclic'):
       for mode in ('compact','inflated'):
        start=p.initial(tree,k,q,init,mode)
        for O in permutations(range(k)):
          native=p.normalize(start,tree,k,q,order=O)
          trace=[];events=[]
          def wrap(cur,nodes,c,x,y,path):
              assert nodes==N
              a=len(path)-1
              ret=old(cur,nodes,c,x,y,path)
              events.append((c,x,y,a,len(path)-1))
              return ret
          p.replace_role=wrap
          try:
              path=p.normalize(start,tree,k,q,order=O,trace=trace)
          finally:
              p.replace_role=old
          assert path==native
          v.path_check(tree,k,q,path,start,p.canonical(tree,k,q,O))
          e=next(t['end'] for t in trace[::-1] if t['kind']=='child_normalization')
          assert all(p.coordinate(h,N[Q])==3 for h in path[e:])
          stats=Counter(calls=1,replacements=len(events))
          for i,(c,x,y,a,b) in enumerate(events):
             if c!=L:continue
             assert b-a==2
             assert row(path[a],L)=={x} and row(path[a+1],L)=={x,y} and row(path[b],L)=={y}
             outside=set(range(k))-row(path[a],Q)
             assert y in outside
             r=p.coordinate(path[a],N[0])
             if r==1:
                assert i and events[i-1][:3]==(Q,y,x) and events[i-1][4]==a
                aa=events[i-1][3]
                assert row(path[aa],L)=={x} and y in row(path[aa],Q)
                assert p.coordinate(path[aa],N[0])==p.coordinate(path[b],N[0])==2
                fixed=row(path[a],Q);post=[]
                for m in range(1,1<<k):
                    vals=[1 | ((1<<Q) if j in fixed else 0) | ((1<<L) if m>>j&1 else 0)
                          for j in range(k)]
                    valid=p.coordinate(vals,N[0])==2
                    assert valid==(not any(m>>j&1 for j in fixed))
                    if valid:post.append(m)
                assert len(post)==(1<<(k-3))-1
                stats['crosses']+=1
                stats['cross_receiver_unique' if k==4 else 'cross_receiver_multiple']+=1
                if O==tuple(range(k)) and k==5 and init=='reversal' and 'mode_'+mode not in match:
                    match['mode_'+mode]=dict(initial=start,leaf_before=sorted(row(path[a],L)),
                          Q_after=sorted(fixed),leaf_after=sorted(row(path[b],L)),
                          rank2_leaf_masks=post,case_points=[aa,a,b])
             else:
                assert r==2
                stats['fresh_leaf_relabels']+=1
          all_stats.update({f'K{k}_{tag}':n for tag,n in stats.items()})
          if O==tuple(range(k)):arch.update({f'K{k}_{tag}':n for tag,n in stats.items()})
    assert match['mode_compact']['leaf_before']==match['mode_inflated']['leaf_before']==[1]
    assert match['mode_compact']['leaf_after']==[3] and match['mode_inflated']['leaf_after']==[2]
    return dict(all_presentations=dict(all_stats),archive_identity_order=dict(arch),matched_five_roles=match)
if __name__=='__main__':
 print(json.dumps(check(),sort_keys=True))
