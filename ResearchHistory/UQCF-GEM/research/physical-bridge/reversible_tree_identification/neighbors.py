"""Complete one-bit neighborhood; test every admissible three-step detour."""
import argparse
import json
from collections import Counter
from pathlib import Path
from run import advance,completions,events,preparation


def key(t):
    return tuple(sorted(t.items()))


def main(folder):
    rows=preparation()
    original,=completions(rows)
    root,=rows.keys()-original.keys()
    first={e:completions(advance(rows,e)) for e in events(rows,original)}
    cases=[]
    for v in sorted(original):
        for x in sorted(rows[root]):
            f=(v,x,x not in rows[v])
            d=advance(rows,f)
            if not d[v]:
                continue
            trees=completions(d)
            category="empty" if not trees else "direct" if original in trees else "indirect"
            words=[]
            if category=="indirect":
                for e,ta in sorted(first.items()):
                    if e[:2]==f[:2]:
                        continue
                    a=advance(rows,e)
                    b=advance(a,f)
                    if not b[f[0]] or not b[e[0]]:
                        continue
                    # These tests construct the two needed intersections directly.
                    left=[key(t) for t in ta if f in events(a,t)]
                    right=[key(t) for t in trees if e in events(d,t)]
                    if left and right:
                        words.append(dict(first=e,left=left,right=right))
            forced={w:sorted({t[w] for t in trees}) for w,p in original.items()
                    if category=="indirect" and all(t[w]!=p for t in trees)}
            cases.append(dict(bit=f,category=category,trees=trees,words=words,forced=forced))
    (folder/"neighbors.json").write_text(json.dumps(cases,sort_keys=True,separators=(",",":"))+"\n")
    print("Neighbors",Counter(c["category"] for c in cases))
    for c in cases:
        if c["category"]=="indirect":
            print(c["bit"],len(c["trees"]),len(c["words"]),c["forced"])
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("folder",type=Path)
    main(p.parse_args().folder)
