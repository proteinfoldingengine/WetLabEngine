"""Replay memberships with an explicit evolving topology."""
import argparse
import gzip
import json
from collections import Counter, deque
from itertools import combinations
from pathlib import Path


def allowed(a,b,regime):
    diff=[v for v in a if a[v]!=b[v]]
    if len(diff)==1:
        return True
    if len(diff) not in range(2,regime+1):
        return False
    return Counter(a[v] for v in diff)==Counter(b[v] for v in diff)


def search(data,frames,regime):
    levels=[set(data["states"][i]["trees"]) for i in frames]
    root,=levels[0]
    start=(0,root)
    adj={}
    for level,trees in enumerate(levels):
        for t in trees:
            adj[level,t]=[]
            if level<3 and t in levels[level+1]:
                adj[level,t].append((level+1,t))
        if level in (1,2):
            for a,b in combinations(sorted(trees),2):
                if allowed(data["trees"][a],data["trees"][b],regime):
                    adj[level,a].append((level,b));adj[level,b].append((level,a))
    dist={start:0};ways={start:1};pred={};queue=deque([start])
    while queue:
        u=queue.popleft()
        for v in adj[u]:
            if v not in dist:
                dist[v]=dist[u]+1
                ways[v]=0;pred[v]=u;queue.append(v)
            if dist[v]==dist[u]+1:
                ways[v]+=ways[u]
    records=[]
    for t in sorted(levels[-1]):
        end=(3,t)
        if end not in dist:
            records.append(dict(tree=t,moves=None,count=0,witness=[]))
            continue
        witness=[end]
        while witness[-1]!=start:
            witness.append(pred[witness[-1]])
        records.append(dict(tree=t,moves=dist[end]-3,count=ways[end],witness=witness[::-1]))
    return records


def main(folder):
    data=json.loads(gzip.decompress((folder/"paths.json.gz").read_bytes()))
    out=[]
    for r in data["records"]:
        for t in r["trials"]:
            if t["possible"]:
                frames=[0,r["A"],t["B"],t["D"]]
                regimes=[search(data,frames,k) for k in (1,2,3)]
                out.append(dict(first=r["first"],second=t["second"],frames=frames,regimes=regimes))
                print(r["first"][:2],t["second"][:2], [[(z["moves"],z["count"]) for z in group] for group in regimes])
    (folder/"topology.json").write_text(json.dumps(out,sort_keys=True,separators=(",",":"))+"\n")


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("folder",type=Path)
    main(p.parse_args().folder)
