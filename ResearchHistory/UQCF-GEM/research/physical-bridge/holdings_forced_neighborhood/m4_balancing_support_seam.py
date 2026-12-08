"""Terminal-image obstruction for preparing the common balancing support."""
from collections import Counter
from itertools import combinations
import json
from m4_balanced_terminal_shape import m, P, K, cover, pin, geometry, freeze
pin("m4_balanced_terminal_shape.py","155df0a2bc5f406f1ac9f27048ee5b80a6b3c0b9")

def bit(s):
    return sum(1<<x for x in s)

def swaps(rows):
    S=set(rows)
    for a,b in combinations(K,2):
        x,y=1<<a,1<<b
        if all(bool(r&x)==bool(r&y) or (r^x^y) in S for r in rows):
            yield (a,b)

def admits_mixed_symmetry(table, j, u, v):
    fixed=set(table[:j]+table[j+1:])
    Pm=bit(P)
    for a in P:
     for b in K:
      if b in P:continue
      flip=(1<<a)|(1<<b)
      missing={r^flip for r in fixed if bool(r&(1<<a))!=bool(r&(1<<b)) and (r^flip) not in fixed}
      if len(missing)>1:continue
      if not missing:
        # Keeping the same support at j is an allowed preimage of the one-slot
        # payload in this algebraic over-approximation.
        return (a,b)
      x,=missing
      if x&(1<<u) and not x&(1<<v):
        return (a,b)
    return None

def run():
    outcomes={}
    for marker in (2,5):
        h=m.preparation(marker)|{"P":P}
        N=tuple(h)
        B=tuple(map(bit,h.values()))
        sc=list(swaps(B))
        assert sc==[(10,11),(12,13)]
        count=Counter()
        predecessors=0; second=0
        for t,s in ((10,11),(11,10),(12,13),(13,12)):
            i=B.index(1<<t)
            for x in range(1,1<<14):
                if not x&(1<<t) or x&(1<<s) or x==1<<t:continue
                Q=B[:i]+(x,)+B[i+1:]
                predecessors+=1
                for a,b in swaps(Q):
                    assert (a in P)==(b in P)
                    count[str((a,b))]+=1
                    for u,v in ((a,b),(b,a)):
                        j,=(k for k,r in enumerate(Q) if r&(1<<u) and not r&(1<<v))
                        assert admits_mixed_symmetry(Q,j,u,v) is None
                        second+=1
        # Positive generation-only control: three requests can make P from a singleton,
        # but this exact original output is not the required preparation.
        seed=m.preparation(marker)|{"P":frozenset({9})}
        args=m.case("M4","clone_sequence",14,[1]*len(N),9,
             [sorted(seed[n]) for n in N],
             {"operations":[[9,1],[8,12],[8,0]]})
        raw=m.produce(args)
        assert raw["status"]=="PASS" and not m.verify_record(args,raw)
        Pth=[dict(zip(N,map(frozenset,r))) for r in raw["path"]]
        assert P in Pth[-1].values() and Pth[-1] != h
        assert [f["after"] for f in raw["facts"]["clones"]]==[8,8,7]
        assert geometry(freeze(Pth[-1]))["trees"]==0
        outcomes[str(marker)]=dict(target_swaps=sc,predecessors=predecessors, two_step_symbolic_classes=second,
                                 predecessor_symmetries=count,
                                 generation_only_output={n:sorted(r) for n,r in Pth[-1].items()})
    assert outcomes["2"]["generation_only_output"]==outcomes["5"]["generation_only_output"]
    return outcomes
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))

