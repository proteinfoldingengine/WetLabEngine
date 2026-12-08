"""Conditional grade observer on the fixed stock relay. It never drives normalize."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement
import json

from v1653_disagreement_trigger_test import observed, reader
from v1653_return_joint_grade import members, stock
from v1653_stock_arrival_pair import producer, verifier, edit_stream


def joint(parents, views, grades):
    try:
        return reader.glue_many(parents, views, grades, positive=True)
    except ValueError as error:
        if error.args != ("incompatible overlap sources",):
            raise
        return None


def from_current(parents, views, grades):
    """Grade correction assuming a faithful cover followed by at most one empty gain."""
    mismatch = []
    for site in set().union(*map(set, views)):
        chain = tuple(reversed(reader.ancestors(parents, site)))
        amounts = {j: reader.push(parents, view, chain, grades[j])[-1]
                   for j, view in enumerate(views) if site in view}
        if len(set(amounts.values())) > 1:
            mismatch.append((site, amounts))
    if not mismatch:
        return grades, None
    if len(mismatch) != 1:
        raise ValueError("multiple disputed sites")
    site, amounts = mismatch[0]
    blanks = [j for j, amount in amounts.items() if amount == 0]
    positives = {amount for amount in amounts.values() if amount > 0}
    if len(blanks) != 1 or len(positives) != 1 or any(a < 0 for a in amounts.values()):
        raise ValueError("incompatible with one empty gain")
    j, = blanks
    amount, = positives
    row = dict(zip(views[j], grades[j]))
    if site == 0 or any(parents[v] == site for v in row) or row[parents[site]] < amount:
        raise ValueError("no positive leaf correction")
    row[parents[site]] -= amount
    row[site] += amount
    result = list(grades)
    result[j] = tuple(row[v] for v in views[j])
    return tuple(result), (j, site, amount)


def compatible_predecessors(parents, views, grades):
    """Independent brute force: undo every possible single empty insertion."""
    hits = []
    for j, view in enumerate(views):
        elsewhere = set().union(*(v for k,v in enumerate(views) if k != j))
        for site, value in zip(view, grades[j]):
            if site == 0 or value or site not in elsewhere or any(parents[v]==site for v in view):
                continue
            old_views, old_grades = list(views), list(grades)
            old_views[j] = tuple(v for v in view if v != site)
            old_grades[j] = reader.push(parents, view, old_views[j], grades[j])
            reconstructed = joint(parents, old_views, old_grades)
            if reconstructed is not None:
                hits.append((j,site,reconstructed))
    return hits


def step(parents, before, after, grades, allow):
    """No original global grade, proposed amount or explicit repair address is an input."""
    role, = [j for j in range(len(before)) if before[j] != after[j]]
    old, new = before[role], after[role]
    site, = set(old).symmetric_difference(new)
    out = list(grades)
    if site in old:
        out[role] = reader.push(parents, old, new, grades[role])
        return tuple(out), False

    old_values = dict(zip(old, grades[role]))
    out[role] = tuple(old_values.get(v, 0) for v in new)
    needs_write = joint(parents, after, out) is None
    if not needs_write or not allow:
        return tuple(out), needs_write

    # A holder can operate on its own chart. Only the newly exposed subtree
    # total is additional scalar information for this receiver.
    chain = tuple(reversed(reader.ancestors(parents, site)))
    choices = []
    for j, donor in enumerate(before):
        if site not in donor:
            continue
        patch = reader.push(parents, donor, chain, grades[j])
        result = reader.glue(parents, old, chain, grades[role], patch, positive=True)
        assert tuple(sorted(set(old) | set(chain))) == new
        delta = patch[-1]
        scalar_update = dict(old_values)
        scalar_update[site] = delta
        scalar_update[parents[site]] -= delta
        assert tuple(scalar_update[v] for v in new) == result
        choices.append(result)
    assert choices and all(x == choices[0] for x in choices)
    out[role] = choices[0]
    return tuple(out), needs_write


def relay():
    tree = (producer.T, (), ())
    ranks, start = [2, 1], [95, 47]
    path, peak = stock(tree, ranks, start)
    assert peak == 0
    children, pp, _ = verifier.topology(tree)
    parents = tuple(pp.get(i, -1) for i in children)
    end = next(i for i in range(1,len(path)) if path[i] == start)
    assert end == 10 and len(path)-1 == 13
    moves = edit_stream(path[:end+1])
    views = [tuple(members(mask, len(children)) for mask in frame) for frame in path[:end+1]]
    gains = [i for i, (_,_,add) in enumerate(moves, 1) if add]
    assert gains == [1, 6, 7, 8, 9]

    def initial(src):
        return tuple(reader.push(parents, tuple(children), v, src) for v in views[0])

    def full_replay(src, blind_counts=None):
        grades = initial(src)
        needed = []
        for i in range(1, len(views)):
            previous = grades
            grades, flag = step(parents, views[i-1], views[i], grades, True)
            assert joint(parents, views[i], grades) == src
            if blind_counts is not None:
                trial, _ = step(parents, views[i-1], views[i], previous, False)
                fixed, address = from_current(parents, views[i], trial)
                assert fixed == grades
                site, role, gain = moves[i-1]
                if flag:
                    assert gain and address == (role,site,grades[role][views[i][role].index(site)])
                    assert compatible_predecessors(parents, views[i], trial) == [(role,site,src)]
                    blind_counts["repaired_empty_gain"] += 1
                else:
                    assert address is None
                    blind_counts["clean_gain" if gain else "loss"] += 1
                assert from_current(parents, views[i], grades) == (grades,None)
            if flag:
                needed.append(i)
        assert grades == initial(src)
        return tuple(needed)

    point = {}
    worker_signatures = []
    for v in children:
        src = tuple(F(i==v) for i in children)
        point[v] = full_replay(src)
        traced, calls, edits = observed(producer.normalize, start, tree, 2, ranks)
        assert traced == path and all(module=="worker" for module, name in calls)
        worker_signatures.append((calls, edits))
    assert all(sig == worker_signatures[0] for sig in worker_signatures)
    assert point == {0:(), 1:(6,), 2:(6,7), 3:(6,8), 4:(1,6,9), 5:(), 6:()}

    first_fail = Counter()
    blind_counts = Counter()
    count = 0
    for multiset in combinations_with_replacement(children, 4):
        count += 1
        src = tuple(F(multiset.count(v), 4) for v in children)
        needed = set(full_replay(src, blind_counts))
        assert needed == set().union(*(point[v] for v in multiset))
        for mask in range(1 << len(gains)):
            allowed = {i for bit,i in enumerate(gains) if mask & (1 << bit)}
            expected = min(needed-allowed, default=0)
            grades = initial(src)
            stop = 0
            for i in range(1, len(views)):
                grades, _ = step(parents, views[i-1], views[i], grades, i in allowed)
                if joint(parents, views[i], grades) != src:
                    stop = i
                    break
            assert stop == expected
            first_fail[stop] += 1
    assert count == 210 and sum(first_fail.values()) == 6720

    # Delete the first feedback opportunity and compare the complete arrays.
    erased = []
    for v in (1,4):
        grades = initial(tuple(F(i==v) for i in children))
        history = [grades]
        for i in range(1,5):
            grades, _ = step(parents, views[i-1], views[i], grades, False)
            history.append(grades)
        erased.append(history)
    assert [a==b for a,b in zip(*erased)] == [False,False,False,False,True]
    # Cross-history equality is distinct from current compatibility. At frame
    # four the full records already coincide; check what the predicate can see.
    _, flag_at_four = from_current(parents, views[4], erased[0][4])
    assert flag_at_four is None and joint(parents, views[4], erased[0][4]) == tuple(
        F(i==1) for i in children)

    # Candidate refusal can carry a bit on a promised binary alphabet. Its
    # magnitude ambiguity is directly visible on the five-source quarter grid.
    comparisons = []
    for k in range(5):
        leaf = F(k,4)
        src = tuple(leaf if v==4 else 1-leaf if v==1 else 0 for v in children)
        old = initial(src)
        assert dict(zip(views[0][1], old[1]))[1] == 1
        candidate, refused = step(parents, views[0], views[1], old, False)
        binary = list(candidate)
        if refused:
            vals = dict(zip(views[1][1], candidate[1]))
            vals[4], vals[1] = vals[1], 0
            binary[1] = tuple(vals[v] for v in views[1][1])
        fixed, _ = step(parents, views[0], views[1], old, True)
        assert joint(parents, views[1], fixed)==src
        bit_only_ok = joint(parents, views[1], binary)==src
        assert (refused, bit_only_ok) == (k>0,k in (0,4))
        comparisons.append(dict(leaf_amount=str(leaf),refused=refused,
                                whole_parent_on_refusal_faithful=bit_only_ok))
    return dict(stock_edits=len(path)-1, whole_table_return=end, gain_edits=gains,
                point_sources_required=point, quarter_grid_sources=count,
                schedules_per_source=32, first_unfaithful_edit=dict(sorted(first_fail.items())),
                first_equal_array_when_first_write_missed=4, matched_first_gain=comparisons,
                frame_four_current_dispute=None, frame_four_reconstructed_site=1,
                current_cover_test=dict(blind_counts),
                grade_calls_in_observed_stock_normalizer=0)


def multiple_holders():
    # A separate non-leaf gain with two differently resolved donors. Their
    # raw values at the gained site differ, but the projected amounts agree.
    parents = (-1,0,1,1)
    pre = ((0,), (0,1,2), (0,1,3))
    post = ((0,1), pre[1], pre[2])
    src = (F(1,8), F(1,8), F(2,8), F(4,8))
    views = tuple(range(4))
    grades = tuple(reader.push(parents, views, v, src) for v in pre)
    raw = [dict(zip(v,z))[1] for v,z in zip(pre[1:],grades[1:])]
    assert raw == [F(5,8), F(3,8)]
    for order in [(0,1,2), (2,0,1), (2,1,0)]:
        old, new, values = [tuple(arr[j] for j in order) for arr in (pre,post,grades)]
        fixed, refused = step(parents, old, new, values, True)
        assert refused and joint(parents, new, fixed)==src
        assert fixed[order.index(0)]==(F(1,8), F(7,8))
        trial, _ = step(parents, old, new, values, False)
        assert from_current(parents, new, trial) == (fixed, (order.index(0),1,F(7,8)))
        # Change vertex names and chart presentation, including the root's
        # position in each chart. The diagnostic has no scan-order tie-break.
        rename = (0,3,1,2)
        pp = [-1]*len(parents)
        for v in range(1,len(parents)):
            pp[rename[v]] = rename[parents[v]]
        renamed = tuple(tuple(rename[v] for v in reversed(view)) for view in new)
        reversed_rows = tuple(tuple(reversed(row)) for row in trial)
        expected = tuple(tuple(reversed(row)) for row in fixed)
        assert from_current(tuple(pp), renamed, reversed_rows) == (
            expected, (order.index(0),rename[1],F(7,8)))
    return dict(raw_at_site=list(map(str,raw)), common_subtree_amount="7/8",
                receiver_after=["1/8","7/8"])


if __name__ == "__main__":
    print(json.dumps(dict(relay=relay(), donor_control=multiple_holders()), indent=2))
