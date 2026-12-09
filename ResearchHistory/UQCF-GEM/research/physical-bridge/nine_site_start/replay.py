"""Nine-site paired first-edit experiment on the unchanged v16.52 normalizer."""
from collections import Counter
from hashlib import sha256
from itertools import permutations, product
import json
from pathlib import Path
import sys

demo = Path(__file__).resolve().parents[3] / "demos/v16.52-recursive-ternary-composition"
for name, digest in {
    "producer": "be2e9d565127a97a5c40b8dc90b4c7e317001e738e240edfaf994f08b2adbc17",
    "verifier": "c470ae1fc854465d088157c2ea95e81d9a5ade25fd18122ef224e61cb314b6bc",
    "coverage": "af32c777264d094f044727d581fafe90d37b2888f69e68e42ad9499b18244c67",
}.items():
    assert sha256((demo / (name + ".py")).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(demo))
import producer
import verifier

tree = ((), ((), ()), ((), (), ()))
profile = [3, 2, 2]
labels = tuple(range(6))
receiver_bit = 1 << 4

def rename(frame, permutation):
    result = [0] * len(frame)
    for old, new in enumerate(permutation):
        result[new] = frame[old]
    return result

def first_edit(path):
    if len(path) == 1:
        return "idle"
    edits = []
    for label, (old, new) in enumerate(zip(path[0], path[1])):
        if old != new:
            site = (old ^ new).bit_length() - 1
            edits.append(f"{'add' if new > old else 'remove'} site {site} label {label}")
    assert len(edits) == 1
    return edits[0]

def compare_pair(base, surplus):
    active = base.copy()
    assert not base[surplus] & (1 << 2)
    active[surplus] |= 1 << 2
    states = (base, active)
    assert all((a & receiver_bit) == (b & receiver_bit) for a,b in zip(*states))
    default_paths = [producer.normalize(s, tree, 6, profile) for s in states]
    endpoint = verifier.model(tree, profile, 6)[2]
    flags, firsts, examples = Counter(), [Counter(), Counter()], {}
    first_rejoin = 0
    for order in permutations(labels):
        pair = []
        for arm, state in enumerate(states):
            path = producer.normalize(state, tree, 6, profile, order=order)
            verifier.path_check(tree, 6, profile, path, state, rename(endpoint, order))
            firsts[arm][first_edit(path)] += 1
            pair.append(path)
            named_path = producer.normalize(rename(state, order), tree, 6, profile, order=order)
            assert named_path == [rename(frame, order) for frame in default_paths[arm]]
        key = "/".join("active" if len(path) > 1 else "idle" for path in pair)
        flags[key] += 1
        examples.setdefault(key, list(order))
        first_rejoin += pair[1][1:] == pair[0]
    return {
        "base_start": base, "extra_label_at_site_2": surplus,
        "default_edits_base_then_extra": [len(path)-1 for path in default_paths],
        "default_first_base_then_extra": [first_edit(path) for path in default_paths],
        "default_same_trace_after_first_extra_cut": default_paths[1][1:] == default_paths[0],
        "orders_with_identical_remaining_trace": first_rejoin,
        "activity_counts_base_then_extra": dict(flags),
        "example_priorities": examples,
        "first_edits_base_then_extra": [dict(f) for f in firsts],
        "matched_renamings_checked_per_arm": 720,
    }

def presentation_targets():
    # Construct canonical endpoints for every child order, then restore physical site names.
    children = producer.layout(tree)
    targets = set()
    presentations = 0
    for outer, binary, ternary in product(*(permutations(children[n]) for n in (0, 2, 5))):
        branches = {0: outer, 2: binary, 5: ternary}
        preorder, ranks = [], []
        def visit(site):
            preorder.append(site)
            if site in branches:
                ranks.append({0: 3, 2: 2, 5: 2}[site])
            return tuple(visit(child) for child in branches.get(site, ()))
        shape = visit(0)
        canonical = producer.canonical(shape, 6, ranks)
        mapped = [sum(1 << site for i, site in enumerate(preorder) if mask & (1 << i))
                  for mask in canonical]
        for order in permutations(labels):
            presentations += 1
            targets.add(tuple(rename(mapped, order)))
    assert presentations == 51840
    return targets

def nearest_targets(states, targets):
    nearest = []
    for state in states:
        def distance(target):
            return sum((a ^ b).bit_count() for a, b in zip(target, state))
        distances = Counter(distance(target) for target in targets)
        minimum = min(distances)
        candidates = [target for target in targets if distance(target) == minimum]
        nearest.append({"minimum_edits": minimum, "number_at_minimum": len(candidates),
                        "base_is_a_minimizer": tuple(states[0]) in candidates})
    return nearest

def main():
    witness = [13, 21, 5, 3, 225, 289]
    witness[2] &= ~(1 << 2)
    canonical = producer.canonical(tree, 6, profile)
    spare, = [j for j, support in enumerate(canonical) if support == 1]
    results = {"witness": compare_pair(witness, 2), "canonical": compare_pair(canonical, spare)}
    targets = presentation_targets()
    for key, base, label in (("witness", witness, 2), ("canonical", canonical, spare)):
        extra = base.copy()
        extra[label] |= 1 << 2
        results[key]["post_hoc_order_free_endpoints"] = {
            "presentations": 51840, "distinct_targets": len(targets),
            "base_then_extra": nearest_targets([base, extra], targets)}
    return results

if __name__ == "__main__":
    print(json.dumps(main(), indent=2, sort_keys=True))
