"""Finite physical-set reconstruction. No imports from either archived worker or replay."""
from collections import Counter
from copy import deepcopy
from itertools import combinations, permutations, product
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRIOR = dict(R="ab", U="a", V="a", C="ab", D="b", E="b")
PARENT = dict(U="R", V="R", C="R", D="C", E="C")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def drops(rows):
    return [(v, x) for v in PARENT for x in rows[v]
            if len(rows[v]) > 1 and all(x not in rows[c] for c, p in PARENT.items() if p == v)]


def covers(rows):
    return [tuple(group) for n in (1, 2) for group in combinations("ab", n)
            if all(set(group) & rows[v] for v in "UVC")]


def witnesses(rows):
    return [(u, v, x) for u, v in combinations("UVC", 2) for x in sorted(rows[u] & rows[v])]


def run(row):
    order, tips, labels = row["order"], row["tips"], row["labels"]
    sites = "R" + order.replace("C", "C" + tips)
    root_children = list(order)
    require(list(sites) == row["sites"], "site decoding")
    before = {v: set(xs) for v, xs in PRIOR.items()}
    require(drops(before) == [("C", "a")], "unique legal deletion")
    after = deepcopy(before)
    after["C"].remove("a")
    require(drops(after) == [], "terminal under pure deletion")
    require(covers(before) == [("a",), ("a", "b")] and covers(after) == [("a", "b")], "trigger")
    require(witnesses(after) == [("U", "V", "a")], "first anchor")

    def encode(rows):
        return [sum(1 << i for i, v in enumerate(sites) if x in rows[v]) for x in labels]

    def views(rows):
        return [[i for i, v in enumerate(sites) if x in rows[v]] for x in labels]

    expected_receipt = dict(version="16.26", genesis="v16.26-common-genesis",
                            parents=[-1] + [sites.index(PARENT[v]) for v in sites[1:]],
                            before=views(before), after=views(after), index=labels.index("a"),
                            leaf=sites.index("C"), parent=0, tau_before=1, tau_after=2,
                            h_before=1, h_after=2, delta_h=1, trigger=True)
    require(expected_receipt == row["receipt"], "receipt and physical identity")
    first, second = labels
    outcome = []
    for arm in ("cut", "direct"):
        state = deepcopy(after if arm == "cut" else before)
        frames = [encode(state)]

        def write(site, role, add):
            require((role in state[site]) != add, "primitive edit")
            if add:
                state[site].add(role)
            else:
                state[site].remove(role)
            require(all(state[c] and state[c] <= state[p] for c, p in PARENT.items()), "nesting")
            frames.append(encode(state))

        if arm == "cut":
            for child, wanted in zip(root_children, (first, second, first)):
                [old] = state[child]
                if old == wanted:
                    continue
                region = child + (tips if child == "C" else "")
                for v in region:
                    write(v, wanted, True)
                for v in reversed(region):
                    write(v, old, False)
            anchor, target = [["U", "V"], "a"], [2, 1]
        else:
            for child in root_children:
                for role in labels:
                    if role not in state[child]:
                        write(child, role, True)
            for child in root_children:
                if child == "C":
                    for tip in tips:
                        write(tip, "a", True)
                    for tip in tips:
                        write(tip, second, False)
                write(child, second, False)
            anchor, target = None, [1, 1]
        actual = row[arm]
        require(frames == actual["path"], f"{arm} full physical path")
        require(actual["anchor"] == anchor and actual["target"] == target, f"{arm} anchor and profile")
        require(all(state[v] == state["D"] for v in "CE"), "receiver equality at return")
        for v in tips:
            has = [bool(frame[labels.index("a")] & (1 << sites.index(v))) for frame in frames]
            require(not has[0], "initial receiver")
            if arm == "cut" and any(has):
                require(all(has[has.index(True):]), "continuous retention on cut arm")
        outcome.append("a" in state["D"])
    # A compact rank-two initializer gives (first,second,first) up to its named relabeling.
    aliases = []
    for mode in ("identity", "reversal", "cyclic"):
        left, middle = (first, second) if mode == "identity" else (second, first)
        root_rows = dict(zip(order, (left, middle, left)))
        if all({role} == after[v] for v, role in root_rows.items()):
            aliases.append([mode, "compact"])
    # Inflation accepts adding the previously absent label to a singleton root child
    # carrying the repeated outer label: the new incidence does not cover all three.
    require(aliases == row["initializer_aliases"], "all initializer aliases")
    return (*outcome, bool(aliases))


def validate(rows):
    expected = {("".join(o), t, l) for o in permutations("CUV") for t, l in product(("DE","ED"), ("ab","ba"))}
    actual = [(r["order"], r["tips"], r["labels"]) for r in rows]
    require(len(actual) == len(expected) and set(actual) == expected, "presentation identities")
    return Counter(run(row) for row in rows)


def main():
    rows = json.loads((HERE / "paths.json").read_text())
    counts = validate(rows)
    bad = {}
    def rejected(name, mutated):
        try:
            validate(mutated)
        except ValueError as exc:
            bad[name] = str(exc)
            return
        raise AssertionError(f"corruption accepted: {name}")
    rejected("missing", rows[1:])
    rejected("duplicated", rows + [rows[0]])
    rejected("substituted", rows[:-1] + [rows[0]])
    for key in ("wrong_source_label", "protected_b", "precursor_as_post", "wrong_anchor_label", "receiver_path", "invented_alias"):
        data = deepcopy(rows)
        r = data[0]
        if key == "wrong_source_label":
            r["receipt"]["index"] = 1
        elif key == "protected_b":
            r["receipt"]["after"] = deepcopy(r["receipt"]["before"])
            r["receipt"]["after"][1].remove(r["sites"].index("C"))
        elif key == "precursor_as_post":
            r["cut"]["path"][0] = r["direct"]["path"][0]
        elif key == "wrong_anchor_label":
            r["cut"]["anchor"][1] = "b"
        elif key == "receiver_path":
            r["cut"]["path"][4][0] ^= 1 << r["sites"].index("D")
        else:
            r["initializer_aliases"].append(["identity", "inflated"])
        rejected(key, data)
    results = [dict(cut_retains_a=c, direct_retains_a=d, compact_alias=h, presentations=n)
               for (c,d,h), n in sorted(counts.items())]
    print(json.dumps(dict(outcomes=results, presentations=len(rows), controls=bad), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
