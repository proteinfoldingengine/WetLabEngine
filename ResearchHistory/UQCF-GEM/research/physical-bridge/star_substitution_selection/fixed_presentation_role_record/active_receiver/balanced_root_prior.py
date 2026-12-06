"""Match two actual child-to-root packets at an identical complete tagged root prior."""
from collections import Counter
from itertools import permutations, product
import json

from descendant_delivery import EXACT, producer, verifier


def run_arm(order, a, b, roles, swapped):
    tree = tuple(() if branch == "C" else ((), ()) for branch in order)
    names = ["R"]
    for branch in order:
        names.append(branch)
        if branch != "C":
            names.extend(branch + x for x in (a if branch == "A" else b))
    holdings = dict(R=range(5), A=range(4), B=range(4), C=(4,),
                    AX=(2, int(swapped)), BX=(2, 1-int(swapped)), AY=(3,), BY=(3,))
    start = [sum(1 << i for i, n in enumerate(names) if z in holdings[n]) for z in roles]
    q = verifier.profile_check(tree, 5, start)
    _, _, target = verifier.model(tree, q, 5)
    trace = []
    path = producer.normalize(start, tree, 5, q, trace=trace)
    peaks = verifier.path_check(tree, 5, q, path, start, target)
    nodes, parents, _ = verifier.topology(tree)
    ancestry = tuple(parents.get(i,-1) for i in nodes)
    owners = [[1 << i if row >> i & 1 else 0 for i in nodes] for row in start]
    moves = []
    cuts = {}
    for j, (before, after) in enumerate(zip(path, path[1:])):
        z, = [k for k in range(5) if before[k] != after[k]]
        bit = before[z] ^ after[z]
        site = bit.bit_length() - 1
        plus = bool(after[z] & bit)
        moves.append((names[site], roles[z], "+" if plus else "-"))
        if plus:
            assert not owners[z][site]
            continue
        p = parents[site]
        packet = owners[z][site]
        key = (names[site], roles[z])
        if p == 0 and key not in cuts:
            cuts[key] = dict(step=j+1, prior=tuple(row[0] for row in owners),
                             before=before, after=after, packet=packet)
        fine = [i for i in nodes if before[z] >> i & 1]
        coarse = [i for i in nodes if after[z] >> i & 1]
        pushed = EXACT.push_between(ancestry, fine, coarse, [owners[z][i] for i in fine])
        assert not packet & owners[z][p]
        owners[z][p] |= packet
        owners[z][site] = 0
        assert tuple(owners[z][i] for i in coarse) == tuple(pushed)
    return dict(names=names, cuts=cuts, moves=moves, ranks=q, target=target,
                total_by_role=[r.bit_count() for r in start],
                total_by_site=[sum(r >> i & 1 for r in start) for i in nodes],
                initial=start, trace=trace, steps_peaks=(len(moves),peaks))


def census():
    counts = Counter()
    canonical = None
    for outer, a, b, roles in product(permutations("ABC"), permutations("XY"),
                                      permutations("XY"), permutations(range(5))):
        left, right = [run_arm(outer, a, b, roles, s) for s in (False, True)]
        for key in ("ranks", "target", "total_by_role", "total_by_site", "names"):
            assert left[key] == right[key]
        counts["paired_presentations"] += 1
        counts["same_verifier_steps_and_peaks"] += left["steps_peaks"] == right["steps_peaks"]
        counts["same_outer_trace"] += left["trace"] == right["trace"]
        matched = False
        for key in sorted(left["cuts"].keys() & right["cuts"].keys()):
            u, v = left["cuts"][key], right["cuts"][key]
            counts["common_first_cut_keys"] += 1
            if u["packet"].bit_count() == v["packet"].bit_count():
                continue
            if not all(u[f] == v[f] for f in ("prior", "before", "after")):
                continue
            counts["contrasting_packets_matched_prior_and_tables"] += 1
            suffix = left["moves"][u["step"]:]
            same_suffix = suffix == right["moves"][v["step"]:]
            counts["opposing_suffixes"] += not same_suffix
            matched |= same_suffix
            if same_suffix and (outer, a, b, roles, key) == (
                tuple("ABC"), tuple("XY"), tuple("XY"), tuple(range(5)), ("B", 1)
            ):
                names = left["names"]
                def decode(bits):
                    return [n for i,n in enumerate(names) if bits >> i & 1]
                canonical = dict(names=names, totals=left["total_by_role"],
                                 site_totals=left["total_by_site"], cut=key,
                                 cut_steps=[u["step"],v["step"]], pre=u["before"], post=u["after"],
                                 prior_birth_sites_by_role=[decode(mask) for mask in u["prior"]],
                                 packets=[decode(row["packet"]) for row in (u,v)], suffix=suffix)
        counts["pairs_with_strict_match_and_equal_suffix"] += matched
    assert canonical is not None and canonical["packets"] == [["B","BX"], ["B"]]
    return dict(counts=dict(sorted(counts.items())), canonical=canonical)


if __name__ == "__main__":
    print(json.dumps(census(), sort_keys=True, indent=2))
