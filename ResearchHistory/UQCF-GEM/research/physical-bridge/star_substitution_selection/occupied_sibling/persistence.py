"""Search genuine archived two-tip exchanges for uninterrupted retention of both roles."""
from collections import Counter
from hashlib import sha1
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import gzip
import json
import sys

def pinned(path, digest):
    raw=path.read_bytes()
    assert sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==digest
    return raw


def scan(tree,path,counts,ident,examples):
    nodes=[]
    def build(t):
        v=len(nodes)
        nodes.append([])
        nodes[v]=[build(sub) for sub in t]
        return v
    build(tree)
    counts["cases"]+=1
    pairs=[ts for ts in nodes if len(ts)==2 and not any(nodes[t] for t in ts)]
    if pairs:
        counts["cases_with_binary_tip_pair"]+=1
    for left,right in pairs:
        states=[]
        for i,m in enumerate(path):
            pair=tuple(sum(1<<z for z,col in enumerate(m) if col & (1<<t)) for t in (left,right))
            if not states or pair!=states[-1][1]:
                states.append((i,pair))
        for j,(start,(a,b)) in enumerate(states):
            if a.bit_count()!=1 or b.bit_count()!=1 or a==b:
                continue
            both_live=True
            for stop_idx in range(j+1,len(states)):
                stop,(x,y)=states[stop_idx]
                both_live &= ((x|y)&(a|b))==(a|b)
                if (x,y)!=(b,a):
                    continue
                length=stop_idx-j
                counts["starts_reaching_opposite_compact_assignment"]+=1
                if length==4:
                    counts["four_edit_swaps"]+=1
                if both_live:
                    counts["both_original_roles_continuously_represented"]+=1
                    examples.setdefault("continuous",dict(case=ident,tips=[left,right],bounds=[start,stop],
                                         projected_edits=length))
                break


def main():
    src=Path(sys.argv[1]).resolve()
    cert="evidence/science/scientific/CERTIFICATE.json.gz"
    raw=pinned(src/cert,"bafc28846f2e1704bafb9e6f8ead15caa6ac89f3")
    pinned(src/"producer.py","90108c926299ca7cb66dca6acc4530bafcdb4a7e")
    spec=spec_from_file_location("original52",src/"producer.py")
    old=module_from_spec(spec)
    spec.loader.exec_module(old)
    summary=[]
    counts,examples=Counter(both_original_roles_continuously_represented=0),{}
    for i,r in enumerate(json.loads(gzip.decompress(raw))["cases"]):
        assert r["failure"] is None
        q=r["spec"]
        tree=old.TREES[q["tree"]]
        path=old.normalize(r["start"],tree,q["k"],q["q"])
        assert path==r["path"]
        scan(tree,path,counts,i,examples)
    summary.append(dict(archive="v16.52",counts=counts,examples=examples))
    raw=pinned(Path(sys.argv[2]).resolve()/cert,"9dd2e4445bca36dfe59f10fc7b7debd1ee2bc81e")
    counts,examples=Counter(both_original_roles_continuously_represented=0),{}
    for r in json.loads(gzip.decompress(raw))["records"]:
        if r["identity"][0]=="N":
            scan(r["tree"],r["path"],counts,r["identity"],examples)
    summary.append(dict(archive="v16.53",counts=counts,examples=examples))
    print(json.dumps(summary,indent=2,sort_keys=True))


if __name__=="__main__":
    main()
