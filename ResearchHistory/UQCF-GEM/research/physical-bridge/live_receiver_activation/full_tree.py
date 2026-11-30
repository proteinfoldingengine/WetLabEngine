"""Reattach the two generated packet legs to copies of the full ten-site tree."""
from collections import Counter
from itertools import product
import json
from first_packet import decode_edits, get_legs
from replay import PALETTES, TEN, initial, layouts, loss_menu, named_edit, probe, row_state, stock


def check():
    counts = Counter()
    for tree,labels in product(layouts(True),PALETTES):
        run = stock.run(tree,initial("c",TEN),labels)
        names, path = run["names"],run["path"]
        local_sites = [n for n in names if n not in ("O","S","B")]
        def local(frame):
            return tuple(tuple(j for j,z in enumerate(frame) if z & (1<<names.index(n)))
                         for n in local_sites)
        crossing = next(i for i,v in enumerate(path) if probe(local(v))[0]==2)
        record,errors = get_legs(local(path[crossing]),2)
        assert not errors
        original = record["facts"]["original_path"]
        p = original.index([list(row) for row in local(path[crossing])])
        _,_,shape = stock.layout(tree)
        expected_profile = stock.verifier.profile_check(shape,3,path[0])
        assert stock.verifier.profile_check(shape,3,path[crossing]) == expected_profile
        for leg in (original[p::-1],original[p:]):
            edits = decode_edits(leg,local_sites,labels)
            current = row_state(path[crossing],names,labels)
            arm = "rollback" if len(edits)==1 else "remote"
            for site,label in edits:
                after = {**current,site:current[site]|{label}}
                assert loss_menu(tree,after)[site,label][0] == current
                raw = stock.encode(names,after,labels)
                assert stock.verifier.profile_check(shape,3,raw)==expected_profile
                current = after
                counts[arm+"_rank_preserving_certified_gains"] += 1
            assert probe(local(raw))[0]==1
            assert stock.run(tree,current,labels)["end"] == run["end"]
            counts[arm+"_guard_cleared_same_restart_endpoint"] += 1
            if arm=="remote":
                for source in "ac":
                    baseline = stock.run(tree,initial(source,TEN),labels)["path"]
                    steps = [named_edit(a,b,names,labels) for a,b in zip(baseline,baseline[1:])]
                    ordered = [(site,label,True) for site,label in edits]
                    possible = range(crossing,len(steps)-1) if source=="c" else range(len(steps)-1)
                    present = any(steps[i:i+2]==ordered for i in possible)
                    counts["ordinary_"+source+"_consecutive_remote_gains"] += int(present)
    return dict(counts)


if __name__ == "__main__":
    print(json.dumps(check(),indent=2,sort_keys=True))
