"""Exhaustive replay against the sibling workers pinned by the parent commit."""
from collections import Counter, deque
from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import permutations, product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "one_loss_remote_receiver_geometry"))
import model_run as stock

M1 = HERE.parents[2] / "demos" / "v16.54-parent-support-connectivity"
sys.path.insert(0, str(M1))
import mechanisms
import model
import universe

spec = spec_from_file_location("packet_verifier", M1 / "verifier.py")
packet_verifier = module_from_spec(spec)
spec.loader.exec_module(packet_verifier)

LABELS = "abc"
PALETTES = tuple(permutations(LABELS))
SIX = ("O", "S", "B", "R", "u", "v")
TEN = ("O", "S", "B", "R", "u", "v", "u0", "u1", "v0", "v1")


def layouts(deep):
    for outer, inner in product(permutations("SBR"), permutations("uv")):
        child_orders = product(permutations("01"), repeat=2) if deep else [((), ())]
        for orders in child_orders:
            kids = {n: (n, tuple(stock.leaf(n + d) for d in order))
                    for n, order in zip("uv", orders)}
            receiver = ("R", tuple(kids[n] for n in inner))
            yield "O", tuple(receiver if n == "R" else stock.leaf(n) for n in outer)


def initial(arm, sites):
    return {name: frozenset({"O": "abc", "B": "b", "S": arm, "R": "ac"}.get(name, "a"))
            for name in sites}


def signature(rows, sites):
    return tuple("".join(sorted(rows[n])) for n in sites)


def row_state(frame, names, labels):
    return {n: stock.held(frame, i, labels) for i, n in enumerate(names)}


def named_edit(left, right, names, labels):
    [(j, change)] = [(j, a ^ b) for j, (a,b) in enumerate(zip(left,right)) if a != b]
    assert change.bit_count() == 1
    return names[change.bit_length()-1], labels[j], bool(right[j] & change)


def loss_menu(tree, rows):
    return {(site, label): (after, rec) for site, label, after, rec in stock.cuts(tree, rows)}


def check_parent():
    results = {}
    for arm in "ac":
        counts = Counter()
        rows = initial(arm, SIX)
        for tree, labels in product(layouts(False), PALETTES):
            cut = loss_menu(tree, rows)
            assert set(cut) == {("R", "c")}
            cut_rows, receipt = cut["R", "c"]
            assert receipt["trigger"] == (arm == "c")
            # This signed gain returns exactly to the prior and its reverse is the stock loss.
            restored = {**cut_rows, "R": cut_rows["R"] | {"c"}}
            assert restored == rows and loss_menu(tree, restored)["R", "c"][0] == cut_rows
            run = stock.run(tree, rows, labels)
            path, names = run["path"], run["names"]
            edits = [named_edit(a,b,names,labels) for a,b in zip(path,path[1:])]
            idx = next(i for i,e in enumerate(edits) if e[0] == "R")
            other = "c" if arm == "a" else "a"
            assert idx == 4 and edits[idx] == ("R",other,False)
            assert edits[idx-1][0] in "uv" and edits[idx-1][1:] == (other,False)
            before = row_state(path[idx-1], names, labels)
            now = row_state(path[idx], names, labels)
            assert ("R",other) not in loss_menu(tree,before)
            menu = loss_menu(tree,now)
            assert set(menu) == {("R",other)}
            assert menu["R",other][0] == row_state(path[idx+1],names,labels)
            # At unchanged source, swap both leaf singletons while preserving the parent row.
            crossed = {**now, "u": frozenset(other), "v": frozenset(other)}
            assert set(loss_menu(tree,crossed)) == {("R",arm)}
            counts["matched_parent_response"] += 1
            counts["verified_inverse_gain"] += 1
            counts["initial_positive_trigger"] += int(receipt["trigger"])
            counts["crossed_leaf_flip"] += 1
        results[arm] = dict(counts)
    return results


def closed_calls():
    trees = tuple(layouts(False))
    @lru_cache(None)
    def steps(state):
        rows = {n:frozenset(row) for n,row in zip(SIX,state)}
        cuts = {signature(after,SIX) for after,_ in loss_menu(trees[0],rows).values()}
        norms = {signature(stock.run(t,rows,p)["end"],SIX) for t,p in product(trees, PALETTES)}
        return cuts, norms

    def closure(seeds):
        seen = set(seeds)
        queue = deque(seeds)
        covers = set()
        while queue:
            state = queue.popleft()
            assert all(len(row) == 1 for row in state[1:])
            assert state[3] == state[4] == state[5]
            covers.add(len(set(state[1:4])))
            cuts,norms = steps(state)
            assert not cuts
            for nxt in norms - seen:
                seen.add(nxt)
                queue.append(nxt)
        return {"states":len(seen),"root_covers":sorted(covers)}

    table = {}
    for arm in "ac":
        cuts,norms = steps(signature(initial(arm,SIX),SIX))
        table[arm] = {key:closure(seeds) for key,seeds in
                      (("withdrawal_first",cuts),("normalization_first",norms))}
    return table


@lru_cache(None)
def probe(rows):
    # Native case metadata records the peak. The two leg guards use only rows and target.
    rank = packet_verifier.covering_number(tuple(map(frozenset,rows)))
    assert rank == model.tau(rows)
    case = universe.case("M1","layers",3,[1]*len(rows),1,rows,{"peak":rank})
    rec = mechanisms.packet_family(case)
    errors = packet_verifier.verify_record(case,rec)
    assert not errors, errors
    original = rec["facts"]["original_path"]
    prior = [list(row) for row in rows]
    pivot = original.index(prior)
    forward,reverse = pivot,len(original)-1-pivot
    assert bool(forward) == bool(reverse) == (rank>1)
    assert rec["path"][0] == original[0] and rec["path"][-1] == original[-1]
    return rank,forward,reverse,len(rec["path"])-1


def frame_screen(deep):
    sites = TEN if deep else SIX
    output = {}
    totals = {arm:Counter() for arm in "ac"}
    matched = 0
    example = None
    for tree,labels in product(layouts(deep),PALETTES):
        ends = []
        for arm in "ac":
            run = stock.run(tree,initial(arm,sites),labels)
            names = run["names"]
            idx = [i for i,n in enumerate(names) if n not in ("O","S","B")]
            ranks = []
            counts = totals[arm]
            for n,frame in enumerate(run["path"]):
                rows = tuple(tuple(j for j,z in enumerate(frame) if z & (1<<i)) for i in idx)
                rank,forward,reverse,certified = probe(rows)
                ranks.append(rank)
                counts["projected_frames"] += 1
                if rank>1:
                    counts["active_frames"] += 1
                    if example is None:
                        example = {"source":arm,"outer_preorder":names,"palette":labels,
                                   "edit_index":n,"receiver_sites":[names[i] for i in idx],
                                   "receiver_rows":["".join(labels[j] for j in row) for row in rows],
                                   "leg_edits":[forward,reverse],"certified_path_edits":certified}
            assert ranks[0] == ranks[-1] == 1
            counts["presentations"] += 1
            counts["ever_active"] += int(max(ranks)>1)
            counts["peak_cover"] = max(counts["peak_cover"],max(ranks))
            ends.append(run["end"])
        assert ends[0] == ends[1]
        matched += 1
    output["arms"] = {arm:dict(c) for arm,c in totals.items()}
    output["matched_terminal_tables"] = matched
    output["first_active_example"] = example
    return output


if __name__ == "__main__":
    print(json.dumps({"six_site_parent":check_parent(),"six_site_closure":closed_calls(),
                      "six_site_probe":frame_screen(False),"ten_site_probe":frame_screen(True)},
                     sort_keys=True,indent=2))
