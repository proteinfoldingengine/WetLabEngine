"""Reconstruct all 36 labeled trim prefixes and omission controls in physical rows."""
from collections import Counter
from copy import deepcopy
from itertools import combinations, permutations
import json
from pathlib import Path

def require(value, message):
    if not value:
        raise ValueError(message)

def minima(rows):
    for n in (1,2,3):
        hits = [set(s) for s in combinations("abc",n) if all(set(row)&set(s) for row in rows)]
        if hits:
            return hits
    raise ValueError("uncovered table")

def apply(rows,x,v):
    require(x in rows[v-1] and len(rows[v-1]) > 1,"illegal union change")
    out=rows.copy()
    out[v-1]=out[v-1].replace(x,"")
    return out

def check(records):
    ids={(tuple(s), "".join(l)) for s in permutations((1,2,3)) for l in permutations("abc")}
    actual=[(tuple(r["sites"]),r["labels"]) for r in records]
    require(len(actual)==36 and set(actual)==ids,"presentation coverage")
    counts=Counter()
    for r in records:
        labels=r["labels"]
        s=["a","ab","bc"]
        # Compare ordered index tuples of all minimum covers.
        H=min(minima(s),key=lambda h:tuple(sorted(labels.index(x) for x in h)))
        moves=[]
        for v in r["sites"]:
            keep=min(H & set(s[v-1]),key=labels.index)
            moves.extend((x,v) for x in s[v-1] if x!=keep)
        (x,v),(y,w)=moves
        first=apply(s,x,v)
        both=apply(first,y,w)
        omission=apply(s,y,w)
        require(r["prefix"]==[s,first,both],"stock prefix")
        require(r["skipped"]==[x,v] and r["omission"]==[s,omission],"omission prefix")
        require(all(len(minima(z)[0])==2 for z in (s,first,both,omission)),"cover rank")
        require(r["separately_started"]=={"A":["a","b","b"],"B":["a","a","c"]},"after-table response")
        counts[f"{x}@{v} then {y}@{w}"]+=1
    return counts

if __name__=="__main__":
    rows=json.loads(Path(__file__).with_name("paths.json").read_text())
    counts=check(rows)
    bad=[rows[:-1],rows+[rows[0]],rows[:-1]+[rows[0]]]
    for key in ("prefix","omission","skipped","separately_started"):
        r=deepcopy(rows)
        r[0][key]=[]
        bad.append(r)
    for r in bad:
        try:check(r)
        except ValueError:continue
        raise AssertionError("corruption passed")
    print(json.dumps(dict(distribution=counts, rejected_controls=len(bad), presentations=len(rows)),
                     sort_keys=True,indent=2))
