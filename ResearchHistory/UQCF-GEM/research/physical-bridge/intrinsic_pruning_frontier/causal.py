"""Measure all newly enabled, different-site signed edits by direct state comparisons."""
import argparse
import hashlib
import itertools
import json
from collections import Counter
from functools import lru_cache
from pathlib import Path

from experiment import inputs, profile, replace


@lru_cache(maxsize=16384)
def signed_moves(rows,parents,k):
    moves = set()
    for v in range(1,len(rows)):
        for j in range(k):
            new = replace(rows,v,j)
            if all(new) and all(not new[w] & ~new[parents[w]] for w in range(1,len(new))):
                moves.add((v,j, bool(new[v] & (1<<j))))
    return frozenset(moves)


def response(rows,parents,k):
    before = signed_moves(rows,parents,k)
    result = []
    for event in sorted(before):
        v,j,gain = event
        after = replace(rows,v,j)
        extra = signed_moves(after,parents,k) - before
        new = sorted(t for t in extra if t[0] != v)
        result.append([event,new])
    return result


def census():
    sums = Counter()
    hist = Counter()
    digest = hashlib.sha256()
    for n in range(1,5):
        for k in range(1,4):
            for rest in itertools.product(*(range(i) for i in range(1,n))):
                p = (-1,)+rest
                for tail in itertools.product(range(1,1<<k),repeat=n-1):
                    rows = ((1<<k)-1,)+tail
                    if any(rows[v] & ~rows[p[v]] for v in range(1,n)):
                        continue
                    records = response(rows,p,k)
                    sums["states"] += 1
                    for e,new in records:
                        sums["first_moves"] += 1
                        sums["new_responses"] += len(new)
                        hist[("gain" if e[2] else "loss",len(new))] += 1
                    row = [p,k,rows,records]
                    digest.update((json.dumps(row,separators=(",",":"))+"\n").encode())
    return dict(totals=dict(sums),histogram=[[s,n,c] for (s,n),c in sorted(hist.items())],
                sha256=digest.hexdigest())


def main(folder):
    _,names,p,palette,start,_ = inputs()
    fork = json.loads((folder/"fork.json").read_text())
    reports = []
    for recorded in fork["pruning"]["states"]:
        s = tuple(recorded["rows"])
        events = response(s,p,7)
        hist = Counter(len(new) for event,new in events)
        singles = []
        for event,new in events:
            if len(new) != 1:
                continue
            other, = new
            after = replace(s,*event[:2])
            final = replace(after,*other[:2])
            singles.append(dict(first=event,second=other,
                                profiles=[profile(state,p) for state in (s,after,final)]))
        reports.append(dict(rows=s,events=events,histogram=dict(hist),one_response=singles))
        print("initial" if s==start else "later",dict(hist),
              [[(names[e[0]],palette[e[1]],e[2]) for e in (q["first"],q["second"])] for q in singles])
    small = census()
    print("Small causal census",small)
    (folder/"causal.json").write_text(json.dumps(dict(fork_states=reports,small=small),indent=2,sort_keys=True)+"\n")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("output",type=Path)
    main(p.parse_args().output)
