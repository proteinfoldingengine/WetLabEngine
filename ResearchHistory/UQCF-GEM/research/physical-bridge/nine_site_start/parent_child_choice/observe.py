"""Post-primary check of native donor reads after a first leaf gain."""
from collections import Counter
from itertools import permutations
import json
from pathlib import Path
import sys

from test_choice import HERE, children, first, nine, prior, toggle


def observed_path(start, order):
    calls = []
    target = nine.producer.replace_role.__code__
    def profile(frame, event, arg):
        if event != "call" or frame.f_code is not target:
            return
        local = frame.f_locals
        if local["nodes"] == children:
            calls.append((len(local["path"])-1, local["child"], local["x"], local["y"],
                          local["current"][:]))
    old = sys.getprofile()
    try:
        sys.setprofile(profile)
        path = nine.producer.normalize(start, nine.tree, 6, nine.profile, order=order)
    finally:
        sys.setprofile(old)
    return path, calls


def run():
    results = {}
    for name, pair in json.loads((HERE.parent / "results.json").read_text()).items():
        base, z = pair["base_start"], pair["extra_label_at_site_2"]
        extra = toggle(base, 2, z)
        outputs = []
        for sites in [list(range(9)), [0,1,2,4,3,5,6,7,8]]:
            hits, example = Counter(), None
            start = prior.remap_sites(extra, sites)
            for order in permutations(range(6)):
                baseline = nine.producer.normalize(start, nine.tree, 6, nine.profile, order=order)
                m = first(baseline)
                if not (m and m[0] in children[2] and m[1:] == (z, "+")):
                    continue
                leaf = m[0]
                path, calls = observed_path(start, order)
                assert path == baseline
                hits["first_leaf_gains"] += 1
                for index, child, donor, incoming, state in calls:
                    assert path[index] == state
                    if index < 1 or child != 2 or donor != z:
                        continue
                    if not all(f[z] & (1 << leaf) for f in path[1:index+1]):
                        continue
                    # Stock replace_role reads which sites currently hold donor.
                    # Check its entire ordered writes, including this receiver.
                    used = [v for v in nine.producer.vertices(children, child) if state[z] & (1 << v)]
                    writes = [(v, incoming, "+") for v in used] + [(v, z, "-") for v in reversed(used)]
                    assert leaf in used and all(first(path[index+i:index+i+2]) == w
                                                for i, w in enumerate(writes))
                    hits["later_outer_donor_reads_before_erasure"] += 1
                    if example is None:
                        example = dict(order=list(order), physical_leaf=sites[leaf], donor=z, incoming=incoming,
                                       call_frame=index, leaf_gain_frame=index+used.index(leaf)+1,
                                       leaf_donor_loss_frame=index+len(used)+list(reversed(used)).index(leaf)+1)
                    break
            outputs.append(dict(physical_site_order=sites, counts=dict(hits), example=example))
        results[name] = outputs
    return results


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
