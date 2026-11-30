"""Test the one-label prediction on stock M5 executions with an unchanged physical prior."""
from collections import Counter, defaultdict
from itertools import permutations, product
from pathlib import Path
import hashlib
import json
import sys
from link import decode, incident

HERE=Path(__file__).resolve().parent
STOCK=HERE.parents[2]/"demos"/"v16.54-parent-support-connectivity"
sys.path.insert(0,str(STOCK))
from mechanisms import produce
from universe import m5
from verifier import verify_record

PALETTE=set(range(8))
BASE=(frozenset({0}),frozenset(range(1,5)),frozenset(range(5,8)))


def record():
    raw=(HERE.parent/"archived_generated_balance"/"original-143.json").read_bytes()
    assert hashlib.sha256(raw).hexdigest()=="13a954e573fbd21fac158163827069d766cf3a014a78a2b20c99debb324587fd"
    doc=json.loads(raw)
    case={"identity":doc["identity"]}
    assert produce(case)==doc and verify_record(case,doc)==[]
    return doc


def choices(groups):
    """All physical choices of the stock guard over presentations of the same cycle."""
    w=list(map(len,groups))
    if max(w)-min(w)<2:
        return set()
    donors=[i for i in range(3) if w[i]>=w[(i+1)%3]+2]
    if not donors:
        donors=[i for i in range(3) if w[i]==max(w)]
    return {(groups[i],groups[(i+1)%3]) for i in donors}


def one_value(values):
    assert len(values)==1
    return next(iter(values))


def display(groups):
    return [sorted(g) for g in groups]


def sample(doc):
    p=doc["path"]
    result=[]
    for i in (0,36,70):
        rows=p[i]
        links={v:incident(rows,v) for v in PALETTE}
        candidates={v:decode(PALETTE,v,links[v]) for v in PALETTE}
        groups=one_value(candidates[0])
        result.append({"frame":i,"anchor_0_pairs":sorted(links[0]),"groups":display(groups),
                       "guard":[display(c) for c in sorted(choices(groups),key=lambda c:min(c[0]))],
                       "completions_by_anchor":[len(candidates[v]) for v in sorted(PALETTE)],
                       "visible_labels_from_anchor_0":sorted({0}.union(*links[0]))})
    return result


def alternatives(doc):
    starts=doc["identity"][2]
    wanted=doc["identity"][1]
    out=[]
    for case in m5({}):
        _,p,rows,command=case["identity"]
        if rows!=starts or not all(p.get(k)==wanted[k] for k in ("sizes","form","h","d","extras")):
            continue
        r=produce(case)
        assert verify_record(case,r)==[]
        moves=r["facts"].get("balancing") or [r["facts"]["relocation"]]
        out.append({"operation":p["kind"],"command":command,"first_arc":[moves[0][k] for k in ("source","destination")],
                    "first_migrant":moves[0]["label"],"relocations":len(moves)})
    return out


def order_test(doc):
    _,p,physical_rows,command=doc["identity"]
    endpoints=[defaultdict(set) for _ in range(4)]
    pair_counts=Counter()
    for order_b,order_c in product(permutations(range(1,5)),permutations(range(5,8))):
        to_physical=(0,*order_b,*order_c)
        to_local={v:i for i,v in enumerate(to_physical)}
        encoded=[sorted(to_local[j] for j in r) for r in physical_rows]
        case={"identity":["M5",p,encoded,command]}
        r=produce(case)
        assert verify_record(case,r)==[]
        def restore(index):
            return [sorted(to_physical[j] for j in row) for row in r["path"][index]]
        assert restore(0)==physical_rows
        first,second=r["facts"]["balancing"]
        x,y=(to_physical[m["label"]] for m in (first,second))
        pair_counts[x,y]+=1
        assert (x in BASE[2]) and (y in BASE[1])
        middle=(BASE[0]|{x},BASE[1],BASE[2]-{x})
        last=(middle[0],middle[1]-{y},middle[2]|{y})
        for j,(frame,wanted,move) in enumerate(((0,BASE,first),(first["end"],middle,second),
                                                  (second["end"],last,None),(-1,None,None))):
            rows=restore(frame)
            link=incident(rows,0)
            groups=one_value(decode(PALETTE,0,link))
            endpoints[j][link].add((x,y))
            if wanted:
                assert groups==wanted
                if move is None:
                    assert choices(groups)==set()
                else:
                    assert choices(groups)=={(groups[move["source"]],groups[move["destination"]])}
            if j==2:
                prior=one_value(decode(PALETTE,0,incident(restore(first["end"]),0)))
                assert one_value(groups[0]-{0})==x and one_value(prior[1]-groups[1])==y
    out=[]
    for stage in endpoints:
        out.append({"distinct_links":len(stage),"fiber_sizes":dict(Counter(len(v) for v in stage.values())),
                    "x_counts_per_link":sorted({len({x for x,y in v}) for v in stage.values()}),
                    "y_counts_per_link":sorted({len({y for x,y in v}) for v in stage.values()})})
    return {"verified_presentations":sum(pair_counts.values()),"migrant_pairs":len(pair_counts),
            "presentations_per_pair":sorted(set(pair_counts.values())),
            "anchor_0_at_start_middle_end_of_moves_canonical_end":out}


if __name__=="__main__":
    doc=record()
    print(json.dumps({"archive_boundaries":sample(doc),"registered_starts":alternatives(doc),
                      "presentations":order_test(doc)},indent=2,sort_keys=True))
