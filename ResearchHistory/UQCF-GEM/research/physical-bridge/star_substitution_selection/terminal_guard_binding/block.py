"""Check all physical matchings in the initial replacement under block recodings."""
from collections import Counter
from copy import deepcopy
from itertools import permutations, product
from math import factorial
import json
from binding import m9, run, siblings
import sys
sys.path.insert(0,str(siblings/"clearance_order_and_custody"))
from grade import ledger


def study(case):
    base,errors=run(case)
    assert not errors
    _,p,rows,ch=case["identity"]
    h,q,n,k=p["h"],p["q"],p["N"],p["k"]
    reference=base["nested_path"][0]
    nodes=base["nodes"]
    child=nodes[0][n]
    B=tuple(rows[n])
    C=tuple(sorted(set(range(k))-set(B)-set(range(h))))
    m=len(C)
    assert m==q-2 and 1<=m<=h
    records=Counter()
    examples=[]
    for bs,cs in product(permutations(B),permutations(C)):
        enc=dict(zip(range(k),range(k)))
        enc.update(zip(B,bs))
        enc.update(zip(C,cs))
        inv={v:j for j,v in enc.items()}
        trial=deepcopy(case)
        for rr in (trial["identity"][2],trial["identity"][3]["target"]):
            rr[:]=[sorted(enc[x] for x in row) for row in rr]
        out,errors=run(trial)
        assert not errors
        def labels(S):return sorted(inv[x] for x in S)
        start=out["nested_path"][0]
        physical_to_encoded={i:i for i in range(len(nodes))}
        for v in nodes[0]:
            for t in nodes[v]:
                candidate,=[w for w in nodes[v] if labels(start[w])==reference[t]]
                physical_to_encoded[t]=candidate
        def decode(frame):
            return [labels(frame[physical_to_encoded[i]]) for i in range(len(nodes))]
        assert decode(start)==reference and [labels(S) for S in out["path"][-1]]==ch["target"]
        assert out["nodes"]==nodes
        bounds=out["facts"]["parent_boundaries"]
        frames=[decode(f) for f in out["nested_path"][:bounds[2*m]+1]]
        events=ledger(frames,nodes)
        assert len(events)==4*m and {e[1] for e in events[:m]}==set(C)
        assert all(e[0]==child and e[2]=="+" for e in events[:m])
        mapping=[]
        for i in range(m):
            gain,drop,parent=events[m+3*i:m+3*i+3]
            tip,added,sign,originals=gain
            removed=drop[1]
            assert reference[tip]==[removed] and removed in B and added in C
            assert (sign, originals)==("+",()) and drop==(tip,removed,"-",(tip,))
            assert parent[:3]==(child,removed,"-") and set(parent[3])=={tip,child}
            mapping.append((removed,added))
        key=tuple(sorted(mapping))
        assert len(set(j for _,j in key))==len(key)==len(set(i for i,_ in key))==m
        records[key]+=1
        examples.append(dict(B_encoding=bs,C_encoding=cs,matching=key))
    expected=factorial(h)//factorial(h-m)
    assert len(records)==expected and len(set(records.values()))==1
    return dict(h=h,q=q,verified_calls=len(examples),matchings=len(records),
                calls_per_matching=next(iter(records.values())),examples=examples)


if __name__=="__main__":
    print(json.dumps([study(c) for c in m9(None)],indent=2,sort_keys=True))
