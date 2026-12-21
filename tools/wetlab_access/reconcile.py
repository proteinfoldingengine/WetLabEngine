"""Reconcile sanitized bot and Actions observations with GitHub's daily clone count.
Use JSON input on stdin. No GitHub credentials, network calls or Git operations.
"""
import sys, json, re
from datetime import date
from collections import Counter

def reconcile(day, clones, lines, actions, gaps=()):
    date.fromisoformat(day)
    if type(clones) is not int or clones < 0:
        raise ValueError("No valid daily clone total")
    gaps=set(gaps)
    tasks={}
    for line in lines:
        if not line.startswith("WLE1 "):
            continue
        parts=line.split()
        if len(parts)<4 or not re.fullmatch(r'(?:genesis|c3|followup|manual|grok|test)-[a-f0-9]{32}',parts[1]):
            gaps.add("invalid receipt")
            continue
        key=parts[1]
        if key.startswith("test-"):
            continue
        if key in tasks and tasks[key]!=parts[2:]:
            gaps.add("conflicting receipt")
            continue
        tasks[key]=parts[2:]
    counts=Counter()
    for events in tasks.values():
        for event in events:
            if not event.startswith(day+"T"):
                continue
            if not re.fullmatch(r'[0-9-]{10}T[0-9:]{8}Z=(start|idle|api|reuse|init|clone|checkout|switch|fetch|clone-fetch|pull|restore|worktree|gap)(-failed|-incomplete)?',event):
                gaps.add("unknown event")
                continue
            op=event.split('=')[1]
            counts[op]+=1
            if 'incomplete' in op or op=='gap': gaps.add("incomplete trace")
    # One event per job and sync ordinal, even if a GitHub run is queried twice.
    unique={}
    for a in actions:
        if not a["utc"].startswith(day+"T"): continue
        key=(a["job"],a["ordinal"])
        if key in unique and unique[key]!=a:
            gaps.add("conflicting job")
            continue
        unique[key]=a
    for a in unique.values():
        counts["actions-"+a["kind"]]+=1
        for op in ("init","fetch","checkout"):
            if a.get(op): counts["actions-"+op]+=a[op]
        if a["kind"]=="partial": gaps.add("incomplete Actions checkout")
    # A scenario only. GitHub does not identify individual clients in this feed.
    candidates=counts["clone"]+counts["actions-fresh"]
    return dict(day=day,github_clones=clones,operations=dict(sorted(counts.items())),
        fresh_candidates=candidates,unmatched_scenario=max(0,clones-candidates),
        excess_candidates=max(0,candidates-clones),gaps=sorted(gaps))

if __name__=="__main__":
    print(json.dumps(reconcile(**json.load(sys.stdin)),sort_keys=True))
