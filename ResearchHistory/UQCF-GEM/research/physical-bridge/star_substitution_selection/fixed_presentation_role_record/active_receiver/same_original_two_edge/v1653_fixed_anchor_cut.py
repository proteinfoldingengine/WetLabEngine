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
def canonical_rank(rows):
    return min(m.bit_count() for m in range(1,16) if all(m&r for r in rows))
def kernel():
    t,R,*_=setup(range(4));kept=set()
    for x in range(1,16):
        for y in range(1,16):
            rows=(5,3,x,y)
            H=[1|sum(1<<i for i,m in zip(R,rows) if m>>j&1) for j in range(4)]
            rank=p.coordinate(H,R)
            assert rank==canonical_rank(rows)
            admissible=(x==8 and y in (2,4,6)) or (y==8 and x in (2,4,6))
            assert (rank==3)==admissible
            if admissible:kept.add((x,y))
    edges={a:sorted(b for b in kept if sum((x^y).bit_count() for x,y in zip(a,b))==1) for a in sorted(kept)}
    assert sum(map(len,edges.values()))==8
    assert min(sum((x^y).bit_count() for x,y in zip(a,b))
      for a in kept for b in kept if (a[0]==8)!=(b[0]==8))==4
    return [[list(a),edges[a]] for a in edges]
def test():
    C=Counter();G=Counter();J=Counter()
    for P in permutations(range(4)):
        t,R,s,r,z,A,B=setup(P)
        for O in permutations(range(4)):
            path=p.normalize(list(B),t,4,[3,2],order=list(O))
            v.path_check(t,4,[3,2],path,list(B),p.canonical(t,4,[3,2],list(O)))
            ranks=[p.coordinate(h,R) for h in path]
            def row(h,j):return sum(1<<k for k,a in enumerate(h) if a>>j&1)
            anchor=[(row(h,s),row(h,r)) for h in path]
            dest=[row(h,z) for h in path]
            assert (anchor[0],dest[0],ranks[0])==((5,3),8,3)
            at=next((i for i,b in enumerate(dest) if b!=8),None)
            if at is not None:
                before=any(a!=(5,3) for a in anchor[:at])
                ever=2 in ranks[:at+1]
                assert before or ever
                C[(before,ever,ranks[at-1],ranks[at])]+=1
            else:C[("no departure",)]+=1
            gain=next((i for i in range(1,len(dest)) if not dest[i-1]&4 and dest[i]&4),None)
            if gain is not None:
                before=any(a!=(5,3) for a in anchor[:gain])
                ever=2 in ranks[:gain+1]
                assert before or ever
                G[(before,ever,ranks[gain-1],ranks[gain])]+=1
                if (ranks[gain-1],ranks[gain])==(3,2):
                    k=next(i for i in range(gain+1,len(path)) if ranks[i]==3)
                    s_held=not any(not a[0]&4 for a in anchor[gain:k+1])
                    z_held=all(d&4 for d in dest[gain:k+1])
                    J[(s_held,z_held)]+=1
            else:G[("no gain",)]+=1
    assert C=={(False,True,2,2):48,(False,True,3,2):144,(True,True,2,2):300,
               (True,True,3,2):48,("no departure",):36}
    assert sum(G.values())==576 and J=={(False,False):38,(False,True):28,(True,False):30}
    def pack(C):return {str(k):v for k,v in C.items()}
    return dict(first_departure=pack(C),first_gain=pack(G),rank_restore_custody=pack(J))
if __name__=="__main__":
    print(json.dumps(dict(fixed_anchor_kernel=kernel(),stock=test()),sort_keys=True))
