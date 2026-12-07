from itertools import permutations
from collections import Counter
import hashlib,json,sys
from pathlib import Path
ROOT=next(p for p in Path(__file__).resolve().parents if (p/"demos/v16.53-four-child-boundary").is_dir())
ARCH=ROOT/"demos/v16.53-four-child-boundary"
pins={"producer.py":"0501a1b32c0a660646ff95ecbb8a37a8f2e04b80","verifier.py":"54e23706c170d0bb82c1b78161290145b6b99af7","cover.py":"7680cbacb22eac984f5377ad0b679e95b4632785","coverage.py":"e90576a0285357f62ca2f9d9cac872b2a226e823","feasibility.py":"9e995e21c9a477034a2fd4be615e28a2551b0bf9"}
for name,oid in pins.items():
    raw=(ARCH/name).read_bytes();assert hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==oid
sys.path.insert(0,str(ARCH))
import producer as p,verifier as v

def setup(P):
 t=tuple(p.B if i==1 else p.L for i in P);n=p.layout(t);r=n[0][P.index(1)]
 tr={0:0,3:r+1,4:r+2,**{[1,2,5,6][j]:n[0][P.index(j)] for j in range(4)}}
 h=lambda z:tuple(sum(1<<w for u,w in tr.items() if m>>u&1) for m in z)
 return t,n[0],tr[1],r,tr[6],h([15,53,1,65]),h([15,53,3,65])
def witness_pairs(rows):
    return {(x,y):tuple(i for i,a in enumerate(rows) if not a&((1<<x)|(1<<y)))
            for x in range(4) for y in range(x+1,4)}
def exhaustive():
    data=((1,3,2,8),(5,3,2,8))
    def search(first):
        seen=set();maximal=[];todo=[first]
        while todo:
            st=todo.pop()
            if st in seen:continue
            seen.add(st);nxt=[]
            pairs=witness_pairs(st);assert all(pairs.values()) and rank(st)==3
            for i,row in enumerate(st):
                for x in range(4):
                    if row>>x&1:continue
                    go=st[:i]+(row|(1<<x),)+st[i+1:]
                    allowed=not any(x in pair and w==(i,) for pair,w in pairs.items())
                    assert allowed==(rank(go)==3)
                    if allowed:nxt.append(go)
            if not nxt:maximal.append(st)
            todo.extend(nxt)
        return dict(reachable=len(seen),maximal=sorted(maximal),
            receiver_binary_gain_counts=sum(bool(a[1]&4) for a in maximal),
            exterior_gain_counts=sum(bool(a[3]&4) for a in maximal))
    def row_rank(a):
        return min(mask.bit_count() for mask in range(1,16) if all(mask&row for row in a))
    t,R,*_=setup((0,1,2,3))
    def using_stock(a):
        byrole=[1|sum(1<<i for i,row in zip(R,a) if row>>x&1) for x in range(4)]
        r=p.coordinate(byrole,R);assert r==row_rank(a);return r
    rank=using_stock
    out=[search(start) for start in data]
    assert [x["reachable"] for x in out]==[17,5] and [len(x["maximal"]) for x in out]==[4,2]
    assert [x["exterior_gain_counts"] for x in out]==[1,0]
    assert [x["receiver_binary_gain_counts"] for x in out]==[3,1]
    assert out[0]["maximal"][0]==(1,15,2,12)
    return out

def test():
 C=Counter();actual=Counter();event=Counter()
 for P in permutations(range(4)):
  t,R,s,r,z,A,B=setup(P)
  for O in permutations(range(4)):
   paths=[]
   for arm,h in enumerate([A,B]):
    path=p.normalize(list(h),t,4,[3,2],order=list(O))
    end=p.canonical(t,4,[3,2],list(O))
    v.path_check(t,4,[3,2],path,list(h),end)
    ranks=[p.coordinate(g,R) for g in path]
    k=ranks.index(2)
    assert ranks[0]==ranks[-1]==3 and all(x==3 for x in ranks[:k]) and all(x in (2,3) for x in ranks)
    # First actual site-z role2 gain, anywhere in stock path after start.
    at=next((i for i in range(1,len(path)) if not path[i-1][2]>>z&1 and path[i][2]>>z&1),None)
    actual[arm,None if at is None else (ranks[at-1],ranks[at])]+=1
    paths.append((path,ranks,k))
   C[tuple(g[2] for g in paths)]+=1
   if P[:2]==(0,1):
    # The receiver gains x in phase-one only in the absent arm.
    path,ranks,_=paths[0]
    i=next(i for i in range(1,len(path)) if not path[i-1][2]>>r&1 and path[i][2]>>r&1)
    event[ranks[i-1],ranks[i]]+=1
 assert actual[0,(3,3)]==120 and actual[1,(3,3)]==0 and actual[1,(3,2)]==96
 assert event=={(3,3):48}
 print(json.dumps(dict(exact_rank_closure=exhaustive(),first_exterior_role2_gain=sorted([(arm,list(g) if g else None,n) for (arm,g),n in actual.items()],key=lambda r:(r[0],r[1] or [])),matched_stock_pairs=sum(C.values()),early_binary_gains_stay_rank3=48),sort_keys=True))
test()
