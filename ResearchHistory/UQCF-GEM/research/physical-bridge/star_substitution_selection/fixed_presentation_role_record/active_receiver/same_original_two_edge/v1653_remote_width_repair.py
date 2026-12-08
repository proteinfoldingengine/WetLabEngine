"""Replay a remote support intervention and inspect the original recursive calls."""
from collections import Counter
from itertools import permutations, product
import json
import sys

from v1653_local_withdrawal_history import prepare, distance_from_cut
from v1653_live_withdrawal_screen import subtree_totals
from v1653_terminal_source_reachability import basis, edit_stream, producer, read, stock, verifier
from v1653_unique_grade_repair import candidates, updated

IDENTITY = (0, 1, 2, 3)
EXAMPLE = (0, 2, 1, 3)
LEAF_MASKS = (1, 4, 5)  # {0}, {2}, {0,2}


def fixture(left, right):
    tree, ranks, masks = prepare(8, False)
    ch, _, internal = verifier.topology(tree)
    fork = 12
    assert ch[fork] == [13, 14] and ch[2][1] == 26
    for v, holders in zip(ch[fork], (left, right)):
        for role in (0, 2):
            if holders & (1 << role):
                masks[role] |= 1 << v
            else:
                masks[role] &= ~(1 << v)
    ranks[internal.index(fork)] = 1 if left & right else 2
    assert producer.coordinate(masks, ch[fork]) == ranks[internal.index(fork)]
    assert verifier.profile_check(tree, 4, masks) == ranks
    return tree, ranks, masks


def observe(tree, ranks, start, order):
    """Read call frames without changing the original worker inputs or results."""
    start = [start[j] for j in order]
    expected, peak = stock(tree, ranks, start)
    outer_lifts, inner_lifts, returned, clearances = [], [], [], []

    def inspect(frame, event, answer):
        if frame.f_globals is not producer.__dict__:
            return
        code = frame.f_code
        f = frame.f_locals
        if code is producer.normalize.__code__ and event == "return" and f["t"] == tree[0]:
            returned.append(tuple(answer[-1]))
        if code is producer.lift_root_path.__code__ and event == "call":
            if f["tree"] not in (tree, tree[0]):
                return
            row = dict(state=tuple(f["state"]), plan=tuple(
                tuple(tuple(sorted(s)) for s in step) for step in f["root_path"]),
                start_at=len(frame.f_back.f_locals["path"])-1)
            (outer_lifts if f["tree"] == tree else inner_lifts).append(row)
        if code is producer.clear_role.__code__ and event == "call":
            caller = frame.f_back.f_locals
            if caller.get("tree") != tree:
                return
            child, x, y = f["child"], f["x"], f["y"]
            moved = [v for v in caller["proper"] if f["state"][x] & (1 << v)]
            clearances.append(dict(child=child, x=order[x], y=order[y],
                width=caller["width"][child], used=sorted(order[r] for r in caller["used"]),
                moved=moved, before=outer_lifts[-1]["start_at"]+len(caller["path"])-1))
    previous = sys.getprofile()
    sys.setprofile(inspect)
    try:
        path = producer.normalize(start, tree, 4, ranks)
    finally:
        sys.setprofile(previous)
    assert path == expected and len(outer_lifts) == 1
    edits = [(v, order[j], add) for v, j, add in edit_stream(path)]
    outer = outer_lifts[0]
    assert tuple(path[outer["start_at"]]) == outer["state"]
    # The first global child starts at site 1 and occupies consecutive preorder sites.
    local_roles = [j for j, mask in enumerate(start) if mask & 2]
    sites = producer.vertices(producer.layout(tree), 1)
    projection = tuple(sum(1 << n for n, v in enumerate(sites) if outer["state"][j] & (1 << v))
                       for j in local_roles)
    assert projection == returned[0]
    for item in clearances:
        moves = ([(v, item["y"], True) for v in item["moved"]]
                 + [(v, item["x"], False) for v in reversed(item["moved"])])
        assert edits[item["before"]:item["before"]+len(moves)] == moves
    inner_plan = inner_lifts[0]["plan"]
    # Site 2 is the first child in this recursive call. The first two changes
    # there are made by that call's root plan, before any outer clearance.
    inner_roles = [order[j] for j in local_roles]
    local_moves = []
    for a, b in zip(inner_plan, inner_plan[1:]):
        old, new = set(a[0]), set(b[0])
        if old != new:
            j, = old ^ new
            local_moves.append((2, inner_roles[j], j in new))
    assert local_moves[:2] == [e for e in edits if e[0] == 2][:2]
    return path, edits, dict(peak=peak, returned=returned[0], outer_plan=outer["plan"],
                             clearances=clearances, inner_site_moves=local_moves)


def one_edit_test():
    low, high = fixture(1, 5), fixture(1, 4)
    tree, ranks, masks = low
    ch, par, internal = verifier.topology(tree)
    assert tree == high[0] and [a ^ b for a, b in zip(masks, high[2])] == [1 << 14, 0, 0, 0]
    assert [v for v, a, b in zip(internal, ranks, high[1]) if a != b] == [12]
    distances = distance_from_cut(tree)
    assert (distances[14], distances[12]) == (11, 10)
    source = basis(len(ch), 26)
    parents = tuple(par.get(v, -1) for v in ch)
    outputs = []
    common = []
    for inputs in (low, high):
        tree, ranks, masks = inputs
        path, physical, trace = observe(tree, ranks, masks, EXAMPLE)
        at = [i for i, e in enumerate(physical) if e[0] == 2][1]
        reads = read(tree, path, source, [at, at+1, len(path)-1])
        assert reads[at][0] is None
        records = reads[at][1]
        totals = subtree_totals(ch, records)
        state = [(j, (path[at][EXAMPLE.index(j)] >> 2) & 1, int(records[EXAMPLE.index(j)][2]),
                  int(totals[EXAMPLE.index(j)][2])) for j in IDENTITY]
        common.append(state)
        options = [(e, after) for e, after, cost in candidates(tree, path[at], ranks) if cost <= 1]
        legal_losses = sorted(EXAMPLE[j] for (v,j,gain), after in options if v==2 and not gain)
        repairs = [(v, EXAMPLE[j], gain) for (v, j, gain), after in options
                   if updated(parents, path[at], records, (v,j,gain), after) == source]
        assert repairs == [(2, 3, False)] and reads[len(path)-1][0] == source
        # Compatible root source with the same masks and the same native actions.
        root = basis(len(ch), 0)
        control_path, control_peak = stock(tree, ranks, [masks[j] for j in EXAMPLE])
        assert control_path == path and control_peak == trace["peak"]
        assert all(record[0] == root for record in read(tree, control_path, root, [at, at+1]).values())
        width = producer.data(tree, ranks)[2][2]
        assert legal_losses == ([2, 3] if width==1 else [3])
        assert reads[at+1][0] == (None if width==1 else source)
        carried = reads[at+1][1][EXAMPLE.index(2)]
        assert (carried[1], carried[2]) == ((1,0) if width==1 else (0,1))
        outputs.append(dict(site_width=width, legal_loss_roles_at_site=legal_losses,
            before_edit=at, shared_site_fields=state, site_action=physical[at],
            earlier_site_action=[e for e in physical[:at] if e[0]==2],
            eligible_moves=len(options), faithful_repairs=repairs,
            next_read_faithful=reads[at+1][0]==source, terminal_read_faithful=True,
            role2_unit_at_site_after=int(reads[at+1][1][EXAMPLE.index(2)][2]),
            inner_site_plan=trace["inner_site_moves"]))
    assert common[0]==common[1]
    assert [x["next_read_faithful"] for x in outputs] == [False, True]
    assert [x["site_action"] for x in outputs] == [(2, 2, False), (2, 3, False)]
    assert outputs[0]["earlier_site_action"] == outputs[1]["earlier_site_action"] == [(2, 3, True)]
    return outputs


def parallel_forks():
    rows = []
    for two in (False, True):
        tree, ranks, masks = prepare(8, two)
        path, edits, trace = observe(tree, ranks, masks, IDENTITY)
        c, = [c for c in trace["clearances"] if c["child"] == 1 and c["x"] == 2]
        assert (c["y"], c["used"], c["width"]) == (1, [0, 2], 2)
        cut = edits.index((2, 2, False))
        assert c["before"] <= cut < c["before"] + 2*len(c["moved"])
        rows.append(dict(returned=trace["returned"], plan=trace["outer_plan"], **c,
                         cut_after=cut))
    left, right = rows
    assert left["returned"] != right["returned"] and left["plan"] == right["plan"]
    assert set(right["moved"]) - set(left["moved"]) == {15, 17}
    assert set(left["moved"]) <= set(right["moved"])
    return [dict(returned_rows=row["returned"], cut_after=row["cut_after"],
                 replacement=row["y"], subtree_role_set=row["used"],
                 moved_sites=row["moved"], width=row["width"]) for row in rows]


def order_census():
    peaks = Counter()
    words = {}
    for a, b in product(LEAF_MASKS, repeat=2):
        tree, ranks, masks = fixture(a, b)
        width = producer.data(tree, ranks)[2][2]
        for order in permutations(IDENTITY):
            path, peak = stock(tree, ranks, [masks[j] for j in order])
            peaks[peak] += 1
            word = tuple((order[j], gain) for v, j, gain in edit_stream(path) if v == 2)
            key = (order, width)
            assert words.setdefault(key, word) == word
    counts = Counter()
    switched = []
    for order in permutations(IDENTITY):
        retained = tuple((2, False) not in words[order, w] for w in (1, 2))
        counts[retained] += 1
        if retained == (False, True):
            switched.append(order)
    assert len(switched) == 6 and all(order[1]==2 for order in switched)
    return dict(tested_paths=sum(peaks.values()), peak_excursion_counts=dict(peaks),
                continuous_retention=[dict(width_one=a, width_two=b, orders=n)
                                      for (a,b),n in sorted(counts.items())],
                switched_orders=switched)


if __name__ == "__main__":
    print(json.dumps(dict(single_remote_membership=one_edit_test(),
                          parallel_forks=parallel_forks(), census=order_census()), indent=2))
