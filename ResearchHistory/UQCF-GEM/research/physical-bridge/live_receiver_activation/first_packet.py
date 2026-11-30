"""Identify both native M1 packet legs from the first live local crossing."""
from collections import Counter
from itertools import product
import json
from replay import (PALETTES, TEN, initial, layouts, mechanisms, named_edit, packet_verifier,
                    probe, stock, universe)


def get_legs(rows, peak):
    case = universe.case("M1","layers",3,[1]*len(rows),1,rows,{"peak":peak})
    rec = mechanisms.packet_family(case)
    return rec, packet_verifier.verify_record(case,rec)


def decode_edits(vertices, names, labels):
    edits = []
    for left,right in zip(vertices,vertices[1:]):
        [(i,j)] = [(i,j) for i,(a,b) in enumerate(zip(left,right)) for j in set(a)^set(b)]
        assert j in right[i]
        edits.append((names[i],labels[j]))
    return edits


def audit():
    counts = Counter()
    packet_sites = Counter()
    example = None
    for tree,labels in product(layouts(True),PALETTES):
        run = stock.run(tree,initial("c",TEN),labels)
        fi = [i for i,n in enumerate(run["names"]) if n not in ("O","S","B")]
        names = [run["names"][i] for i in fi]
        def local(frame):
            return tuple(tuple(j for j,v in enumerate(frame) if v & (1<<i)) for i in fi)
        frames = [local(v) for v in run["path"]]
        n = next(i for i,v in enumerate(frames) if probe(v)[0]==2)
        tip,lost,add = named_edit(run["path"][n-1],run["path"][n],run["names"],labels)
        assert len(tip)==2 and not add and lost=="a"
        other_tips = sorted(t for t in names if len(t)==2 and t[0]!=tip[0])
        assert len(other_tips)==2
        for i in range(n+1):
            for site in other_tips:
                assert frames[i][names.index(site)] == frames[0][names.index(site)]

        v = frames[n]
        rec, errors = get_legs(v,2)
        assert not errors
        original = rec["facts"]["original_path"]
        prior = [list(row) for row in v]
        assert original.count(prior)==1
        p = original.index(prior)
        legs = [original[p::-1],original[p:]]
        writes = [decode_edits(path,names,labels) for path in legs]
        undo = next(i for i,w in enumerate(writes) if w==[(tip,"a")])
        spread = 1-undo
        assert sorted(writes[spread])==[(t,"c") for t in other_tips]
        assert legs[undo][-1]==[list(row) for row in frames[n-1]]
        counts["exact_rollback_and_remote_gains"]+=1
        counts["first_leg_rollback" if undo==0 else "first_leg_remote"]+=1
        packet_sites[",".join(other_tips)]+=1

        # Reverse only the ordering inside the M1 probe, leaving the observed state fixed.
        swapped = tuple(tuple(sorted(2-j for j in row)) for row in v)
        swapped_rec,errors = get_legs(swapped,2)
        assert not errors
        path = swapped_rec["facts"]["original_path"]
        q = path.index([list(row) for row in swapped])
        rev_writes = [decode_edits(leg,names,labels[::-1]) for leg in (path[q::-1],path[q:])]
        assert rev_writes==writes[::-1]
        counts["orientations_swapped_by_probe_palette_reversal"]+=1

        false_rec,errors = get_legs(v,1)
        assert false_rec["facts"]==rec["facts"] and false_rec["path"]==rec["path"] and errors
        counts["false_peak_rejected_same_generated_paths"]+=1
        quiet = stock.run(tree,initial("a",TEN),labels)
        quiet_edits = {named_edit(a,b,quiet["names"],labels) for a,b in zip(quiet["path"],quiet["path"][1:])}
        counts["quiet_path_contains_both_remote_gains"]+=int(all((t,"c",True) in quiet_edits for t in other_tips))
        if example is None:
            example = {"crossing_edit":[tip,"lose",lost],"two_native_legs":writes,
                       "false_peak_verifier_errors":errors}
    return {"counts":dict(counts),"remote_tips_across_presentations":dict(packet_sites),"example":example}


if __name__=="__main__":
    print(json.dumps(audit(),sort_keys=True,indent=2))
