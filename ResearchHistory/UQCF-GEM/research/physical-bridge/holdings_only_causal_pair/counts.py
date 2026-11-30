"""Count labelled bounded-arity trees by partitioning child forests into subtrees."""
import itertools
import json
import math
from functools import cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
FORK = HERE.parent/"intrinsic_pruning_frontier/results/fork.json"


def original():
    data = json.loads(FORK.read_bytes())
    return {name: frozenset(label for j,label in enumerate(data["palette"]) if mask & (1<<j))
            for name,mask in zip(data["names"],data["start"])}


def count_original(rows,lower=None,upper=None):
    # The equal mixed rows remain distinguished; all sites of a singleton type
    # remain individually labelled in the binomial factors below.
    grouped = {}
    for site,row in rows.items():
        key = (tuple(sorted(row)),site if site in ("H","U") else "")
        grouped.setdefault(key,[]).append(site)
    types = sorted(grouped,key=lambda key:(-len(key[0]),key))
    labels = [set(key[0]) for key in types]
    sizes = tuple(len(grouped[t]) for t in types)
    locate = {v:i for i,k in enumerate(types) for v in grouped[k]}
    root = locate["G"]
    capacities = (2,3,4)
    def permitted(parent,child):
        if not labels[child] <= labels[parent]:
            return False
        if lower is not None:
            if child==locate[lower]:
                return parent==locate[upper]
            if child==locate[upper]:
                return parent==root
            if labels[child]=={6} and parent in (locate[lower],locate[upper]):
                return False
        return True

    @cache
    def tree(parent,counts):
        if not any(counts):
            return 1
        return sum(forest(parent,counts,k) for k in capacities if k<=sum(counts))

    @cache
    def forest(parent,counts,k):
        size = sum(counts)
        if k==0:
            return int(size==0)
        if size<k:
            return 0
        anchor = next(i for i,c in enumerate(counts) if c)
        result = 0
        # The component containing one distinguished remaining site is unique.
        # Its root can be that site or any other compatible named site.
        for r,available in enumerate(counts):
            if not available or not permitted(parent,r) or not labels[anchor]<=labels[r]:
                continue
            if k==1:
                sub = list(counts)
                sub[r]-=1
                if all(not n or labels[i]<=labels[r] for i,n in enumerate(sub)):
                    result += available * tree(r,tuple(sub))
                continue
            limits = [range(n+1) if labels[i]<=labels[r] else (0,) for i,n in enumerate(counts)]
            for block in itertools.product(*limits):
                if not block[anchor] or not block[r] or sum(block)>size-k+1:
                    continue
                sub=list(block);sub[r]-=1
                inside=tree(r,tuple(sub))
                if not inside:
                    continue
                ways = math.prod(math.comb(n-int(i==anchor),b-int(i==anchor))
                                 for i,(n,b) in enumerate(zip(counts,block)))
                rest=tuple(n-b for n,b in zip(counts,block))
                result+=ways*block[r]*inside*forest(parent,rest,k-1)
        return result

    start=list(sizes);start[root]-=1
    return tree(root,tuple(start))


def main():
    rows=original()
    total=count_original(rows)
    forward=count_original(rows,"U","H")
    reverse=count_original(rows,"H","U")
    result=dict(total=total,U_enables_H=forward,H_enables_U=reverse,neither=total-forward-reverse)
    print(result,flush=True)
    return result


if __name__=="__main__":
    print(json.dumps(main()))
