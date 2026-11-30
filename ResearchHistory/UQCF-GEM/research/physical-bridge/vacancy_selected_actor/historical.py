"""Locate complete two-role reversals in authenticated v16.52 campaign paths."""
from collections import Counter
import gzip
import hashlib
import json
from pathlib import Path
import sys

STOCK=Path(__file__).resolve().parents[3]/"demos"/"v16.52-recursive-ternary-composition"
sys.path.insert(0,str(STOCK))
import producer
import verifier


def main():
    data=(STOCK/"evidence/science/scientific/CERTIFICATE.json.gz").read_bytes()
    sha=hashlib.sha256(data).hexdigest()
    assert sha=="374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9"
    cases=json.loads(gzip.decompress(data))["cases"]
    count=Counter()
    witness=None
    for index,case in enumerate(cases):
        if case["failure"] is not None:
            continue
        s=case["spec"]
        tree=producer.TREES[s["tree"]]
        nodes,target,w=producer.data(tree,s["q"])
        if not any(len(ch)==3 and target[v]==2 and any(nodes[i] and w[i]==2 for i in ch)
                   for v,ch in enumerate(nodes)):
            continue
        count["candidate_successful_cases"]+=1
        live={}
        found=[]
        def read(frame,event,value):
            if frame.f_code is not producer.transport_child.__code__:
                return
            loc=frame.f_locals
            if event=="call":
                roles=tuple(loc["roles"]); desired=tuple(loc["desired"])
                if len(loc["P"])==3 and len(roles)==2 and roles==desired[::-1]:
                    vs=producer.vertices(producer.layout(loc["t"]),loc["child"])
                    if len(vs)>1:
                        live[id(frame)]=(roles,desired,vs,loc["state"][:])
            elif event=="return" and id(frame) in live:
                roles,desired,vs,start=live.pop(id(frame))
                assert start==value[0]
                hole,=set(range(3))-set(roles)
                x,y=roles
                masks={j:[v for v in vs if start[j] & (1<<v)] for j in roles}
                state=start[:]
                n=0
                for old,new,used in ((y,hole,masks[y]),(x,y,masks[x]),(hole,x,masks[y])):
                    for v in used:
                        state[new]|=1<<v;n+=1
                        assert value[n]==state
                    for v in reversed(used):
                        state[old]&=~(1<<v);n+=1
                        assert value[n]==state
                assert n+1==len(value)
                found.append({"old_roles":roles,"target_roles":desired,"hole":hole,"edits":n,
                              "physical_support_sizes_in_child":[len(masks[y]),len(masks[x])]})
        previous=sys.getprofile()
        sys.setprofile(read)
        try:
            path=producer.normalize(case["start"],tree,s["k"],s["q"])
        finally:
            sys.setprofile(previous)
        assert case["path"]==path
        if found:
            verifier.path_check(tree,s["k"],s["q"],path,case["start"],producer.canonical(tree,s["k"],s["q"]))
            count["cases_with_verified_reversal"]+=1
            count["verified_reversal_calls"]+=len(found)
            if witness is None:
                witness={"zero_based_case":index,"spec":s,"calls":found,"whole_path_edits":len(path)-1}
    return {"archive_sha256":sha,"original_cases":len(cases),"counts":count,"first_witness":witness}


if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
