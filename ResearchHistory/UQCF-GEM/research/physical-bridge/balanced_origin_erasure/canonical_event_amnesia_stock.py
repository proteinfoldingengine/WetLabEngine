"""Two completely verified original M5 calls can share ordered final rows.

Positive movement history versus already-balanced input. Never represent
these as a fixed-receiver-prior counterfactual or native event-read result.
"""
from pathlib import Path
import hashlib
import json
import sys
from reorder_access_stock import is_unique_on_visible_rows

ROOT=Path(__file__).resolve().parents[3]/"demos/v16.54-parent-support-connectivity"
BLOBS={
  "model.py":"a4a6407990c36084ab3b6e8e7da9022a4f9d63a8",
  "mechanisms.py":"ab3541cba29d5e1ebd4fe6c56128daf020c1a81f",
  "verifier.py":"e19999dfd46cd134d8191a59da7b8bf2cdb74b43",
}

def blob(path):
    s=path.read_bytes()
    return hashlib.sha1(b"blob "+str(len(s)).encode()+b"\0"+s).hexdigest()


def original_arm(mechanisms,verifier,kind,sizes,extra):
    h=3;k=10;q=6
    rows=mechanisms.group_core(mechanisms.group_parts(sizes),h,False)
    rows+= [list(range(k)) for _ in range(extra)]
    p={"kind":"balance","k":k,"a":[h]*len(rows),"q":q,
       "h":h,"sizes":list(sizes),"form":"module","extras":"full" if extra else "none"}
    # The stock verifier ignores extras metadata, but treat cases with explicit
    # width-floor and expected-row-count parameters and no changed source code.
    case={"identity":["M5",p,[sorted(e) for e in rows],{}]}
    path,events=mechanisms.balance_route(rows,p)
    record=mechanisms.result(case,path,{"balancing":events})
    err=verifier.verify_record(case,record)
    assert not err,(kind,err[:10])
    return rows,path,events


def main():
    for name,sha in BLOBS.items():
        assert blob(ROOT/name)==sha,(name,blob(ROOT/name),sha)
    sys.path.insert(0,str(ROOT))
    import mechanisms,verifier
    # Event arm: 4+6 balanced into 5+5. No padding at entry.
    a0,a,ea=original_arm(mechanisms,verifier,"relocated",(4,6),0)
    # No-event arm: already 5+5, with four full-width pads to give 24 rows.
    b0,b,eb=original_arm(mechanisms,verifier,"already_balanced",(5,5),4)
    assert len(a0)==len(b0)==24
    assert a0!=b0 and a[0]!=b[0]
    assert len(ea)==1 and ea[0]["source"]==1 and ea[0]["destination"]==0 and ea[0]["label"]==4
    assert not eb
    assert ea[0]["end"]==52
    assert a!=b
    assert a[-1]==b[-1],(a[-1],b[-1])
    projected_a=tuple(a[-1][i] for i in range(4))
    projected_b=tuple(b[-1][i] for i in range(4))
    assert projected_a==projected_b
    witness=is_unique_on_visible_rows(projected_a,4)
    # The source-looking original-slot hypothesis was falsified by the
    # full stock reorder: all first four positions become canonical
    # duplicates of 012, and the mover is absent from this projection.
    assert witness is None, witness
    assert [sorted(v) for v in projected_a]==[[0,1,2]]*4
    print(json.dumps({
        "status":"PASS","type":"matched final *ordered table*, not matched initial physical state",
        "archived_blobs":BLOBS,
        "total_rows_each":len(a0),
        "event_arm":{"initial_modules":[4,6],"full_primitive_edits":len(a)-1,
                     "moves":[[e["source"],e["destination"],e["label"]] for e in ea],
                     "move_end":ea[0]["end"],"verifier_errors":[]},
        "no_event_arm":{"initial_modules":[5,5],"full_padding_at_entry":4,
                        "full_primitive_edits":len(b)-1,"moves":[],
                        "verifier_errors":[]},
        "ordered_endpoints_equal":True,
        "projection_first_four_rows_equal":True,
        "both_terminal_first_four_rows":[sorted(v) for v in projected_a],
        "both_terminal_projection_unique_degree_label":None,
        "both_terminal_projection_source_absent":True,
        "both_terminal_projection_source_orbit":witness,
        "literal_later_event_record_from_endpoint_ambiguous":True
    },indent=2,sort_keys=True))


if __name__=="__main__": main()
