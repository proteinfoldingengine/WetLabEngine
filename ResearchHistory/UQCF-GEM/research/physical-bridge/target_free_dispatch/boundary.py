"""Exact finite-family decision test using current rows and possible guard assignments."""
from collections import Counter
from functools import lru_cache

from resume import templates


@lru_cache(None)
def compatible_targets(rows,h,k):
    # Only complete row exchanges are considered. This algebra uses neither
    # scientific records nor calls to the source generator or nested worker.
    inventory = Counter(rows)
    n=len(rows)//2
    candidates=[]
    for base,expected in templates(h,k):
        if inventory!=expected:
            continue
        palette=base[-1]
        isolated=base[n]
        guard=sorted(base[:n],key=lambda edge:sorted(edge))
        for shift in range(2*n):
            offset=shift if shift<n else 0
            working=[palette]*n+guard
            working[offset]=isolated
            start=(-shift)%(2*n)
            target=base[start:]+base[:start]
            if tuple(working)==rows:
                candidates.append(target)
                continue
            for i,desired in enumerate(target):
                if working[i]==desired:
                    continue
                j=working.index(desired,i+1)
                working[i],working[j]=working[j],working[i]
                if tuple(working)==rows:
                    candidates.append(target)
                    break
    return tuple(candidates)


def resolve(frame,nodes):
    """Adjudicate a current state reachable in the admitted 92-command family.

    'wait' means the program has no fresh reorder choice at this frame.
    'ambiguous' returns the possible targets. An exact 'swap' or 'stop' returns
    its reconstructed target. Behavior outside the stated domain is unspecified.
    """
    parents=nodes[0]
    h=len(nodes[parents[0]])
    k=len(frame[0])
    rows=tuple(frozenset(frame[p]) for p in parents)
    initial=templates(h,k)[0][0]
    if rows==initial and all([set(frame[c]) for c in nodes[p]]==[{x} for x in sorted(row)[:h]]
                             for p,row in zip(parents,initial)):
        return "wait",()
    candidates=compatible_targets(rows,h,k)
    if not candidates:
        return "wait",()
    if len(candidates)>1:
        return "ambiguous",candidates
    target,=candidates
    return ("stop" if target==rows else "swap"),candidates
