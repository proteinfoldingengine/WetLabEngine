"""Original unmodified v16.54 M5 larger-module receiver redundancy test.

Source and independent verifier are pinned. The receiving positive-edge
projection is an analytic observation upper bound, not a native read.
"""
from pathlib import Path
import hashlib
import json
import sys

STOCK=Path(__file__).resolve().parents[3] / "demos/v16.54-parent-support-connectivity"
BLOBS={
    "model.py":"a4a6407990c36084ab3b6e8e7da9022a4f9d63a8",
    "mechanisms.py":"ab3541cba29d5e1ebd4fe6c56128daf020c1a81f",
    "verifier.py":"e19999dfd46cd134d8191a59da7b8bf2cdb74b43",
}

def blob(path):
    data=path.read_bytes()
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()

def main():
    for name,want in BLOBS.items():
        got=blob(STOCK/name)
        assert got==want,(name,got,want)
    sys.path.insert(0,str(STOCK))
    import model,mechanisms,verifier
    sizes=[4,6];h=3;k=10;q=6
    params={"kind":"relocate","k":k,"a":[],"q":q,"form":"module","sizes":sizes,"h":h}
    groups=mechanisms.group_parts(sizes)
    original=mechanisms.group_core(groups,h,False)
    params["a"]=[h]*len(original)
    assert len(original)==24
    case={"identity":["M5",params,[sorted(r) for r in original],[1,0]]}
    initial_small=set(range(4));v=4;eventual=initial_small|{v}
    route=model.Path(original);original_replace=route.replace
    first_complete=None
    calls=0
    def capture(i,goal):
        nonlocal first_complete,calls
        original_replace(i,goal)
        calls+=1
        if calls==1:
            first_complete=len(route.vertices)-1
            first_table=route.last
            localsub=[set(row) for row in first_table if len(row)==h and set(row)<=eventual]
            assert len(localsub)==5
            assert set().union(*localsub)==eventual
            deg={x:sum(x in row for row in localsub) for x in eventual}
            assert deg[v]==1
            assert all(deg[x]>=3 for x in initial_small)
    route.replace=capture
    move=mechanisms.relocate(route,groups,1,0,h,False,k)
    assert move["label"]==v and move["source"]==1 and move["destination"]==0
    assert calls==10 and first_complete==4 and len(route.vertices)-1==52
    assert len(move["slots"])==10 and len(move["new_star"])==6
    assert all(set(original[z]) <= set(range(4,10)) for z in move["slots"])
    assert all(set(original[z])&initial_small==set() for z in move["slots"])
    facts={"relocation":dict(move,start=0,end=len(route.vertices)-1)}
    record=mechanisms.result(case,route.vertices,facts)
    relocation_errors=verifier.verify_record(case,record)
    assert not relocation_errors,relocation_errors

    # This is the actual unchanged full stock balance call and its exact verifier.
    full,events=mechanisms.balance_route(original,params)
    assert len(events)==1 and events[0]["start"]==0 and events[0]["end"]==52
    assert list(full[:len(route.vertices)])==route.vertices
    balance_params=dict(params,kind="balance")
    balance_case={"identity":["M5",balance_params,[sorted(r) for r in original],{}]}
    balance_record=mechanisms.result(balance_case,full,{"balancing":events})
    balance_errors=verifier.verify_record(balance_case,balance_record)
    assert not balance_errors,balance_errors

    final_local=[set(row) for row in route.last if len(row)==h and set(row)<=eventual]
    assert len(final_local)==10
    assert all(sum(x in row for row in final_local)==6 for x in eventual)
    print(json.dumps({
       "status":"PASS","stock_blobs":BLOBS,
       "source":v,"initial_sizes":sizes,"h":h,"q":q,
       "first_complete_primitive":first_complete,
       "first_receiver_own_edge_count":5,
       "first_receiver_source_degree":1,
       "first_receiver_original_min_degree":3,
       "old_donor_slots":len(move["slots"]),
       "new_positive_receiver_star_edges":len(move["new_star"]),
       "new_edges_stored_in_original_donor_slots":True,
       "relocation_primitive_edits":len(route.vertices)-1,
       "full_stock_call_prefix_equal":True,
       "relocation_independent_verifier_errors":relocation_errors,
       "full_balance_independent_verifier_errors":balance_errors,
       "terminal_local_edges":len(final_local),
       "terminal_local_all_degrees":6
    },sort_keys=True,indent=2))

if __name__=="__main__":main()
