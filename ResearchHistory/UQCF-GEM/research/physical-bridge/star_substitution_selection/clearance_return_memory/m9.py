"""Run the four registered M9 inputs and find closed parent excursions read by clearance."""
from collections import Counter, defaultdict
from hashlib import sha1
import json
import os
from pathlib import Path
import sys

repo = Path(sys.argv[1]).resolve()
source = repo / "ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity"
for name, digest in {
    "inherited_binding.py": "528d40b034d670b1ace3c4d75d84d62df3cef923",
    "mechanisms.py": "ab3541cba29d5e1ebd4fe6c56128daf020c1a81f",
    "model.py": "a4a6407990c36084ab3b6e8e7da9022a4f9d63a8",
    "universe.py": "517ab8e20bc364c106e9a9b3ffaac23dc3a3b258",
    "verifier.py": "e19999dfd46cd134d8191a59da7b8bf2cdb74b43",
}.items():
    raw = (source / name).read_bytes()
    assert sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() == digest
sys.path.insert(0, str(source))
os.chdir(repo)  # Stock code binds its inherited helper using git show.
from mechanisms import produce
from universe import m9
from verifier import verify_record


def examine(case):
    result = produce(case)
    errors = verify_record(case, result)
    assert not errors, errors
    record = result["facts"]
    roots = [tuple(map(tuple, row)) for row in result["path"]]
    fine = result["nested_path"]
    bounds = record["parent_boundaries"]
    children = result["nodes"][0]
    parent_seen, local_seen = defaultdict(list), defaultdict(list)
    counts = Counter()
    examples = {}

    def tips(i, child):
        return [fine[bounds[i]][v] for v in result["nodes"][child]]

    for i, (before, after) in enumerate(zip(roots, roots[1:])):
        slot, = [s for s, (p, q) in enumerate(zip(before, after)) if p != q]
        child = children[slot]
        lifted = tips(i, child)
        if set(after[slot]) < set(before[slot]):
            x, = set(before[slot]) - set(after[slot])
            actual = [index for index, labels in enumerate(lifted) if x in labels]
            intermediate = fine[bounds[i]:bounds[i+1]+1]
            changed_tips = sorted({t for step, next_step in zip(intermediate, intermediate[1:])
                                   for t, v in enumerate(result["nodes"][child]) if step[v] != next_step[v]})
            assert changed_tips == actual
            for name, visits in (("local", local_seen[(slot, before[slot])]), ("all_parents", parent_seen[before])):
                for j in visits:
                    old = tips(j, child)
                    prior = [idx for idx, labels in enumerate(old) if x in labels]
                    if prior == actual:
                        continue
                    counts[name] += 1
                    examples.setdefault(name, dict(earlier=j, later=i, slot=slot, removed=x,
                        parent_row=before[slot], earlier_tips=old, later_tips=lifted,
                        earlier_owners=prior, actual_edited_tips=actual, nested_start=bounds[i],
                        nested_stop=bounds[i+1]))
                    break  # count later decisions, at most once for each criterion
        parent_seen[before].append(i)
        for s, r in enumerate(before):
            local_seen[(s, r)].append(i)
    return dict(h=case["identity"][1]["h"], q=case["identity"][1]["q"],
                parent_steps=len(roots)-1, native_clearances=len(record["clearance"]),
                matched_later_decisions=dict(counts), first_examples=examples)


if __name__ == "__main__":
    print(json.dumps([examine(c) for c in m9(None)], sort_keys=True, indent=2))
