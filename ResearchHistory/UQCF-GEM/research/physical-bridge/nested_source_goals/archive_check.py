"""Screen the hash-bound v16.52 parent campaign for the two nested anchor decisions."""
from collections import Counter
from pathlib import Path
import gzip
import hashlib
import json
import sys

STOCK = Path(__file__).resolve().parents[3]/"demos"/"v16.52-recursive-ternary-composition"
sys.path.insert(0,str(STOCK))
import producer
import verifier

DIGEST = "374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9"


def main():
    data = (STOCK/"evidence/science/scientific/CERTIFICATE.json.gz").read_bytes()
    assert hashlib.sha256(data).hexdigest() == DIGEST
    cases = json.loads(gzip.decompress(data))["cases"]
    template = producer.TREES["H"]
    counts = Counter()
    example = {}
    for idx,case in enumerate(cases):
        s = case["spec"]
        if s["tree"]!="H" or s["q"][:3]!=[2,2,3]:
            continue
        counts["structural_candidates"] += 1
        if case["failure"] is not None:
            counts["failed_original_records"] += 1
            continue
        q,k = s["q"],s["k"]
        stack = []
        chain = []
        def observer(frame,event,arg):
            if frame.f_code is not producer.normalize.__code__:
                return
            if event=="call":
                if not stack:
                    stack.append(((),tuple(range(k))))
                else:
                    parent=frame.f_back.f_locals
                    pos,physical=stack[-1]
                    pos=pos+(parent["i"],)
                    selected = parent.get("chosen",())
                    labels = tuple(physical[j] for j in parent["labels"])
                    if pos in ((0,),(0,0)):
                        anchor = parent.get("anchor")
                        children=parent["children"]; current=parent["current"]
                        heads=[{j for j in range(len(current)) if current[j]>>c&1} for c in children]
                        shared=[a&b for n,a in enumerate(heads) for b in heads[n+1:] if a&b]
                        active = parent["middle"] and parent["i"] in selected and parent["w"][parent["c"]]<parent["k"]
                        chain.append((active, physical[anchor] if active else None,
                                      len(shared)==1 and len(shared[0])==1,labels))
                    stack.append((pos,labels))
            elif event=="return":
                stack.pop()
        previous=sys.getprofile()
        sys.setprofile(observer)
        try:
            path=producer.normalize(case["start"],template,k,q)
        finally:
            sys.setprofile(previous)
        assert path==case["path"]
        verifier.path_check(template,k,q,path,case["start"],producer.canonical(template,k,q))
        counts["original_paths_reverified"]+=1
        upper,lower=chain
        if upper[0] and lower[0]:
            counts["both_anchor_promotions_executed"]+=1
            if upper[1]!=lower[1] and upper[1] in lower[3]:
                counts["distinct_promoted_anchors_at_receiver"]+=1
                if lower[3][:2]!=(lower[1],upper[1]):
                    raise AssertionError("wrong receiver goal prefix")
                if not example:
                    example.update(record=idx,spec=s,outer=upper[1],inner=lower[1],
                                   receiver_columns=lower[3],unique_overlaps=[upper[2],lower[2]])
                if upper[2] and lower[2] and len(lower[3])==3:
                    counts["both_overlaps_unique_three_receiver_columns"]+=1
    return {"certificate_sha256":DIGEST,"records_in_campaign":len(cases),"screen":dict(counts),
            "example_of_distinct_promotions":example,
            "strict_hits":counts["both_overlaps_unique_three_receiver_columns"]}


if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
