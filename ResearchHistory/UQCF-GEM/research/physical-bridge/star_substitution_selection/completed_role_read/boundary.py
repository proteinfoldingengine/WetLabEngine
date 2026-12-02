"""Compare actual reader invocations and reconstruct their payload from canonical leaves."""
import json
from collections import Counter,defaultdict
from functools import lru_cache
from slot import cases,run,verifier

@lru_cache(None)
def addresses(shape,q,parent):
    tree=verifier.SHAPES[shape]
    ch,_,internal=verifier.topology(tree)
    goals=dict(zip(internal,q))
    sub={}
    def walk(t,v):
        sub[v]=t
        for branch,child in zip(t,ch[v]):
            walk(branch,child)
    walk(tree,0)
    result=[]
    for child in ch[parent]:
        t=sub[child]
        local,_,inside=verifier.topology(t)
        cq=[goals[child+u] for u in inside]
        width=verifier.model(t,cq,len(local))[0]
        _,_,canonical=verifier.model(t,cq,width)
        for mask in canonical:
            leaves=[child+v for v,cs in local.items() if not cs and mask>>v&1]
            assert leaves
            result.append((child,leaves))
    return result

def main():
    corpus=cases()
    counts=Counter()
    pairs=Counter()
    groups=defaultdict(list)
    examples={}
    for ident,case in enumerate(corpus):
        spec=case["spec"]
        q=tuple(spec["q"])
        path=case["path"]
        crosses=[]
        run(case,crosses)
        for row in crosses:
            start=row["start"]
            state=tuple(path[start])
            calls=row["calls"]
            parent=calls[0]["parent"]
            roots=tuple(r["site"] for r in row["reads"])
            slots=tuple(r["slot"] for r in row["reads"])
            for side,r in enumerate(row["reads"]):
                child,leaves=addresses(spec["tree"],q,parent)[r["slot"]]
                assert child==r["site"]
                ok=all([j for j,mask in enumerate(state) if mask>>v&1]==[r["role"]] for v in leaves)
                counts["reads"]+=1
                counts["leaf_address_matches"]+=ok
                counts["checked_leaf_coordinates"]+=len(leaves)
                if not ok:
                    examples.setdefault("leaf mismatch",dict(case=ident,start=start,read=r,leaves=leaves))
                key=(spec["tree"],q,spec["k"],state,parent,slots,roots,side)
                peer=calls[1-side]
                groups[key].append(dict(case=ident,at=start,role=r["role"],writer=r["writer"],
                                        peer=peer,leaves=leaves))
    counts["groups"]=len(groups)
    for key,rows in groups.items():
        if len({v["role"] for v in rows})>1:
            counts["groups_with_different_payloads"]+=1
        written=[r for r in rows if r["writer"] is not None]
        initialized=[r for r in rows if r["writer"] is None]
        if written and initialized:
            counts["groups_both_origins"]+=1
        for a in written:
            for b in initialized:
                pa,pb=(corpus[x["case"]]["path"] for x in (a,b))
                ai,bi=a["at"],b["at"]
                writer=a["writer"]
                assert pa[ai]==pb[bi]
                through=pa[ai:a["peer"]["end"]+1]==pb[bi:b["peer"]["end"]+1]
                remainder=pa[ai:]==pb[bi:]
                absent=all(not (state[writer["src"]]>>v&1) for state in pb[:bi+1] for v in writer["used"])
                tag=f"prior absence={absent}, equal peer leg={through}, equal suffix={remainder}"
                pairs[tag]+=1
                counts["written_vs_initialized_visit_pairs"]+=1
                counts["strict_prior_absence_pairs"]+=absent
                counts["same_invocation_written_vs_initialized_pairs"]+=a["case"]==b["case"]
                counts["same_invocation_strict_pairs"]+=a["case"]==b["case"] and absent
                examples.setdefault(tag,dict(at_read_table=pa[ai],written=a,initialized=b))
    return dict(counts=counts,pairs=pairs,examples=examples)

if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
