"""Original M5 full-call canonical reorder: source value in original receiver slots.

Scoped candidate receipt, NOT proof of a physical ownership or native source read.
Imports unchanged pinned M5 worker, model, and original independent verifier.
"""
from pathlib import Path
from itertools import permutations
from collections import Counter
import hashlib
import json
import sys

STOCK=Path(__file__).resolve().parents[3]/"demos/v16.54-parent-support-connectivity"
BLOBS={
  "model.py":"a4a6407990c36084ab3b6e8e7da9022a4f9d63a8",
  "mechanisms.py":"ab3541cba29d5e1ebd4fe6c56128daf020c1a81f",
  "verifier.py":"e19999dfd46cd134d8191a59da7b8bf2cdb74b43",
}

def hashblob(path):
    b=path.read_bytes()
    return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()

def asmask(row):
    return sum(1<<v for v in row)

def is_unique_on_visible_rows(rows, mover):
    """Full automorphism census of entire uncolored projected row multiset.

    Return None where the support is too large to enumerate; no assertion of
    source uniqueness can be made in that case.
    """
    if any(len(row)!=3 for row in rows):
        return None
    labels=sorted(set().union(*rows))
    if mover not in labels or len(labels)>7:
        return None
    mapping={x:i for i,x in enumerate(labels)}
    r=Counter(tuple(sorted(mapping[x] for x in row)) for row in rows)
    orbit=set()
    aut=0
    for p in permutations(range(len(labels))):
        transformed=Counter(tuple(sorted(p[x] for x in row)) for row in r.elements())
        if transformed==r:
            aut+=1
            orbit.add(labels[p[mapping[mover]]])
    return dict(unique=(orbit=={mover}),orbit_size=len(orbit),
                orbit=sorted(orbit),aut=aut,visible_labels=labels)

def main():
    for name,v in BLOBS.items():
        got=hashblob(STOCK/name)
        assert got==v,(name,got,v)
    sys.path.insert(0,str(STOCK))
    import model,mechanisms,verifier
    h=3;k=10;q=6
    sizes=[4,6];params={"kind":"balance","k":k,"a":[],"q":q,"form":"module","sizes":sizes,"h":h}
    groups=mechanisms.group_parts(sizes)
    original=mechanisms.group_core(groups,h,False)
    assert len(original)==24
    params["a"]=[h]*len(original)
    small=frozenset(range(4));mover=4
    receivers=tuple(i for i,row in enumerate(original) if set(row)<=small)
    donors=tuple(i for i,row in enumerate(original) if set(row).isdisjoint(small))
    assert receivers==(0,1,2,3) and len(donors)==20
    full,events=mechanisms.balance_route(original,params)
    assert len(events)==1 and events[0]['start']==0 and events[0]['end']==52
    case={"identity":["M5",params,[sorted(x) for x in original],{}]}
    assert verifier.verify_record(case,mechanisms.result(case,full,{"balancing":events}))==[]

    # Independent phase-index reconstruction with the SAME original functions.
    groups=mechanisms.group_parts(sizes)
    route=model.Path(original)
    mechanisms.normalize_extras(route,groups,h,False,k)
    extras_end=len(route.vertices)-1
    move=mechanisms.relocate(route,groups,1,0,h,False,k)
    relocation_end=len(route.vertices)-1
    ordered=sorted(groups,key=len)
    canonical=mechanisms.group_parts(list(map(len,ordered)))
    mapping={x:y for old,new in zip(ordered,canonical)
             for x,y in zip(sorted(old),sorted(new))}
    route.rename(mapping)
    rename_end=len(route.vertices)-1
    edges=mechanisms.group_core(canonical,h,False)
    reps={next(i for i,row in enumerate(route.last) if row==edge) for edge in edges}
    for i in range(len(original)):
        if i not in reps:
            route.replace(i,edges[0])
    pad_end=len(route.vertices)-1
    desired=sorted(edges+[edges[0]]*(len(original)-len(edges)),
                   key=lambda row:tuple(sorted(row)))
    route.reorder(desired)
    reorder_end=len(route.vertices)-1
    assert full==route.vertices,(len(full),len(route.vertices))
    assert relocation_end==52
    assert all(tuple(full[t][i] for i in receivers)
               ==tuple(full[0][i] for i in receivers) for t in range(relocation_end+1))
    assert all(all(mover not in full[t][i] for i in receivers)
               for t in range(relocation_end+1))

    entry=tuple(full[0][i] for i in receivers)
    first_change=next((t for t in range(1,len(full))
                      if tuple(full[t][i] for i in receivers)!=entry),None)
    first_arrival=next((t for t in range(1,len(full))
                       if any(mover in full[t][i] for i in receivers)),None)
    first_exact_unique=None
    events_observed=[]
    last_sig=None
    for t,frame in enumerate(full):
        slot_rows=tuple(frame[i] for i in receivers)
        if first_arrival is None or t<first_arrival: continue
        sig=is_unique_on_visible_rows(slot_rows,mover)
        if sig is not None and sig['unique'] and first_exact_unique is None:
            first_exact_unique=t
        if sig is not None:
            key=(sig['orbit_size'],tuple(len(row) for row in slot_rows),
                 tuple(sorted(map(asmask,slot_rows))))
            if key!=last_sig:
                events_observed.append({'frame':t,'orbit_size':sig['orbit_size'],
                                        'aut':sig['aut'],'receiver_rows':[sorted(row) for row in slot_rows]})
                last_sig=key

    # The preregistered positive alternative is REJECTED: even canonical
    # reordering never puts original mover 4 in any originally receiving slot.
    assert first_arrival is None,first_arrival
    assert first_exact_unique is None,first_exact_unique
    assert first_change is not None and first_change>relocation_end
    assert pad_end<=first_change<=reorder_end
    assert all(mover not in full[-1][i] for i in receivers)

    print(json.dumps({
       "status":"PASS_NEGATIVE","scope":"original input row slots, not physical receiver ownership/consumer",
       "blob_provenance":BLOBS,"mover":mover,"original_receiving_slots":list(receivers),
       "original_donor_slots":len(donors),"phase_boundaries":{
            "normalize_extras":extras_end,
            "relocation":relocation_end,
            "rename":rename_end,
            "repair_padding":pad_end,
            "reorder":reorder_end},
       "full_original_verifier_errors":[],
       "exact_second_original_function_reconstruction":True,
       "receiver_slots_unchanged_through_relocation":True,
       "never_any_source_in_initial_receiver_slots":True,
       "first_receiver_slot_changed":first_change,
       "first_mover_arrival_to_original_receiver_slot":first_arrival,
       "first_all_exact_receiver_projection_unique_mover":first_exact_unique,
       "terminal_original_receiver_slot_rows":[sorted(full[-1][i]) for i in receivers],
       "terminal_uncolored_projection_source_orbit":is_unique_on_visible_rows(tuple(full[-1][i] for i in receivers),mover),
       "projection_trace":events_observed[:30]
       },sort_keys=True,indent=2))

if __name__=="__main__":main()
