"""Partial resumption on reachable guard states, using current holdings and the stock palette order."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import sys

DEMOS = Path(__file__).resolve().parents[3] / "demos"
sys.path.insert(0,str(DEMOS / "v16.54-parent-support-connectivity"))
from model import Path as StockPath
from inherited_binding import load_clearance


@lru_cache(None)
def templates(h, k):
    palette=frozenset(range(k))
    edges=tuple(frozenset(xs) for xs in combinations(range(k-h),h))
    isolated=frozenset(range(k-h,k))
    initial=edges+(isolated,)+(palette,)*(len(edges)-1)
    reflected=tuple(frozenset(k-1-x for x in row) for row in initial)
    return (initial,Counter(initial)),(reflected,Counter(reflected))


def recover(rows,h,k,first_only=False):
    """Return (target, marker positions), or None where this criterion abstains."""
    options=templates(h,k)
    original=options[0][0]
    n=len(original)//2
    if len(rows)!=2*n:
        return None
    disjoint={original[n],options[1][0][n]}
    markers=[i for i in range(1 if first_only else n) if len(rows[i])==h
             and rows[i]!=original[i] and rows[i] not in disjoint]
    if not markers:
        return None
    counts=Counter(rows)
    for base,inventory in options:
        if counts!=inventory:
            continue
        origins={(base.index(rows[i])-i)%len(rows) for i in markers}
        if len(origins)==1:
            start,=origins
            return base[start:]+base[:start],markers
    return None


def resume(frame,nodes,first_only=False):
    """No target, phase, history, source command, or destination address is supplied."""
    rows=tuple(frozenset(frame[p]) for p in nodes[0])
    h=len(nodes[nodes[0][0]])
    k=len(frame[0])
    if set(frame[0])!=set(range(k)) or any(len(nodes[p])!=h for p in nodes[0]):
        return None
    decoded=recover(rows,h,k,first_only)
    if decoded is None:
        return None
    target,markers=decoded
    return target,markers,lift_reorder(frame,nodes,target)


def lift_reorder(frame,nodes,target):
    rows=tuple(frozenset(frame[p]) for p in nodes[0])
    k=len(frame[0])
    route=StockPath(rows)
    route.reorder(target)
    # The inherited lift normally seeds new children. Resume from the actual leaves.
    current=[sum(1<<v for v,row in enumerate(frame) if x in row) for x in range(k)]
    masks=[current.copy()]
    clearance,_=load_clearance()
    for before,after in zip(route.vertices,route.vertices[1:]):
        (i,x),=[(i,x) for i,(u,v) in enumerate(zip(before,after)) for x in u^v]
        parent=nodes[0][i]
        if x in after[i]:
            current[x] |= 1<<parent
        else:
            used={z for z,mask in enumerate(current) if any(mask & (1<<v) for v in nodes[parent])}
            if x in used:
                replacement=min(before[i]-used)
                clearance(current,nodes,parent,x,replacement,masks)
            current[x] &= ~(1<<parent)
        masks.append(current.copy())
    return masks
