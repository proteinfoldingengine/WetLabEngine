"""Compare fresh outputs with the original M6 and M9 campaign record lines."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import gzip
import io
import json
import sys

from exchange import inspect, run, mechanisms, verifier

ARCHIVES = {
    6: ("e97aa3370c502df7e10dc971a5ef80d92c0795394ce4457493a9672ab0accb90", "ef3f762064c2d02389ce448e777de8ed544018e0e39173f6c51a5b32f15bf468"),
    7: ("4460ef5858ff942f4f8b570988a2d92c7618972ef61def67306e6c16f3f057d5", "01e8ea06df88c822886cbdac6fcaeee9efb979d5be24be7cce7e0b7acfd12d7d")
}
EVIDENCE = Path(mechanisms.__file__).parent / "evidence/validated/run-37075311542-attempt-1"


def audit(paths):
    counts = Counter()
    bound_records = []
    parent_handoff = None
    for (shard,(outer_hash,member_hash)), path in zip(ARCHIVES.items(),paths,strict=True):
        assert sha256(path.read_bytes()).hexdigest() == outer_hash
        with ZipFile(path) as archive:
            offset = json.loads(archive.read("scientific/DOMAIN_FREEZE.json"))["start"]
            blob = archive.read("scientific/RECORDS.jsonl.gz")
            assert sha256(blob).hexdigest() == member_hash
        with gzip.GzipFile(fileobj=io.BytesIO(blob)) as stream:
            for index, line in enumerate(stream,offset):
                tag = b'"identity":["M6"' if shard == 6 else b'"identity":["M9"'
                if tag not in line:
                    continue
                raw = json.loads(line)
                family, p, _, command = raw["identity"]
                if family != ("M6" if shard == 6 else "M9"):
                    continue
                case = {"identity":raw["identity"]}
                if family == "M9":
                    outcome, spans = run(p["h"],p["q"],command["shift"],command["reversal"])
                else:
                    outcome = mechanisms.produce(case)
                encoded = json.dumps(outcome,sort_keys=True,separators=(",",":")).encode() + b"\n"
                assert encoded == line
                assert not verifier.verify_record(case,raw)
                counts[family + "_" + raw["status"]] += 1
                if family == "M6" and raw["status"]=="PASS" and (p["h"], p["q"], command["shift"], command["reversal"]) == (2,4,7,0):
                    lift, _ = run(2,4,7,0)
                    assert lift["facts"]["parent_record"] == raw
                    parent_handoff = dict(index_zero_based=index, bytes=len(line),
                                          record_line_sha256=sha256(line).hexdigest())
                if family == "M9":
                    examples,peak = inspect(raw,spans,p["h"])
                    bound_records.append(dict(index_zero_based=index, h=p["h"], q=p["q"],
                                              record_line_sha256=sha256(line).hexdigest(), bytes=len(line),
                                              matched_pairs=sum(len(v["matching"]) for v in examples),
                                              max_nonsingleton_leaves=peak))
    assert counts == {"M6_PASS":92,"M6_REFUSED":84,"M9_PASS":4}
    assert parent_handoff is not None
    return dict(run=37075311542,counts=counts,records=bound_records,parent_handoff=parent_handoff)


if __name__ == "__main__":
    paths = [Path(p) for p in sys.argv[1:]] or [EVIDENCE / f"shard-{n}/original.zip.part0000" for n in ARCHIVES]
    print(json.dumps(audit(paths),indent=2,sort_keys=True))
