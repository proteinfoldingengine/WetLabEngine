"""Exact check of the integer pair-only witnesses: pair counts equal w exactly, 0/1 values, off-core weight (lower bound on the max)."""
import json
import cert_verify as V
W=json.load(open('pair_only_witnesses.json')); rep={}
for key,d in W.items():
    s=tuple(d['sizes']); k,core,T,P,Q,w=V.setup(s)
    X={frozenset(map(int,t.split(','))) for t in d['triples']}
    pair_ok=all(sum(1 for t in X if p<=t)==w[p] for p in P)
    off=sum(1 for t in X if t not in core)
    guard_ok=all(sum(1 for t in X if t<=q)>=1 for q in Q)
    rep[key]=dict(pair_counts_exact=pair_ok,offcore_weight_exact=off,guard_satisfied=guard_ok)
    print(key,rep[key])
json.dump(rep,open('pair_only_witness_report.json','w'),indent=1,sort_keys=True)
