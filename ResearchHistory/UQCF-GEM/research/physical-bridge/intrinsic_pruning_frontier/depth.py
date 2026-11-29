"""Execute the predeclared spine fixtures without giving a destination to the worker."""
import argparse
import json
from functools import cache
from pathlib import Path

from experiment import archived_moves, replace
from causal import response


def fixture(depth,branches):
    parents,rows = [-1],[3]
    def add(parent,row):
        parents.append(parent)
        rows.append(row)
        return len(rows)-1
    for branch in range(branches):
        parent = 0
        for level in range(depth):
            parent = add(parent,3)
            add(parent,1)
        add(parent,1)
    if branches==1:
        add(0,1)
    return tuple(parents),tuple(rows)


def mask(rows):
    assert all(x&1 for x in rows)
    return sum(1<<v for v,x in enumerate(rows) if x&2)


def run(depth,branches):
    p,start = fixture(depth,branches)
    edges = []
    terminals = set()
    @cache
    def visit(s):
        count = 0
        lengths = set()
        for dest,receipt in archived_moves(s,p,2):
            assert receipt["slot"]==1
            edges.append([mask(s),mask(dest),receipt["site"],receipt["trigger"],receipt["global_change"]])
            child_count,child_lengths = visit(dest)
            count += child_count
            lengths.update(1+n for n in child_lengths)
        if not count:
            terminals.add(mask(s))
            return 1,(0,)
        return count,tuple(sorted(lengths))
    count,lengths = visit(start)
    length, = lengths
    unique_response = lambda s:[list(e) for e,new in response(s,p,2) if len(new)==1]
    initial = unique_response(start)
    trace = None
    if branches==1:
        trace = []
        current = start
        while True:
            choices = unique_response(current)
            if len(choices)!=1:
                break
            v,j,gain = choices[0]
            after = replace(current,v,j)
            assert all(old!=mask(after) for old,site in trace)
            trace.append([mask(current),v])
            current = after
        stop = dict(rows=mask(current),available_deletions=[receipt["site"] for _,receipt in archived_moves(current,p,2)])
    else:
        stop = None
    return dict(depth=depth,branches=branches,parents=p,start_b=mask(start),states=visit.cache_info().currsize,
                terminals=sorted(terminals),path_count=count,length=length,
                edges=sorted(edges),initial_one_response=initial,stepwise=trace,stop=stop)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("output",type=Path)
    folder=p.parse_args().output
    data=[run(depth,branches) for depth in range(1,9) for branches in (1,2)]
    (folder/"depth.json").write_text(json.dumps(data,sort_keys=True,separators=(",",":"))+"\n")
    print("Ran",len(data),"fixtures; maximum-depth path counts",data[-2]["path_count"],data[-1]["path_count"])
