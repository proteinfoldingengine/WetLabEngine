"""Compare two admitted M6 source commands with identical starting receivers."""
from collections import Counter
from math import comb
import json

from cover_read import covers, pad_view
from reciprocal import flat_packet, lift_flat, unique_pair
from replay import mechanisms, universe, verifier


def arm(h, q, shift, reverse):
    c = universe.guard_case(h,q,2*comb(h+q-2,h),shift,reverse,"M9")
    record = mechanisms.produce(c)
    assert not verifier.verify_record(c,record)
    end = record["nested_path"][-1]
    pads, rows = pad_view(end,record["nodes"])
    pair = unique_pair(rows)
    result = dict(reverse=reverse, registered_m9=(shift,reverse)==(1,1), minimum=covers(rows),
                  pair=pair, steps=len(record["nested_path"])-1)
    if pair:
        flat = flat_packet(rows,pair,False,len(end[0]))
        route, writes = lift_flat(record,pads,flat,pair)
        assert unique_pair(pad_view(route[-1],record["nodes"])[1]) is None
        result["physical_additions"] = writes
    return record,pads,result


def main():
    counts = Counter()
    examples = {}
    for h,q in [(2,3),(2,4),(3,3),(3,4)]:
        for shift in range(2*comb(h+q-2,h)):
            (a,pads,first),(b,other,second) = (arm(h,q,shift,r) for r in (0,1))
            assert a["nodes"] == b["nodes"] and a["nested_path"][0] == b["nested_path"][0]
            assert pads == other
            assert all(a["nested_path"][-1][p] == b["nested_path"][-1][p] for p in [0]+pads)
            x,y = first["pair"],second["pair"]
            if x and y:
                verdict = "same_pair" if x == y else "different_pairs"
            elif x or y:
                verdict = "one_enabled"
            else:
                verdict = "both_disabled"
            counts[verdict] += 1
            counts["matched_sources"] += 1
            sample = dict(h=h,q=q,shift=shift,pads=pads,arms=[first,second])
            # Prefer an actual registered M9 arm, then a smallest instance.
            if verdict not in examples or (shift == 1 and examples[verdict]["shift"] != 1):
                examples[verdict] = sample
    return dict(counts=counts,examples=examples)


if __name__ == "__main__":
    print(json.dumps(main(),sort_keys=True,indent=2))
