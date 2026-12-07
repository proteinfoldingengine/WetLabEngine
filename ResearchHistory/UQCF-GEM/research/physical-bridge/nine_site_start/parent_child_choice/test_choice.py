"""Same-state fork: an allowed leaf gain competes with the only parent loss."""
from collections import Counter
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "target_free"))
import compare as prior

nine = prior.nine
children = nine.producer.layout(nine.tree)
parent = prior.parents(children)


def toggle(frame, site, label):
    out = frame.copy()
    out[label] ^= 1 << site
    return out


def holdings(frame, site):
    return {i for i, mask in enumerate(frame) if mask & (1 << site)}


def menus(frame):
    """Enumerate stock-admitted toggles, checking equality against local guards."""
    local, stock = set(), set()
    for site in range(len(parent)):
        row = holdings(frame, site)
        for label in range(len(frame)):
            gaining = label not in row
            move = (site, label, "+" if gaining else "-")
            try:
                nine.verifier.profile_check(nine.tree, 6, toggle(frame, site, label))
            except nine.verifier.InterfaceNotPreserved:
                pass
            else:
                stock.add(move)
            if site == 0:
                continue
            if gaining and label in holdings(frame, parent[site]):
                local.add(move)
            if not gaining and len(row) > 1 and all(
                    label not in holdings(frame, kid) for kid in children[site]):
                local.add(move)
    assert stock == local
    return stock


def hull(frame):
    out = prior.view_hull(frame, children, parent)
    assert prior.support_hull(frame, children) == out
    return out


def stock_loss(frame, site, label):
    cols = [[v for v in range(9) if col & (1 << v)] for col in frame]
    try:
        receipt = prior.engine.atomic(parent, cols, label, site)
    except ValueError as exc:
        return str(exc)
    prior.verify.verify_atomic(receipt)
    assert [sum(1 << v for v in c) for c in receipt["after"]] == toggle(frame, site, label)
    return "accepted"


def symmetry(frame, menu):
    l, r = children[2]
    (a,), (b,) = holdings(frame, l), holdings(frame, r)
    assert a != b
    sites, labels = list(range(9)), list(range(6))
    sites[l], sites[r] = r, l
    labels[a], labels[b] = b, a
    assert nine.rename(prior.remap_sites(frame, sites), labels) == frame
    assert {(sites[v], labels[z], sign) for v, z, sign in menu} == menu
    return dict(swapped_sites=[l, r], swapped_labels=[a, b])


def compare_leaf_gain(extra, base, z, leaf):
    gained = toggle(extra, leaf, z)
    assert (leaf, z, "+") in menus(extra) and (leaf, z, "+") not in menus(base)
    assert hull(gained) == gained and gained[z] == extra[z] | (1 << leaf)
    assert stock_loss(extra, 2, z) == "accepted"
    refusal = stock_loss(gained, 2, z)
    assert refusal == "non-leaf" and stock_loss(gained, leaf, z) == "accepted"
    assert toggle(gained, leaf, z) == extra and (2, z, "+") in menus(base)
    return dict(leaf=leaf, after_gain=gained, after_hull=hull(gained),
                addressed_parent_loss=refusal, reverse_leaf_loss="accepted")


def first(path):
    if len(path) == 1:
        return None
    (v, z), = prior.edits(path[0], path[1])
    return v, z, "+" if path[1][z] & (1 << v) else "-"


def stock_runs(base, extra, z, physical):
    physical_base, physical_extra = [prior.remap_sites(s, physical) for s in (base, extra)]
    # The two children are leaf-shaped in both presentations; site rows are permuted.
    endpoint = nine.verifier.model(nine.tree, nine.profile, 6)[2]
    counts, examples = Counter(), {}
    for order in permutations(range(6)):
        paths = [nine.producer.normalize(s, nine.tree, 6, nine.profile, order=order)
                 for s in (physical_base, physical_extra)]
        for path, s in zip(paths, [physical_base, physical_extra]):
            nine.verifier.path_check(nine.tree, 6, nine.profile, path, s, nine.rename(endpoint, order))
        assert paths[0][-1] == paths[1][-1]
        m = first(paths[1])
        assert m is not None
        site, label, sign = m
        if m == (2, z, "-"):
            outcome = "parent_prunes_first"
        elif physical[site] in children[2] and label == z and sign == "+":
            outcome = f"surplus_gain_at_physical_leaf_{physical[site]}"
            assert first(paths[0]) != m
            # This permutation only swaps two siblings and is its own inverse.
            checkpoint = prior.remap_sites(paths[1][1], physical)
            assert checkpoint == toggle(extra, physical[site], z)
            assert hull(checkpoint) == checkpoint and stock_loss(checkpoint, 2, z) == "non-leaf"
        else:
            outcome = "other_first_edit"
        counts[outcome] += 1
        examples.setdefault(outcome, dict(order=list(order), first_base=first(paths[0]),
                                           first_extra=m, site_names="presentation indices"))
    assert sum(counts.values()) == 720
    return dict(counts=dict(counts), examples=examples)


def run():
    source = HERE.parent / "results.json"
    assert sha256(source.read_bytes()).hexdigest() == "cc41acb768d7092e9299adbf1159344ff167a489ee23d35e12d83468c76be984"
    assert sha256((prior.ATOMIC / "engine.py").read_bytes()).hexdigest() == "6502835186740c437b636cb08a63a446614b196df5dc1ca50a0c7ba07e4f6260"
    assert sha256((prior.ATOMIC / "verify.py").read_bytes()).hexdigest() == "8aa98fa05f473a10b81439e06aba4c20f5e97138262ae472dd191591d06fd670"
    results = {}
    for name, pair in json.loads(source.read_text()).items():
        base, z = pair["base_start"], pair["extra_label_at_site_2"]
        extra = toggle(base, 2, z)
        assert hull(extra) == base and hull(base) == base
        base_menu, extra_menu = menus(base), menus(extra)
        eligible_leaves = children[2]
        syms = [symmetry(s, m) for s, m in [(base, base_menu), (extra, extra_menu)]]
        assert syms[0] == syms[1] and z not in syms[0]["swapped_labels"]
        indices = list(range(9))
        swapped = indices.copy()
        swapped[3], swapped[4] = swapped[4], swapped[3]
        results[name] = dict(surplus_label=z, full_prune_menu=sorted(base_menu),
            full_keep_menu=sorted(extra_menu), only_if_kept=sorted(extra_menu-base_menu),
            only_if_pruned=sorted(base_menu-extra_menu), symmetry=syms[0],
            conditional_checks=[compare_leaf_gain(extra, base, z, leaf) for leaf in eligible_leaves],
            continuation_original=stock_runs(base, extra, z, indices),
            continuation_reversed_binary=stock_runs(base, extra, z, swapped))
    return results


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
