"""Root-cover certificates at the indirect endpoints and along a reversed witness."""
import argparse
import gzip
import itertools
import json
from pathlib import Path


def measures(rows,tree):
    children=[rows[v] for v,p in tree.items() if p=="C0"]
    for k in range(1,len(children)+1):
        covers=[list(a) for a in itertools.combinations(sorted(rows["C0"]),k)
                if all(set(a)&child for child in children)]
        if covers:
            return dict(rank=k,minimum_covers=covers)
    raise ValueError("Children could not be covered")


def run(folder):
    data=json.loads(gzip.decompress((folder/"paths.json.gz").read_bytes()))
    top=json.loads((folder/"topology.json").read_text())
    def observe(i,t):
        rows={v:set(a) for v,a in zip(data["names"],data["states"][i]["rows"])}
        return measures(rows,data["trees"][t])
    endpoints=sorted({row["frames"][-1] for row in top})
    out=dict(initial=observe(0,0),endpoints=[dict(state=i,readings=[
        dict(tree=t,**observe(i,t)) for t in data["states"][i]["trees"]]) for i in endpoints])
    row=top[0]
    forward=[[row["frames"][i],t] for i,t in row["regimes"][1][0]["witness"]]
    out["roundtrip"]=[dict(state=i,tree=t,**observe(i,t)) for i,t in forward+forward[-2::-1]]
    (folder/"readout.json").write_text(json.dumps(out,indent=2,sort_keys=True)+"\n")
    print(out["initial"],[e["readings"][0] for e in out["endpoints"]])
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("folder",type=Path)
    run(p.parse_args().folder)
