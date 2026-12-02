"""Trace individual originals and independently push their exact grades on every loss."""
from collections import Counter
from copy import deepcopy
import json
from pathlib import Path
import sys

previous = Path(__file__).resolve().parents[1] / "clearance_return_memory"
sys.path.insert(0, str(previous))
from matched_calls import compare, downstream, m9, run
from witness import pair, state

from grade import ledger


def losses(r, ev, i):
    span = r["facts"]["parent_boundaries"]
    return [e for e in ev[span[i]:span[i+1]] if e[2]=="-"]


def census():
    c = next(m9(None))
    a, errors = run(c)
    assert not errors
    original = ledger(a["nested_path"],a["nodes"])
    stats = Counter(variants_with_different_tip_grade=0)
    examples = []
    outcomes = []
    for slot, row in enumerate(c["identity"][2]):
        for x in range(c["identity"][1]["k"]):
            bcase = deepcopy(c)
            bcase["identity"][2][slot] = sorted(set(row) ^ {x})
            b, errors = run(bcase)
            if errors:
                continue
            stats["verified_variants"] += 1
            other = ledger(b["nested_path"],b["nodes"])
            meta = compare(a,b)
            i,j = meta["common_start"]
            found = []
            for offset in range(meta["common_parent_edges"]):
                n,m = i+offset,j+offset
                if state(a,n)!=state(b,m):
                    continue
                stats["equal_fine_state_common_edges"] += 1
                u,v = losses(a,original,n),losses(b,other,m)
                assert downstream(a,n)==downstream(b,m)
                assert [e[:3] for e in u]==[e[:3] for e in v]
                for e,f in zip(u,v):
                    if a["nodes"][e[0]]:
                        continue
                    stats["equal_fine_state_actual_tip_losses"] += 1
                    if e[3]!=f[3]:
                        found.append(dict(boundaries=[n,m], tip=e[0], role=e[1], originals=[e[3],f[3]],
                                          equal_initial_tips=meta["initial_tips_equal"]))
            if found:
                stats["variants_with_different_tip_grade"]+=1
                examples.append(dict(toggle=[slot,x], comparisons=found))
            if (slot,x)==(5,2):
                for record,ev,n in [(a,original,22),(b,other,21)]:
                    outcomes.append(losses(record,ev,n))
    return dict(counts=stats, different_grade_examples=examples, displayed_label_3_losses=outcomes)


if __name__=="__main__":
    print(json.dumps(census(),indent=2,sort_keys=True))
