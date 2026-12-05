"""Compare the first native receiver action in paired, verified v16.52 calls."""
from collections import Counter
from itertools import combinations, permutations, product
import json
import sys

from descendant_delivery import ARMS, EXACT, presentation, producer, verifier
from forced_pruning import ATOM


def edit(before, after, names, roles):
    index, = [i for i, (a, b) in enumerate(zip(before, after)) if a != b]
    bit = before[index] ^ after[index]
    assert bit.bit_count() == 1
    return (names[bit.bit_length() - 1], "+" if after[index] & bit else "-", roles[index])


def state_at_sites(table, names, roles, sites):
    return {site: sorted(z for z, row in zip(roles, table) if row >> names.index(site) & 1)
            for site in sites}


def checked_call(tree, start, trace=None):
    count = len(start)
    ranks = verifier.profile_check(tree, count, start)
    _, _, target = verifier.model(tree, ranks, count)
    path = producer.normalize(start, tree, count, ranks, trace=trace)
    verifier.path_check(tree, count, ranks, path, start, target)
    return ranks, target, path


def upward_run(order, flip_a, flip_b, roles, arm):
    tree, names, start = presentation(order, flip_a, flip_b, roles, ARMS[arm])
    ranks, target, path = checked_call(tree, start)
    children, parents, _ = verifier.topology(tree)
    ancestry = tuple(parents.get(i, -1) for i in children)
    moves = [edit(a, b, names, roles) for a, b in zip(path, path[1:])]
    # A basis vector per birth, encoded by disjoint powers of two. P1 sums
    # disjoint surviving origins and zero-extends a role on every gain.
    custody = [[1 << i if row >> i & 1 else 0 for i in children] for row in start]
    prior = tuple(row[0] for row in custody)
    for j, (site, sign, role) in enumerate(moves):
        v, z = names.index(site), roles.index(role)
        if sign == "+":
            assert custody[z][v] == 0
            continue
        fine = [i for i in children if path[j][z] >> i & 1]
        coarse = [i for i in children if path[j+1][z] >> i & 1]
        source = [custody[z][i] for i in fine]
        incoming = custody[z][v]
        receiver_prior = tuple(row[0] for row in custody)
        pushed = EXACT.push_between(ancestry, fine, coarse, source)
        custody[z][v] = 0
        for i, value in zip(coarse, pushed):
            custody[z][i] = int(value)
        if parents[v] == 0 and incoming:
            assert (site, role) == ("A", 1) and receiver_prior == prior
            assert custody[z][0] == (prior[z] | incoming)
            suffix = moves[j+1:]
            return dict(prior=prior, ranks=ranks, target=target, pre=path[j], post=path[j+1],
                        packet=sorted(names[i] for i in children if incoming >> i & 1),
                        root_post=custody[z][0], suffix=suffix,
                        local=[m for m in suffix if m[0] in ("A", "B", "C")])
    raise AssertionError("missing first delivery to root")


def first(moves):
    return moves[0] if moves else ("return",)


def upward():
    arms = ("A_only", "left_birth", "right_birth")
    expected = dict(A_only=["A"], left_birth=["A","A1"], right_birth=["A","A2"])
    counts = {a + "/" + b: Counter() for a, b in combinations(arms, 2)}
    firsts = Counter()
    examples = {}
    for order, fa, fb, roles in product(permutations("ABC"), (False, True), (False, True),
                                        permutations(range(4))):
        runs = {a: upward_run(order, fa, fb, roles, a) for a in arms}
        for a, b in combinations(arms, 2):
            x, y = runs[a], runs[b]
            assert x["packet"] == expected[a] and y["packet"] == expected[b]
            assert x["root_post"] != y["root_post"]
            assert all(x[k] == y[k] for k in ("prior", "ranks", "target"))
            stats = counts[a + "/" + b]
            stats["matched"] += 1
            for k in ("pre", "post", "suffix", "local"):
                stats[k + "_equal"] += int(x[k] == y[k])
            stats["next_global_equal"] += int(first(x["suffix"]) == first(y["suffix"]))
            stats["next_root_action_equal"] += int(first(x["local"]) == first(y["local"]))
        baseline = runs["A_only"]
        action = first(baseline["local"])
        firsts[action] += 1
        if "first" not in examples:
            examples["first"] = dict(order=order, roles=roles, packets=expected,
                                     pre=baseline["pre"], post=baseline["post"],
                                     next_global=first(baseline["suffix"]), next_root_action=action)
    return dict(comparisons=counts, example=examples["first"],
                root_action_counts=[dict(action=m, count=n) for m, n in sorted(firsts.items())])


def source_loss(tree, names, roles, initial, retained_bit):
    children, parents, _ = verifier.topology(tree)
    ancestry = tuple(parents.get(i, -1) for i in children)
    before = [tuple(i for i in children if mask >> i & 1) for mask in initial]
    lost = 1 - retained_bit
    z, site = roles.index(lost), names.index("B")
    receipt = ATOM.atomic(ancestry, before, z, site)
    fine, coarse = before[z], receipt["after"][z]
    # Unit origins encoded separately. The root keeps its birth and gains B's.
    pushed = EXACT.push_between(ancestry, fine, coarse, [1 << i for i in fine])
    assert pushed[coarse.index(0)] == 1 + (1 << site)
    start = [sum(1 << i for i in view) for view in receipt["after"]]
    assert verifier.profile_check(tree, len(roles), initial) == verifier.profile_check(tree, len(roles), start)
    assert receipt["parent"] == 0 and receipt["tau_before"] == receipt["tau_after"] == 2
    return start, dict(source="B", receiver="R", lost=lost, born="B", trigger=receipt["trigger"])


def leaf_overlap(table, names):
    x, y = names.index("X"), names.index("Y")
    return sum(bool(row >> x & 1 and row >> y & 1) for row in table)


def downward_run(order, leaf_order, roles, bit, asymmetric):
    tree = tuple(((), ()) if branch == "A" else () for branch in order)
    names = ["R"]
    for branch in order:
        names.append(branch)
        if branch == "A":
            names.extend(leaf_order)
    holdings = dict(R=(0, 1, 2, 3), A=(0, 1, 2), B=(0, 1), C=(3,), X=(2,),
                    Y=(0, 2) if asymmetric else (2,))
    initial = [sum(1 << i for i, n in enumerate(names) if z in holdings[n]) for z in roles]
    start, receipt = source_loss(tree, names, roles, initial, bit)
    assert state_at_sites(start, names, roles, ("B",)) == {"B": [bit]}
    captured = []
    def observe(frame, event, _arg):
        if event != "call" or frame.f_code is not producer.normalize.__code__:
            return
        outer = frame.f_back
        if outer.f_code is not producer._normalize.__code__ or frame.f_locals["t"] != ((), ()):
            return
        local = outer.f_locals
        assert local["t"] == tree and local["c"] == names.index("A")
        labels = tuple(roles[z] for z in local["labels"])
        prefix = local["path"]
        for snapshot in prefix:
            assert state_at_sites(snapshot, names, roles, ("A", "X", "Y")) == receiver
        args = frame.f_locals
        assert tuple(args["q"]) == (1,) and args["order"] is None
        assert roles[local["anchor"]] == labels[0] == bit
        captured.append((labels, len(prefix) - 1, tuple(args["state"])))

    receiver = state_at_sites(start, names, roles, ("A", "X", "Y"))
    previous = sys.getprofile()
    try:
        sys.setprofile(observe)
        ranks, endpoint, path = checked_call(tree, start)
    finally:
        sys.setprofile(previous)
    (labels, entry, local_start), = captured
    assert {z: mask for z, mask in zip(labels, local_start)} == {
        z: sum(1 << i for i, site in enumerate(("A", *leaf_order)) if z in receiver[site])
        for z in receiver["A"]
    }
    move = edit(path[entry], path[entry + 1], names, roles)
    assert move[0] == leaf_order[0] and move[1] == "+"
    # Re-run just the unchanged child entry point, decoding physical roles.
    local_names = ("A", *leaf_order)
    child_path = producer.normalize(list(local_start), ((), ()), len(labels), [1])
    assert edit(child_path[0], child_path[1], local_names, labels) == move
    leaf_counts = [leaf_overlap(snapshot, names) for snapshot in path[entry:entry+len(child_path)]]
    for stock, child in zip(path[entry:], child_path):
        assert state_at_sites(stock, names, roles, local_names) == state_at_sites(child, local_names, labels, local_names)
    assert len(leaf_counts) == len(child_path)
    return dict(receiver=receiver, ranks=ranks, endpoint=endpoint, labels=labels, move=move,
                receipt=receipt, initial=initial, leaf_counts=leaf_counts,
                entry=entry, start=start, path=path)


def downward():
    out = {}
    for asymmetric in (False, True):
        counts = {site: Counter() for site in "XY"}
        durations = {site: Counter() for site in "XY"}
        examples = {}
        for order, leaves, roles in product(permutations("ABC"), permutations("XY"),
                                             permutations(range(4))):
            zero, one, restored = [downward_run(order, leaves, roles, z, asymmetric)
                                   for z in (0, 1, 0)]
            assert restored == zero
            assert zero["initial"] == one["initial"]
            assert zero["receipt"]["lost"] == 1 and one["receipt"]["lost"] == 0
            assert zero["receiver"] == one["receiver"]
            assert zero["ranks"] == one["ranks"] and zero["endpoint"] == one["endpoint"]
            assert zero["labels"][0] == 0 and one["labels"][0] == 1
            site = leaves[0]
            stats = counts[site]
            stats["pairs"] += 1
            stats["both_source_triggers_false"] += int(not zero["receipt"]["trigger"] and
                                                       not one["receipt"]["trigger"])
            stats["first_write_changed"] += int(zero["move"] != one["move"])
            a, b = zero["leaf_counts"], one["leaf_counts"]
            assert a[0] == b[0] == 1
            expected_counts = (2, 1) if asymmetric and site == "X" else (1, 1)
            assert (a[1], b[1]) == expected_counts
            stats["first_overlap_changed"] += int(a[1] != b[1])
            # Count successive unequal overlap readings starting immediately
            # after the first local edit. Compare edit positions, never clocks.
            duration = 0
            for u, v in zip(a[1:], b[1:]):
                if u == v:
                    break
                duration += 1
            durations[site][duration] += 1
            if asymmetric and site == "Y":
                assert zero["move"] == one["move"] == ("Y", "+", 1)
            else:
                assert zero["move"] == (site, "+", 0) and one["move"] == (site, "+", 1)
            if site not in examples:
                examples[site] = dict(order=order, leaves=leaves, roles=roles, receiver=zero["receiver"],
                                      ranks=zero["ranks"], arguments=[zero["labels"], one["labels"]],
                                      cuts=[zero["receipt"],one["receipt"]],
                                      first_write=[zero["move"], one["move"]],
                                      leaf_overlap_along_child_call=[a, b])
        out["asymmetric" if asymmetric else "symmetric"] = dict(
            counts=counts, unequal_overlap_prefix=durations, examples=examples)
    return out


if __name__ == "__main__":
    print(json.dumps(dict(upward=upward(), downward=downward()), indent=2, sort_keys=True))
