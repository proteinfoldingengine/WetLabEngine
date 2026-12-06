"""Find distinct native tip responses at an identical complete original-owner ledger."""
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
import json
import sys

siblings = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(siblings / "clearance_order_and_custody"))
from search import case_at, run, Trace
from grade import ledger


def losses(trace):
    seen = set()
    snapshots = [frozenset()]
    for before, after in zip(trace.roots, trace.roots[1:]):
        for slot, (old, new) in enumerate(zip(before, after)):
            seen.update((slot,x) for x in set(old)-set(new) if x in trace.roots[0][slot])
        snapshots.append(frozenset(seen))
    return snapshots


def compare(a, b):
    assert a.fine[0] == b.fine[0]
    start = len(a.roots)
    for left,right in zip(reversed(a.roots), reversed(b.roots)):
        if left != right:
            break
        start -= 1
    delta = len(b.roots) - len(a.roots)
    hits = []
    first_equal = None
    previous = None
    last_differences = []
    for i in range(start, len(a.roots)-1):
        j = i+delta
        diff = a.seen[i] ^ b.seen[j]
        if previous is not None:
            assert diff <= previous
        if diff:
            last_differences = sorted(diff)
        elif first_equal is None:
            first_equal = i
        previous = diff
        if diff or a.edits[i] == b.edits[j]:continue
        slot, = [s for s,(x,y) in enumerate(zip(a.roots[i],a.roots[i+1])) if x!=y]
        role, = set(a.roots[i][slot])-set(a.roots[i+1][slot])
        tips = [tuple(t for t,x,y in edits) for edits in (a.edits[i],b.edits[j])]
        hits.append(dict(boundaries=[i,j],common_parent_start=[start,start+delta], agreed_from=first_equal,
                         original_contrast_closed=bool(last_differences),last_distinctions=last_differences,
                         same_branch_as_last=any(s==slot for s,x in last_differences),
                         same_role_and_branch_as_last=(slot,role) in last_differences,
                         query=[slot,role], physical_edits=[a.edits[i],b.edits[j]],tips=tips,
                         opposite_tips=all(tips) and tips[0]!=tips[1]))
    return hits


def scan():
    order = tuple(range(5))
    base = case_at(0,order,1)
    layouts = sorted(set(permutations(tuple(row) for row in base["identity"][3]["target"])))
    counts = Counter()
    examples = {}
    for target in layouts:
        traces = []
        for shift in range(6):
            c = case_at(0,order,shift)
            c["identity"][3]["target"] = [list(r) for r in target]
            result, errors = run(c)
            if errors:
                counts["rejected_calls"]+=1
                continue
            counts["accepted_calls"]+=1
            t=Trace(0,order,shift,result)
            t.seen=losses(t)
            traces.append(t)
        for a,b in combinations(traces,2):
            counts["verified_pairs"]+=1
            hits=compare(a,b)
            for label,tests in (("equal_grade",hits),
                    ("previous_difference_closed",[h for h in hits if h["original_contrast_closed"]]),
                    ("closed_opposite",[h for h in hits if h["original_contrast_closed"] and h["opposite_tips"]]),
                    ("closed_same_branch",[h for h in hits if h["same_branch_as_last"]]),
                    ("closed_same_role_branch",[h for h in hits if h["same_role_and_branch_as_last"]])):
                counts[label+"_pair_count"]+=bool(tests)
                counts[label+"_decisions"]+=len(tests)
                if tests:
                    examples.setdefault(label,dict(target=target,shifts=[a.key[2],b.key[2]],hit=tests[0]))
    return dict(targets=len(layouts),counts=counts,first_examples=examples)

if __name__=="__main__":
    print(json.dumps(scan(),indent=2,sort_keys=True))
