"""Check complete common histories, possible operations, and the PR #204 boundary."""
from hashlib import sha256
from itertools import combinations, product
from math import ceil, comb, log2
from pathlib import Path
import json
import sys

PREVIOUS = Path(__file__).resolve().parent.parent / "inherited_reciprocal_clearance"
sys.path.insert(0, str(PREVIOUS))
from exchange import run


def code(value):
    return json.dumps(value, separators=(",",":"),sort_keys=True).encode()


def cohort(h, q):
    n = comb(h+q-2,h)
    return {(shift, rev):run(h,q,shift,rev)
            for shift,rev in product(range(2*n),(0,1))}


def setup_cut(record):
    p = record["facts"]["parent_record"]["facts"]["coexist_end"]
    return p, record["facts"]["parent_boundaries"][p]


def decode_frame(frame, nodes, h):
    tight = [p for p in nodes[0] if len(frame[p]) == h]
    outsiders = [p for p in tight if all(p == v or not set(frame[p]) & set(frame[v]) for v in tight)]
    d, = outsiders
    peers = set(tight) - {d}
    return d,peers


def changes(before, after):
    return {(v,x,x in b) for v,(a,b) in enumerate(zip(before,after)) for x in set(a)^set(b)}


def check_shape(h,q,runs):
    n = comb(h+q-2,h)
    baseline, _ = runs[(n,0)]
    p, t = setup_cut(baseline)
    history = baseline["nested_path"]
    parents = baseline["path"]
    nodes = baseline["nodes"]
    assert len(history) == t+1 and len(parents) == p+1
    common = [key for key,(rec,_) in runs.items()
              if rec["nodes"]==nodes and rec["nested_path"][:t+1]==history]
    assert set(common) == {(s,0) for s in [0,*range(n,2*n)]}
    current = history[-1]
    d, peers = decode_frame(current,nodes,h)
    assert d == nodes[0][0] and len(peers)==n
    seen_partners = set()
    signed = []
    first_sites = set()
    alternatives = []
    altered_nodes = set()
    altered_labels = set()
    for f,g in zip(history,history[1:]):
        (v,x,_), = changes(f,g)
        altered_nodes.add(v)
        altered_labels.add(x)
    assert peers<=altered_nodes and altered_labels == set(current[0])
    for key in common:
        r,spans = runs[key]
        assert setup_cut(r) == (p,t) and r["path"][:p+1] == parents
        facts = r["facts"]["parent_record"]["facts"]
        slot = facts["target_order"].index(0)
        if key==(n,0):
            assert slot==0 and not spans
            alternatives.append(dict(shift=n,operation="stop",slot_supplies_position_zero=slot,
                                     singleton_result_at_D=[current[v] for v in nodes[d]]))
            continue
        lo,hi,i,j = spans[0]
        assert lo==p and i==0 and slot==j
        peer=nodes[0][j]
        assert peer in peers and peer not in seen_partners
        seen_partners.add(peer)
        next_frame = r["nested_path"][r["facts"]["parent_boundaries"][hi]]
        delta = changes(current,next_frame)
        signed.append(delta)
        first_sites.add(next(iter(changes(current,r["nested_path"][t+1]))))
        alternatives.append(dict(shift=key[0],operation="swap",partner_row=j,partner_node=peer,
                                 slot_supplies_position_zero=slot, partner_holding=current[peer],
                                 singleton_result_at_D=[next_frame[v] for v in nodes[d]]))
    assert peers==seen_partners
    intersection=set.intersection(*signed)
    forced = {(d,x,False) for x in current[d]} | {(v,current[v][0],False) for v in nodes[d]}
    assert intersection == forced
    actor_intersection = set.intersection(*[{v for v,_,_ in delta} for delta in signed])
    assert actor_intersection == {d,*nodes[d]}
    assert len({tuple(v[0] for v in alt["singleton_result_at_D"]) for alt in alternatives}) == n+1
    return dict(h=h,q=q,n=n,parent_edits=p,nested_edits=t,
                common_prefix_sha256=sha256(code(history)).hexdigest(), alternatives=alternatives,
                additional_fixed_length_bits=ceil(log2(n+1)),distinct_first_primitives_if_advancing=len(first_sites),
                intrinsic_parent=d,common_signed_changes_if_advancing=sorted(intersection),
                all_peer_sites_touched_in_shared_prefix=True,all_labels_touched=True)


def focal(runs):
    reference = runs[(7,0)][0]
    H=reference["nested_path"][:125]
    same_history, same_frame = [], []
    for key,(r,_) in runs.items():
        fs=r["nested_path"]
        if fs[:125] == H:
            same_history.append(list(key))
        for step,f in enumerate(fs):
            if f==H[-1]:
                edit=sorted(changes(f,fs[step+1])) if step+1<len(fs) else "stop"
                same_frame.append(dict(shift=key[0],reverse=key[1],step=step,next_edit=edit))
    return dict(same_full_history=same_history,same_indexed_state=same_frame)


def main():
    results = []
    witness = None
    for h,q in product((2,3),(3,4)):
        runs = cohort(h,q)
        results.append(check_shape(h,q,runs))
        if (h,q)==(2,4):
            witness = focal(runs)
    return dict(shapes=results,pr204_edit124=witness)


if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
