"""Run the stock star routine, with one separately compiled omission control."""
from itertools import permutations
import json
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
demos = here.parents[2] / "demos"
if not demos.is_dir():
    demos = here.parent / "demos"
sys.path.insert(0, str(demos / "v16.43-star-fiber-classification"))
import producer

rows = ("a", "ab", "bc")
source = Path(producer.__file__).read_text()
line = "   if j!=keep:change(j,v,False)"
assert source.count(line) == 1
replacement = """   if j!=keep:
    if not skipped:
     skipped.append((j,v))
    else:
     change(j,v,False)
     return path"""
scope = dict(producer.__dict__)
exec(compile(source.replace(line, replacement), "<omit-first-trim>", "exec"), scope)


def run(sites, labels):
    def masks(holdings):
        return [1 + sum(1 << i for i, v in enumerate(sites, 1) if j in holdings[v-1]) for j in labels]

    def physical(frame):
        return ["".join(sorted(labels[j] for j, mask in enumerate(frame)
                               if mask & (1 << (1 + sites.index(v))))) for v in (1,2,3)]

    start = masks(rows)
    path = producer.normalize(start,3,3,2)
    scope["skipped"] = []
    omit = scope["normalize"](start,3,3,2)
    [(j,v)] = scope["skipped"]
    after = {}
    for key, holdings in (("A", ("a","b","bc")), ("B", ("a","ab","c"))):
        branch = producer.normalize(masks(holdings),3,3,2)
        after[key] = physical(branch[1])
    return dict(sites=list(sites), labels="".join(labels), prefix=[physical(f) for f in path[:3]],
                skipped=[labels[j], sites[v-1]], omission=[physical(f) for f in omit],
                separately_started=after)

if __name__ == "__main__":
    cases = [run(s,l) for s in permutations((1,2,3)) for l in permutations("abc")]
    print(json.dumps(cases,sort_keys=True,separators=(",",":")))
