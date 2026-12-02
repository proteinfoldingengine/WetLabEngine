"""Identify the writing event, transport through equal parent tables, and label-order controls."""
from collections import Counter
from copy import deepcopy
from itertools import permutations
import json

from matched_calls import compare, downstream, m9, run


def pair(encoding):
    base = deepcopy(next(m9(None)))
    other = deepcopy(base)
    other["identity"][2][5].remove(2)
    for c in (base, other):
        family, params, roots, ch = c["identity"]
        for rows in (roots, ch["target"]):
            rows[:] = [sorted(encoding[j] for j in row) for row in rows]
    return run(base), run(other)


def state(r, i):
    return r["nested_path"][r["facts"]["parent_boundaries"][i]]


def detailed():
    (a, ea), (b, eb) = pair(tuple(range(5)))
    assert not ea and not eb
    comp = compare(a, b)
    i, j = comp["common_start"]
    assert (i, j) == (8, 7) and comp["common_parent_edges"] == 28
    assert [v for v, (x,y) in enumerate(zip(state(a, 0), state(b, 0))) if x != y] == [16]
    assert a["path"][5][5] != b["path"][5][5]
    assert [downstream(r, 5) for r in (a,b)] == [[[17,2,"+"],[17,0,"-"]], [[17,3,"+"],[17,0,"-"]]]
    assert [v for v, (x,y) in enumerate(zip(state(a, i), state(b, j))) if x != y] == [17, 18]
    suffixes = [r["nested_path"][r["facts"]["parent_boundaries"][k]:] for r,k in ((a,i),(b,j))]
    assert len(suffixes[0]) == len(suffixes[1])
    for x, y in zip(*suffixes):
        swapped = list(x)
        swapped[17], swapped[18] = swapped[18], swapped[17]
        assert y == swapped
    responses = comp["different_responses"]
    assert [w["boundaries"] for w in responses] == [[22,21],[23,22]]
    capture = []
    for r, k, decisions in ((a,i,[22,23]),(b,j,[21,22])):
        captures = []
        for t in decisions:
            captures.append(dict(before=r["path"][t][5], after=r["path"][t+1][5],
                                 tips=state(r,t)[17:19], physical_edits=downstream(r,t)))
        capture.append(dict(initial_tips=state(r,0)[17:19], merge_tips=state(r,k)[17:19],
                            first_clearance=downstream(r,5), decisions=captures,
                            final_tips=r["nested_path"][-1][17:19]))
    return dict(common_parent_edges=28, identical_parent_edges_before_first_read=14,
                full_suffix_frames=len(suffixes[0]), whole_suffix_related_by_tip_swap=True,
                merge_parent=a["path"][i], arms=capture)


def orders():
    counts=Counter()
    for enc in permutations(range(5)):
        (a, ea), (b, eb) = pair(enc)
        if ea or eb:
            counts["rejected_pairs"] += 1
            continue
        counts["verified_pairs"] += 1
        comp = compare(a,b)
        if not comp["initial_tips_equal"]:
            continue
        counts["initial_tips_equal_between_arms"] += 1
        diffs = comp["different_responses"]
        if diffs:
            counts["different_later_descendant_edit"] += 1
        for w in diffs:
            if set(w["before"][5]) - set(w["after"][5]) != {enc[3]}:
                continue
            outputs = [set(x[0] for x in w[key]) for key in ("reference","variant")]
            if {frozenset(x) for x in outputs} == {frozenset({17}),frozenset({18})}:
                counts["opposite_tips_same_physical_cut_3"] += 1
                break
    assert sum(counts[k] for k in ("verified_pairs","rejected_pairs")) == 120
    assert [counts[k] for k in ("verified_pairs", "initial_tips_equal_between_arms",
                                "opposite_tips_same_physical_cut_3")] == [120, 72, 4]
    return counts


if __name__ == "__main__":
    print(json.dumps(dict(witness=detailed(), label_orders=orders()), sort_keys=True, indent=2))
