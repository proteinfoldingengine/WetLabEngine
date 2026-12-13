"""Run the frozen presentations with the unmodified v16.53 worker."""
import itertools
import json
from pathlib import Path
import sys
import stock_replay as w

p, v = w.p, w.v
SOURCE, RECEIVERS = 4, (5, 6)
START = [1915, 2717, 4609]
BRANCHES = {"S": (4, 5, 6), "M": (7,), "O": (8,)}
RANK = {0: 2, 3: 2, 4: 1, 9: 3}


def remap(masks, sites):
    return [sum(1 << new for new, old in enumerate(sites) if mask & (1 << old)) for mask in masks]


def run(order):
    sites = [0, 1, 2, 3] + [u for name in order for u in BRANCHES[name]] + [9, 10, 11, 12]
    inverse = [sites.index(n) for n in range(len(sites))]
    tree = (p.L, p.L, tuple(p.B if name == "S" else p.L for name in order), p.T)
    q = [RANK[n] for n in sites if n in RANK]
    start = remap(START, sites)
    path, (first, second), peak = w.phases(start, tree, q, 2)
    src = sites.index(SOURCE)
    cut = (1, src, False)
    fd = list(w.edits(first[1]))
    result = dict(order=order, factual=[remap(s, inverse) for s in path], peak=peak,
                  first_anchor=[first[2][0], [sites[n] for n in first[2][1]]],
                  first_end=first[0] + len(first[1])-1, second_entry=second[0],
                  actual_anchor=[second[2][0],[sites[n] for n in second[2][1]]])
    if not fd or fd[-1] != cut:
        return dict(result, eligible=False, control=None)
    end = result["first_end"]
    before, after = path[end-1], path[end]
    assert [a ^ b for a,b in zip(before,after)] == [0,1 << src,0]
    assert not any(before[1] & (1 << sites.index(n)) for n in RECEIVERS)
    assert v.profile_check(tree, 3, before) == v.profile_check(tree, 3, after) == q
    # Finish the remaining sibling in pass one, then reuse the inherited lift.
    for initial in (after, before):
        assert w.child_run(initial,tree,q,3)[0] == [initial]
    lift = w.lift(after,tree,q)
    alternate = w.lift(before,tree,q)
    assert lift == path[end:end+len(lift)] and len(lift) == len(alternate)
    assert list(w.edits(lift)) == list(w.edits(alternate))
    assert all([a^b for a,b in zip(x,y)] == [0,1 << src,0] for x,y in zip(lift,alternate))
    assert all(not (s[1] & (1 << src)) for s in lift)
    rest = path[:end] + alternate[1:]
    restored_entry = None
    anchor = None
    for i in range(4):
        part, selected = w.child_run(rest[-1],tree,q,i)
        if i == 2:
            restored_entry = len(rest)-1
            anchor = [selected[0],[sites[n] for n in selected[1]]]
            assert v.profile_check(tree,3,part[0]) == v.profile_check(tree,3,second[1][0]) == q
            assert [a ^ b for a,b in zip(part[0],second[1][0])] == [0,1 << src,0]
        rest.extend(part[1:])
    alt_peak = v.path_check(tree,3,q,rest,start,path[-1])
    return dict(result, eligible=True, cut_frame=end, lift_edits=len(lift)-1,
                control=[remap(s, inverse) for s in rest], control_entry=restored_entry,
                control_anchor=anchor, control_peak=alt_peak)


def main():
    return [run("".join(o)) for o in itertools.permutations("SMO")]


if __name__ == "__main__":
    print(json.dumps(main(), indent=2, sort_keys=True))
