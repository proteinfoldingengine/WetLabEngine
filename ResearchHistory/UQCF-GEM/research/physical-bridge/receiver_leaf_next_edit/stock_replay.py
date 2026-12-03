"""Check the original full call, its composition, and the matched control, offline."""
import json
import sys
from collections import Counter
from itertools import permutations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "stock/v53"))
import producer as p
import verifier as v

TREE = (p.L, p.L, p.T, p.T)
RANKS = [2, 2, 3]
START = [459, 701, 1153]
K = 3


def holdings(state, site):
    return {label for label, mask in enumerate(state) if mask & (1 << site)}


def child_run(state, tree, ranks, i):
    nodes, targets, _ = p.data(tree, ranks)
    child = nodes[0][i]
    sites = p.vertices(nodes, child)
    labels = sorted(holdings(state, child))
    raw = [sum(1 << pos for pos, site in enumerate(sites) if state[label] & (1 << site))
           for label in labels]
    local_ranks = [targets[u] for u in sites if u in targets]
    trace = []
    local = p.normalize(raw, tree[i], len(labels), local_ranks, trace=trace)
    region = sum(1 << v for v in sites)
    path = []
    for step in local:
        full = [mask & ~region for mask in state]
        for mask, label in zip(step, labels):
            full[label] |= sum(1 << site for pos, site in enumerate(sites) if mask & (1 << pos))
        path.append(full)
    anchor = None
    if trace and trace[0]["kind"] == "anchor":
        anchor = (labels[trace[0]["label"]], [nodes[child][j] for j in trace[0]["pair"]])
    return path, anchor


def lift(state, tree, ranks):
    nodes, _, widths = p.data(tree, ranks)
    children = nodes[0]
    order = list(range(K))
    roots = [holdings(state, c) for c in children]
    targets = p.palettes(order, [widths[c] for c in children], ranks[0])
    steps = [[row.copy() for row in roots]]
    assert len(children) == 4 and ranks[0] == 2
    for add in (True, False):
        for i, row in enumerate(roots):
            for label in order:
                if add and label not in row:
                    row.add(label)
                elif not add and label not in targets[i]:
                    row.remove(label)
                else:
                    continue
                steps.append([s.copy() for s in roots])
    return p.lift_root_path(state, tree, ranks, steps, order, [])


def phases(start, tree, ranks, watched):
    full = [start]
    observations = []
    for phase in range(2):
        if phase == 1:
            full.extend(lift(full[-1], tree, ranks)[1:])
        for i in range(4):
            child, anchor = child_run(full[-1], tree, ranks, i)
            if i == watched:
                observations.append((len(full)-1, child, anchor))
            full.extend(child[1:])
    actual = p.normalize(start, tree, K, ranks)
    assert full == actual
    goal = v.model(tree, ranks, K)[2]
    peak = v.path_check(tree, K, ranks, actual, start, goal)
    return actual, observations, peak


def edits(path):
    for before, after in zip(path, path[1:]):
        diff = [(j, (a ^ b).bit_length()-1, b > a)
                for j, (a,b) in enumerate(zip(before, after)) if a != b]
        assert len(diff) == 1
        yield diff[0]


def direct():
    path, (first, second), peak = phases(START, TREE, RANKS, 2)
    index, actual, choice = second
    assert first[0] == 0 and first[2] == (1,[4,5]) and index == 16
    assert first[1] == path[:3]
    assert list(edits(first[1])) == [(0,4,True),(1,4,False)]
    assert all(not state[1] & 16 for state in path[2:17])
    assert actual == path[16:] and choice == (2,[4,6])
    assert list(edits(actual))[0] == (1,4,True)
    assert all(state[1] & 16 for state in path[17:])
    assert all(holdings(state, 4) for state in path)
    # Test a deletion intervention at its actual boundary. Child 7's first pass
    # contributes zero edits even with the contracted incidence restored.
    prior = path[1]
    assert child_run(prior, TREE, RANKS, 3)[0] == [prior]
    real_lift, alternative_lift = lift(path[2],TREE,RANKS), lift(prior,TREE,RANKS)
    assert len(real_lift) == len(alternative_lift) == 15
    for a,b in zip(real_lift,alternative_lift):
        assert [x ^ y for x,y in zip(a,b)] == [0,16,0]
    restored = alternative_lift[-1]
    assert v.profile_check(TREE,K,actual[0]) == v.profile_check(TREE,K,restored) == RANKS
    control, other = child_run(restored,TREE,RANKS,2)
    assert other == (1,[4,5]) and list(edits(control))[0] == (2,4,False)
    assert actual[1:] == control
    # Invoke the literal vacancy consumer in the second child's own coordinates.
    # In the factual path no child trims precede this first target-role transport.
    def helper_at_leaf_four(state):
        palette = sorted(holdings(state, 3))
        batch = [sum(1 << pos for pos, site in enumerate((3,4,5,6))
                     if state[label] & (1 << site)) for label in palette]
        attempted = []
        try:
            p.replace_role(batch, p.layout(p.T), 1, palette.index(2), palette.index(1), attempted)
        except ValueError as e:
            assert not attempted and str(e) == "role destination occupied"
            return []
        return attempted

    assert helper_at_leaf_four(actual[0]) == [[7,11], [7,9]]
    assert helper_at_leaf_four(restored) == []
    # After correction, child 7 is already canonical in both arms.
    assert child_run(control[-1],TREE,RANKS,3)[0] == [control[-1]]
    counterpath = path[:2] + alternative_lift[1:] + control[1:]
    assert v.path_check(TREE,K,RANKS,counterpath,START,path[-1]) == 1
    return dict(start=START, rank=RANKS, contracted_label=1, site=4, cut_frame=2,
                cut_before=path[1], cut_after=path[2], first_anchor=first[2],
                second_entry=index, second_anchor=choice, actual_input=actual[0],
                restored_input=restored, restored_anchor=other, actual_edits=list(edits(actual)),
                restored_edits=list(edits(control)), full_edits=len(path)-1,
                alternative_full_edits=len(counterpath)-1, endpoint=path[-1],
                stock_peak=peak, physical_label_one_local_indices=[sorted(holdings(s,3)).index(1) for s in (START,actual[0])],
                same_label_at_site_four_from_frame=17)


def presentations():
    nodes = p.layout(TREE)
    ranks_by_old_vertex = dict(zip((0,3,7), RANKS))
    counts = Counter()
    for roots in permutations(range(4)):
        tree = tuple(TREE[b] for b in roots)
        watched = roots.index(2)
        for leaves in permutations((4,5,6)):
            physical = [0]
            for b in roots:
                branch = nodes[0][b]
                physical.extend([branch, *(leaves if b == 2 else nodes[branch])])
            ranks = [ranks_by_old_vertex[u] for u in physical if u in ranks_by_old_vertex]
            for labels in permutations(range(K)):
                start = [sum(1 << j for j,site in enumerate(physical) if START[z] & (1 << site))
                         for z in labels]
                path, (first,second), peak = phases(start,tree,ranks,watched)
                assert peak <= 1
                counts["presentations"] += 1
                def original_edits(frames):
                    return [(labels[z],physical[site],add) for z,site,add in edits(frames)]
                before = original_edits(path[:second[0]+1])
                cut = (1,4,False)
                if cut not in before:
                    continue
                counts["same_cut_before_reread"] += 1
                j = max(n for n,e in enumerate(before) if e == cut)
                if (1,4,True) in before[j+1:]:
                    continue
                counts["vacancy_persists_to_reread"] += 1
                later = original_edits(second[1])
                if not later or later[0] != (1,4,True):
                    continue
                counts["next_edit_reacquires_same_label_at_site"] += 1
                original_label = labels.index(1)
                bit = 1 << physical.index(4)
                if not all(frame[original_label] & bit for frame in path[second[0]+1:]):
                    continue
                counts["holds_continuously_to_return"] += 1
                restored = path[second[0]][:]
                restored[original_label] |= bit
                if v.profile_check(tree,K,restored) != ranks:
                    continue
                control, other = child_run(restored,tree,ranks,watched)
                if (original_edits(control)[:1] == [(2,4,False)] and
                    labels[second[2][0]] == 2 and labels[other[0]] == 1 and
                    {physical[u] for u in second[2][1]} == {4,6} and
                    {physical[u] for u in other[1]} == {4,5} and second[1][1:] == control and
                    cut in original_edits(first[1])):
                    counts["full_focal_reread_contrast"] += 1
    assert counts["presentations"] == 864
    return counts


if __name__ == "__main__":
    print(json.dumps(dict(default=direct(), reorderings=presentations()),indent=2,sort_keys=True))
