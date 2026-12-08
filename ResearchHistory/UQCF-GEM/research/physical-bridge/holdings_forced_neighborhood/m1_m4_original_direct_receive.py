"""Pinned two unseeded direct receive routes and controlled omission."""
from collections import Counter
from itertools import permutations
import json
from m4_balanced_terminal_shape import m,K,pin,cover,geometry,freeze
pin("m4_balanced_terminal_shape.py","155df0a2bc5f406f1ac9f27048ee5b80a6b3c0b9")

def call(h,N,L,family,ops):
    q=cover(h.values())
    cmd=[L[i] for i in ops] if family=="M1" else {"operations":[[L[i] for i in a] for a in ops]}
    c=m.case(family,"packet" if family=="M1" else "clone_sequence",
        14,[1]*len(N),q,[sorted(L[i] for i in h[n]) for n in N],cmd)
    r=m.produce(c); inv={v:i for i,v in enumerate(L)}
    T=[{n:frozenset(inv[i] for i in row) for n,row in zip(N,s)} for s in r["path"]]
    return r,T,m.verify_record(c,r)
def go(*args):
    r,T,e=call(*args)
    assert r["status"]=="PASS" and not e
    assert r["tau"]==[cover(h.values()) for h in T]
    return r,T
def gg(s):return geometry(freeze(s))
def diff(a,b):return {n for n in a if a[n]!=b[n]}

def run():
    count=Counter(); rank_drop=Counter(); refs={}
    for w in (10,11):
      l=21-w; t_w="U" if w==10 else "V"; t_l="V" if w==10 else "U"
      for signal in (9,w):
       for sign in (1,-1):
        for shift in range(14):
         L=tuple((shift+sign*i)%14 for i in K)
         for reverse in (False,True):
          F={}; rec={}; rank={}
          for z in (2,5):
            h=m.preparation(z); N=tuple(h)
            if reverse:N=N[::-1]
            r,T=go(h,N,L,"M4",[(8,9),(9,w)])
            assert r["tau"]==[8]*7 and T[-1]["Y"]=={8,z}
            pre=T[-1]
            s9,=(n for n in pre if pre[n]=={9})
            large,=(n for n in pre if pre[n]=={0,1,9,l})
            r,T=go(pre,N,L,"M1",[8,signal]);s=T[-1]
            expect={s9,large} if signal==9 else {"X",t_w}
            assert r["tau"]==[8]*3 and diff(pre,s)==expect
            assert all(s[n]==pre[n]|{8} for n in expect)
            gm=gg(s); assert gm["trees"]==6 and len(gm["codes"])==2
            r,T=go(s,N,L,"M4",[(l,8)]);a,=r["facts"]["clones"]
            assert r["facts"].get("layers") is None
            assert len(T)==6 and set(r["tau"])=={7,8} and r["tau"]==sorted(r["tau"],reverse=True)
            assert r["tau"][-1]==7 and not a["safe"] and not a["exact"]
            need={"X",t_l} if signal==9 else {large,t_l}
            assert {N[i] for i in a["slots"]}==need
            assert {tuple(x) for x in a["demands"]}=={tuple(sorted((L[l],L[z]))),tuple(sorted((L[l],L[signal])))}
            recipient,=(n for n in need if T[-1][n]=={l,z})
            assert T[-1]["Y"]=={8,z} and diff(s,T[-1])==need
            ge=gg(T[-1]);assert ge["trees"]==1
            assert ge["signature"]=={2:[1,1],5:[0,2]}[z]
            F[z]=(s,T,gm,ge)
            rec[z]=recipient
            rank[z]=r["tau"].index(7)+8
            rr,U=go(pre,N,L,"M4",[(l,8)]); b,=rr["facts"]["clones"]
            assert len(b["slots"])==3 and len(b["demands"])==1
            assert rr["tau"][-1]==7 and list(U[-1].values()).count(frozenset(K))==3
            assert gg(U[-1]) is None
          assert diff(F[2][0],F[5][0])=={"Y"} and F[2][2]["codes"]==F[5][2]["codes"]
          assert set(F[2][3]["codes"]).isdisjoint(F[5][3]["codes"])
          for z in (2,5):
            other=7-z
            _,V=go(F[z][0]|{"Y":frozenset({8,other})},N,L,"M4",[(l,8)])
            assert V==F[other][1]
          count["same_recipient" if rec[2]==rec[5] else "different_recipient"]+=1
          for x in rank.values(): rank_drop[x]+=1
          if L==K and not reverse:
            refs[str((w,signal))]=dict(receivers=rec,rank_drop_frames=rank,
                     input_bare=F[2][2]["codes"], output_bare={z:F[z][3]["codes"] for z in (2,5)})
    return dict(paired_panels=sum(count.values()),success_paths=2*sum(count.values()),
                recipient_binding=count,rank_drop_frame=rank_drop,omission_same_rank=True,reference=refs)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))
