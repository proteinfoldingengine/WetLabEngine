"""Pinned stock relay and common-source row reset; pure-state lift controls."""
from collections import Counter
from itertools import permutations
import json
from m4_balanced_terminal_shape import m,P,K,pin,stock,geometry,freeze

pin("m4_balanced_terminal_shape.py","155df0a2bc5f406f1ac9f27048ee5b80a6b3c0b9")

def run():
    timing=Counter()
    ref={}
    for w in (10,11):
      for order in permutations(("W","X","Z")):
       for L in (K,tuple((3+5*i)%14 for i in K)):
        for order_yp in (("Y","P"),("P","Y")):
          paths={}; facts={}
          for z in (2,5):
            h=m.preparation(z)|{"P":P}
            ns=tuple(n for n in h if n not in order+order_yp)+order+order_yp
            C,F=stock(h,[(8,9),(9,w),(0,8),(8,1)],ns,L,False)
            paths[z],facts[z]=C,F
            assert [f["end"] for f in F[:3]]==[1,6,12]
            assert F[3]["start"]==12 and F[3]["end"] in (16,18)
            b,a=C[12],C[-1]
            slots=[n for n in ns if 8 in b[n] and 1 not in b[n]]
            ds={(s-{1})|{8} for s in b.values() if 1 in s and 8 not in s}
            assert slots==list(order_yp) and ds=={frozenset((8,2)),frozenset((8,5))}
            assert set(a[n] for n in slots)==ds and all(a[n]==b[n] for n in ns if n not in slots)
            pre,post=geometry(freeze(b)),geometry(freeze(a))
            assert pre["trees"]==2 and post["trees"]==1 and pre["codes"]==post["codes"]
            assert post["signature"]=={2:[1,1],5:[0,2]}[z]
          S,T=(paths[z][-1] for z in (2,5))
          diff,=(n for n in ns if S[n]!=T[n])
          assert diff in ("W","X","Z") and S[diff]=={0,2} and T[diff]=={0,5}
          assert [n for n in ns if paths[2][12][n]!=paths[5][12][n]]==[diff,"Y"]
          for z in (2,5):
            b=paths[z][12]
            assert not b[diff] & {1,8}
            assert all(t[diff]==b[diff] for t in paths[z][12:])
          ends=tuple(len(paths[z])-1 for z in (2,5))
          assert sorted(ends)==[16,18]
          timing[str((diff,ends))]+=1
          if order==("W","X","Z") and L==K and order_yp==("Y","P"):
            ref[str(w)]=dict(receiver=diff,Y=sorted(S["Y"]),P=sorted(S["P"]),
                  paths=ends,signatures={str(z):geometry(freeze(paths[z][-1]))["signature"] for z in (2,5)})
    # Represent pure amplitudes as unnormalized signed integers; the missing common factor is 1/sqrt(2).
    # The second tensor coordinate contains all non-receiver degrees of freedom.
    def reduced(v):
        return tuple(tuple(sum(a*b for (q,e),a in v.items() for (r,f),b in v.items()
                               if e==f and i==q and j==r) for j in (0,1)) for i in (0,1))
    local=[reduced({(0,0):1,(1,1):s}) for s in (-1,1)]
    joint=[reduced({(0,0):1,(1,0):s}) for s in (-1,1)]
    assert local==[((1,0),(0,1))]*2
    assert joint==[((1,-1),(-1,1)),((1,1),(1,1))]
    return dict(paired_replays=sum(timing.values()), timing=timing, references=ref,
                local_reset_twice_density=local,joint_uncompute_twice_density=joint)

if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
