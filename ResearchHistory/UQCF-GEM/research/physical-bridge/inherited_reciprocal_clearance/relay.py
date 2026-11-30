"""Follow actual adjacent source operations, with leaf and scheduler controls."""
from collections import Counter
from itertools import product
from math import comb
import json
from exchange import run


def scan(record, spans):
    nodes, frames, parents = record["nodes"],record["nested_path"],record["path"]
    bounds = record["facts"]["parent_boundaries"]
    expected = record["identity"][3]["target"]
    row_at = {node:i for i,node in enumerate(nodes[0])}
    grouped = []
    for lo,hi,i,j in spans:
        changes = []
        for c in record["facts"]["clearance"]:
            if bounds[lo] <= c["start"] < c["end"] <= bounds[hi]:
                t = c["start"]
                leaf, = [v for v in nodes[c["child"]] if frames[t][v] != frames[t+1][v]]
                assert frames[t][leaf] == [c["x"]] and frames[t+2][leaf] == [c["y"]]
                changes.append((row_at[c["child"]],leaf,c["x"],c["y"],t))
        grouped.append(changes)
    hits = []
    h = record["identity"][1]["h"]
    for a,b,first,second in zip(spans,spans[1:],grouped,grouped[1:]):
        lo,mid,i,j = a
        start,stop,u,v = b
        assert mid == start
        if len({i,j,u,v}) != 3:
            continue
        joint, = {i,j} & {u,v}
        other, = {u,v} - {joint}
        def choices(step):
            return [n for n in range(u+1,len(parents[step])) if parents[step][n] == expected[u]]
        before,after = choices(lo),choices(start)
        assert after and after[0] == v
        for row,leaf,x,y,t in first:
            if row != joint:
                continue
            for row2,leaf2,old,z,t2 in second:
                if (row2,leaf2,old) != (row,leaf,y):
                    continue
                assert all(f[leaf] == [y] for f in frames[t+2:t2+1])
                for r3,third,former,new,t3 in second:
                    if r3 != other or new != y:
                        continue
                    clean = all(f[third] == frames[0][third] for f in frames[:t3+1])
                    since = all(f[third] == frames[bounds[lo]][third] for f in frames[bounds[lo]:t3+1])
                    hits.append(dict(first=a,second=b,joint=joint,third_row=other,leaf=leaf,third_leaf=third,
                                     prior=x,received=y,next_holding=z,third_prior=former,
                                     clearance_starts=[t,t2,t3],third_unedited_since_entry=clean,
                                     third_unedited_since_first_swap=since,
                                     newly_at_second_source=v not in before,prior_candidates=before,
                                     second_candidates=after,
                                     first_tight=all(len(parents[lo][k])==h for k in [i,j]),
                                     second_tight=all(len(parents[start][k])==h for k in [u,v]),
                                     third_keeps=all(f[third] == [y] for f in frames[t3+2:])))
    return hits


def main():
    total, registered = Counter(),Counter()
    examples = {}
    for h,q in product((2,3),(3,4)):
        for shift,rev in product(range(2*comb(h+q-2,h)),(0,1)):
            record, spans = run(h,q,shift,rev)
            hits = scan(record, spans)
            count = Counter(cases=1,cases_with_relay=bool(hits),receipts=len(hits))
            for hit in hits:
                flags = {"third_initially_untouched":hit["third_unedited_since_entry"],
                         "both_tight":hit["first_tight"] and hit["second_tight"],
                         "third_untouched_since_first":hit["third_unedited_since_first_swap"],
                         "new_source_location":hit["newly_at_second_source"],
                         "third_holds_through_outer_return":hit["third_keeps"]}
                for name,flag in flags.items():
                    count[name] += flag
                tags = ["any"]
                if all(flags.values()) and len(hit["second_candidates"])==1:
                    tags.append("all_with_unique_second_source")
                if flags["new_source_location"] and flags["both_tight"]:
                    tags.append("newly_located_tight")
                if flags["both_tight"] and flags["third_initially_untouched"]:
                    tags.append("untouched_tight")
                if (shift,rev)==(1,1):
                    tags.append("registered")
                for name in tags:
                    examples.setdefault(name,dict(case=[h,q,shift,rev],**hit))
            total.update(count)
            if (shift,rev)==(1,1):
                registered.update(count)
    return dict(panel=total,registered=registered,examples=examples)


if __name__ == "__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
