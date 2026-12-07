"""Pair two mirrored recordings at identical physical label priority."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "parent_child_choice"))
import test_choice as old

nine = old.nine
PAYLOAD, MARKER, K = 5, 6, 7
LEAVES = (3, 4)
TRAVERSALS = (tuple(range(9)), (0,1,2,4,3,5,6,7,8))
target = [3, 2, 2]

def preparations():
    source = HERE.parent / "results.json"
    assert sha256(source.read_bytes()).hexdigest() == "cc41acb768d7092e9299adbf1159344ff167a489ee23d35e12d83468c76be984"
    pair = json.loads(source.read_text())["canonical"]
    assert pair["extra_label_at_site_2"] == PAYLOAD
    initial = old.toggle(pair["base_start"], 2, PAYLOAD) + [1]
    common = old.toggle(initial, 2, MARKER)
    frames = [common] + [old.toggle(common, v, MARKER) for v in LEAVES]
    for frame in [initial] + frames:
        assert nine.verifier.profile_check(nine.tree, K, frame) == target
    for frame in frames:
        assert frame[PAYLOAD] == common[PAYLOAD] and frame[PAYLOAD] == 5
        assert old.holdings(frame, 2) == old.holdings(common, 2)
        for leaf in LEAVES:
            nine.verifier.profile_check(nine.tree, K, old.toggle(frame, leaf, PAYLOAD))
    label_swap = list(range(K))
    a, = old.holdings(common, 3)
    b, = old.holdings(common, 4)
    label_swap[a], label_swap[b] = b, a
    assert nine.rename(old.prior.remap_sites(frames[1], TRAVERSALS[1]), label_swap) == frames[2]
    return frames


@lru_cache(maxsize=100000)
def checked_profile(frame):
    return tuple(nine.verifier.profile_check(nine.tree, K, list(frame)))


def next_delivery(path, physical, start, end):
    # Check the verifier's full primitive, profile-band, and endpoint conditions.
    assert path[0] == start and path[-1] == end
    assert checked_profile(tuple(start)) == checked_profile(tuple(end)) == tuple(target)
    result = 0
    for a,b in zip(path,path[1:]):
        assert sum((x ^ y).bit_count() for x,y in zip(a,b)) == 1
        assert sum(abs(x-y) for x,y in zip(checked_profile(tuple(b)),target)) <= 1
        gained = b[PAYLOAD] & ~a[PAYLOAD]
        if not result and gained:
            site = physical[gained.bit_length()-1]
            if site in LEAVES:
                result = site
    return result


def run():
    frames = preparations()
    starts = [[old.prior.remap_sites(frame, sites) for frame in frames] for sites in TRAVERSALS]
    canonical = nine.verifier.model(nine.tree, target, K)[2]
    categories, joint, examples = Counter(), Counter(), {}
    for order in permutations(range(K)):
        end = nine.rename(canonical, order)
        outcomes = []
        for physical, triple in zip(TRAVERSALS, starts):
            outcome = []
            for start in triple:
                path = nine.producer.normalize(start, nine.tree, K, target, order=order)
                outcome.append(next_delivery(path, physical, start, end))
            outcomes.append(outcome)
        key = "/".join("".join(map(str, row)) for row in outcomes)
        joint[key] += 1
        if all(row[1:] == [3,4] for row in outcomes):
            group = "both_follow_mark"
        elif all(row[1:] == [4,3] for row in outcomes):
            group = "both_follow_opposite"
        else:
            group = "remaining"
        categories[group] += 1
        examples.setdefault(key, list(order))
    assert sum(categories.values()) == sum(joint.values()) == 5040
    return dict(categories=dict(categories), histogram=dict(joint), example_orders=examples,
                key="neutral,mark3,mark4 / same three with binary traversal reversed; 0 = no receipt",
                preparations=frames, runs=5040*6)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
