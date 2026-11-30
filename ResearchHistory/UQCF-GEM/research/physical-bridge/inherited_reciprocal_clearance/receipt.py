"""Backtrace actual earlier receipts and intervene on the live M9 child assignment."""
from collections import Counter
from itertools import permutations
import inspect as source_info
import json
import sys

from exchange import run, inspect, child_values, mechanisms, universe, verifier


def history(frames,leaf,lo,hi):
    out = []
    for t in range(lo,hi+1):
        value = frames[t][leaf]
        if not out or out[-1][1]!=value:
            out.append([t,value])
    return out


def intervene(case,record,hit,permutation):
    # Intervene at an actual parent-step boundary inside native; compare the suffix only.
    old_frames,nodes = record["nested_path"],record["nodes"]
    start,end = hit["nested_span"]
    lo,hi = hit["parent_span"]
    left,right = hit["parents"]
    leaves = nodes[right]
    previous = sys.gettrace()
    lines,first = source_info.getsourcelines(mechanisms.native)
    hook_line, = [first+i for i,line in enumerate(lines) if "for before,after in zip(rootpath" in line]
    invoked = []
    def trace(frame,event,arg):
        if frame.f_code is not mechanisms.native.__code__:
            return None
        if event == "line" and frame.f_lineno == hook_line and not invoked:
            env = frame.f_locals
            if len(env["parent_boundaries"])-1 == lo:
                assert len(env["masks"])-1 == start
                state = env["current"]
                original = state.copy()
                for z in range(len(state)):
                    for v,source in zip(leaves,permutation):
                        if original[z] & (1<<source):
                            state[z] |= 1<<v
                        else:
                            state[z] &= ~(1<<v)
                env["masks"][-1] = state.copy()
                invoked.append(True)
        return trace
    sys.settrace(trace)
    try:
        modified = mechanisms.produce(case)
    finally:
        sys.settrace(previous)
    assert invoked and modified["path"]==record["path"]
    assert modified["facts"]["parent_boundaries"]==record["facts"]["parent_boundaries"]
    replacement = modified["nested_path"][start:end+1]
    assert not verifier.verify_nested(replacement,nodes,record["targets"],len(old_frames[0][0]))
    for new_frame,old_frame in zip(replacement,old_frames[start:end+1]):
        expected = old_frame.copy()
        for v,source in zip(leaves,permutation):
            expected[v] = old_frame[source]
        assert new_frame==expected
    return child_values(replacement[-1],leaves)


def main():
    counts = Counter()
    witnesses = []
    for case in universe.m9({}):
        _,p,_,ch = case["identity"]
        r,spans = run(p["h"],p["q"],ch["shift"],ch["reversal"])
        (hit,),_ = inspect(r,spans,p["h"])
        frames,nodes = r["nested_path"],r["nodes"]
        start,end = hit["nested_span"]
        chains = []
        for x,y,l,rt in hit["matching"]:
            for old,opposite,a,b in [(x,y,l,rt),(y,x,rt,l)]:
                h1 = history(frames,a,0,start)
                h2 = history(frames,b,0,start)
                if len(h1) < 2:
                    continue
                assert h1[-1][1] == [old]
                # Require an actual addition of old at this leaf before its later consumption.
                added = [t for t in range(1,start+1) if old not in frames[t-1][a] and old in frames[t][a]]
                if not added:
                    continue
                assert all(old in frames[t][a] for t in range(added[-1],start+1))
                assert frames[end][a]==[opposite] and frames[end][b]==[old]
                assert all(f[a]==[opposite] and f[b]==[old] for f in frames[end:])
                untouched = len(h2)==1
                counts["prior_receipts_used"]+=1
                counts["counterpart_initially_untouched"]+=untouched
                chains.append(dict(received=old,old_holder=a,counterpart=b,
                                   earlier_history=h1,other_untouched=untouched,
                                   subsequent_holder_history=history(frames,a,start,end),
                                   counterpart_exchange_history=history(frames,b,start,end)))
        leaves = nodes[hit["parents"][1]]
        outcomes = [intervene(case,r,hit,perm) for perm in permutations(leaves)]
        assert len(set(map(tuple,outcomes)))==len(outcomes)
        counts["valid_boundary_permutations"]+=len(outcomes)
        witnesses.append(dict(h=p["h"],q=p["q"],chains=chains,physical_permutations=len(outcomes)))
    return dict(counts=counts,registered_cases=witnesses)


if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
