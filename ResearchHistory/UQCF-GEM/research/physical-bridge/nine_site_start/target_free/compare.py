"""Replay the October leaf-generated hull on the four frozen #233 states."""
from collections import Counter
from hashlib import sha256
from itertools import permutations, product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import replay as nine

ATOMIC = nine.demo.parent / "v16.26-consistency-increment-law"
sys.path.insert(0, str(ATOMIC))
import engine
import verify


def parents(children):
    out = [-1] * len(children)
    for site, kids in enumerate(children):
        for child in kids:
            out[child] = site
    return out


def view_hull(columns, children, parent):
    """Retain the root and the ancestors of each global leaf in this view."""
    out = []
    for mask in columns:
        kept = 1
        for site, kids in enumerate(children):
            if not kids and mask & (1 << site):
                while site != -1:
                    kept |= 1 << site
                    site = parent[site]
        out.append(kept)
    return out


def support_hull(columns, children):
    """Independent site calculation, folding child label sets from the leaves."""
    rows = [set() for _ in children]
    for site in reversed(range(len(children))):
        if children[site]:
            for child in children[site]:
                rows[site].update(rows[child])
        else:
            rows[site] = {label for label, col in enumerate(columns) if col & (1 << site)}
    rows[0] = set(range(len(columns)))
    return [sum(1 << site for site, row in enumerate(rows) if label in row)
            for label in range(len(columns))]


def representations(children):
    for outer, binary, ternary in product(*(permutations(children[s]) for s in (0, 2, 5))):
        branches = {0: outer, 2: binary, 5: ternary}
        physical = []
        def visit(site):
            physical.append(site)
            return tuple(visit(kid) for kid in branches.get(site, ()))
        ordered = nine.producer.layout(visit(0))
        yield physical, ordered


def remap_sites(columns, physical):
    return [sum(1 << new for new, old in enumerate(physical) if mask & (1 << old))
            for mask in columns]


def edits(before, after):
    return [[site, label] for label, (a, b) in enumerate(zip(before, after))
            for site in range(9) if (a ^ b) & (1 << site)]


def verify_presentations(states, children):
    count = 0
    for physical, ordered in representations(children):
        parent = parents(ordered)
        inputs = [remap_sites(s, physical) for s in states]
        expected = inputs[0]
        for order in permutations(range(6)):
            wanted = nine.rename(expected, order)
            for frame in inputs:
                labeled = nine.rename(frame, order)
                assert view_hull(labeled, ordered, parent) == wanted
                assert support_hull(labeled, ordered) == wanted
            count += 1
    assert count == 51840
    return count


def atomic_menu(frame, parent):
    columns = [[site for site in range(9) if mask & (1 << site)] for mask in frame]
    accepted = []
    rejected = Counter()
    for label, site in product(range(6), range(9)):
        try:
            receipt = engine.atomic(parent, columns, label, site)
        except ValueError as exc:
            rejected[str(exc)] += 1
            continue
        delta, trigger = verify.verify_atomic(receipt)
        after = [sum(1 << s for s in view) for view in receipt["after"]]
        accepted.append(dict(site=site, label=label, trigger=trigger,
                             delta_cover=delta, after=after))
    assert len(accepted) + sum(rejected.values()) == 54
    return {"accepted": accepted, "rejections": dict(rejected)}


def normalization_controls(frame):
    # Missing an argument or failing validation is a refusal, never a fixed point.
    try:
        nine.producer.normalize(frame, nine.tree, 6)
    except TypeError as exc:
        assert "'q'" in str(exc)
    else:
        raise AssertionError("unexpected default profile")
    try:
        nine.producer.normalize(frame, nine.tree, 6, [])
    except nine.producer.ConstructionFailure as exc:
        assert str(exc) == "target" and not exc.path
    else:
        raise AssertionError("unexpected empty-target execution")
    observed = nine.verifier.profile_check(nine.tree, 6, frame)
    path = nine.producer.normalize(frame, nine.tree, 6, observed)
    return dict(omitted_profile="required argument q", empty_profile="rejected before first frame",
                observed_profile=observed, edits_when_profile_fed_back=len(path)-1)


def run():
    source = HERE.parent / "results.json"
    for path, digest in [(source, "cc41acb768d7092e9299adbf1159344ff167a489ee23d35e12d83468c76be984"),
                         (ATOMIC/"engine.py", "6502835186740c437b636cb08a63a446614b196df5dc1ca50a0c7ba07e4f6260"),
                         (ATOMIC/"verify.py", "8aa98fa05f473a10b81439e06aba4c20f5e97138262ae472dd191591d06fd670")]:
        assert sha256(path.read_bytes()).hexdigest() == digest
    children = nine.producer.layout(nine.tree)
    parent = parents(children)
    result = {}
    for name, pair in json.loads(source.read_text()).items():
        base = pair["base_start"]
        extra = base.copy()
        label = pair["extra_label_at_site_2"]
        extra[label] |= 1 << 2
        arms = []
        for frame in [base, extra]:
            hull = view_hull(frame, children, parent)
            assert hull == support_hull(frame, children) == base
            assert view_hull(hull, children, parent) == hull
            assert all(h & ~s == 0 for h, s in zip(hull, frame))
            changed = edits(frame, hull)
            assert changed == ([] if frame == base else [[2, label]])
            menu = atomic_menu(frame, parent)
            accepted = menu["accepted"]
            assert [(r["site"], r["label"]) for r in accepted] == [tuple(e) for e in changed]
            assert all(r["after"] == hull for r in accepted)
            controls = normalization_controls(frame)
            assert controls["edits_when_profile_fed_back"] == pair["default_edits_base_then_extra"][len(arms)]
            # One optional incidence: both endpoints are valid rooted covers
            # (identity and hull). No intermediate tables exist between the two.
            arms.append(dict(changed_site_labels=changed, output=hull, receiver_site_4_changed=any(
                site == 4 for site, _ in changed), distinct_safe_interval_outputs=2**len(changed),
                atomic_menu=menu, normalizer=controls))
        result[name] = dict(base=arms[0], surplus=arms[1],
                            presentations_per_state=verify_presentations([base, extra], children))
    return result


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
