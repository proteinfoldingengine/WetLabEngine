"""Pinned M1-to-M4 controlled wrong-record correction; no native case handoff."""
from itertools import permutations,combinations
import json
from m1_layers_marker_vacancy_repair import m,K,stock,packet,diff
from m1_m4_original_direct_receive import go

def clone_tables(T,u,v,N,L):
    S=[n for n in N if u in T[n] and v not in T[n]]
    D={(row-{v})|{u} for row in T.values() if v in row and u not in row}
    Q=sorted(D,key=lambda row:(len(row),sorted(L[a] for a in row)))
    if len(Q)>len(S):
        return None,S,D
    return T|{n:Q[i] if i<len(Q) else frozenset(K) for i,n in enumerate(S)},S,D

def check_correction(h,L,N,want):
    T,S,D=clone_tables(h,8,9,N,L)
    assert S==["Y"] and D=={want} and T==h|{"Y":want}
    r,u=go(h,N,L,"M4",[(8,9)])
    c,=r["facts"]["clones"]
    assert c["slots"]==[N.index("Y")] and c["demands"]==[sorted(L[t] for t in want)]
    assert u[-1]==T and all(diff(h,F)<={"Y"} for F in u)
    assert r["tau"][-1]>=r["tau"][0]-1
    return r,u

def run():
    counts={k:0 for k in ("stock_repair","stock_correct_noop","stock_vacancy","stock_corrupt_donor","fault_domain_rows","adverse_outside_domain")}
    for z in (2,5):
      H=m.preparation(z)
      want=frozenset({8,z}); wrong=frozenset({8,7-z})
      A=packet(H,z,8)
      E=A|{"Y":wrong}
      quiet=[]
      for u,v in permutations(K,2):
        T,S,D=clone_tables(E,u,v,tuple(E),K)
        if T==A:
            quiet.append((u,v))
      assert quiet==[(8,9)]
      # Independent exact endpoint check of the entire stated finite fault domain.
      rest=tuple(t for t in K if t not in (8,9))
      for k in range(len(rest)+1):
        for F in combinations(rest,k):
            T=A|{"Y":frozenset(F)|{8}}
            out,S,D=clone_tables(T,8,9,tuple(T),K)
            assert S==["Y"] and D=={want} and out==A
            counts["fault_domain_rows"]+=1
      for p in permutations((1,3,6)):
        if p[0]==3:
            continue
        for top in ((2,5),(5,2)):
          enc=[t for t in K if t not in {*p,8,*top}]+list(p)+[8]+list(top)
          L=tuple(enc.index(i) for i in K)
          for reverse in (False,True):
            N=tuple(H)[::(-1 if reverse else 1)]
            cmd,B,_=stock(H,L,N,7)
            assert cmd==(z,8) and B==A
            for old,k in ((want,"stock_correct_noop"),(wrong,"stock_repair"),(frozenset({8}),"stock_vacancy")):
                r,T=check_correction(B|{"Y":old},L,N,want)
                assert T[-1]==B and r["tau"][-1]==7
                assert (old==want)==(len(T)==1)
                counts[k]+=1
            false=A|{"Z":frozenset({9,7-z})}
            r,Q=check_correction(false,L,N,wrong)
            assert Q[-1]["Y"]==wrong and diff(false,Q[-1])=={"Y"}
            counts["stock_corrupt_donor"]+=1
      # Boundary: both 8 and 9 removes the isolated slot; demand remains, so no replacement.
      T=A|{"Y":want|{9}}; U,s,d=clone_tables(T,8,9,tuple(T),K)
      assert U is None and s==[] and d=={want}
      counts["adverse_outside_domain"]+=1
    return counts
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))
