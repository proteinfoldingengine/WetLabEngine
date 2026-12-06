from pathlib import Path
import hashlib
import json
from zipfile import ZipFile
import sys

def sha(data):
    return hashlib.sha256(data).hexdigest()

study = Path(__file__).resolve().parent
receipts = study / "review" / "46578895866"
demos = study.parents[2] / "demos"
if len(sys.argv) > 1:
    study, receipts, demos = map(Path, sys.argv[1:])
p = receipts
m = json.loads((p / "READBACK.json").read_bytes())
packs={}
for a in m["artifacts"]:
    f=p/(a["name"]+".zip")
    b=f.read_bytes()
    assert len(b)==a["bytes"] and "sha256:"+sha(b)==a["digest"]
    with ZipFile(f) as z:
        assert z.testzip() is None
        packs[a["name"]]={n:z.read(n) for n in z.namelist()}
full=packs["three-recipient-cover-publication"]
assert all(full[n]==b for pack in packs.values() for n,b in pack.items())
pub=json.loads(full["publication.json"]);identity=json.loads(full["identity.json"]);verdict=json.loads(full["verdict.json"])
assert pub["validated_evidence"]=={n:sha(b) for n,b in full.items() if n!="publication.json"}
assert identity["response_sha256"]==sha(full["response.json"]) and identity["prompt_sha256"]==sha(full["prompt.txt"])
for k in ["scientific_sha","workflow_sha"]:assert pub[k]==identity[k]==m[k]
assert int(identity["run_id"])==m["run"]
packet=json.loads(full["request.json"])["contents"][0]["parts"][0]["text"].encode()
assert packet==full["prompt.txt"]
manifest=json.loads((study/"MANIFEST.json").read_bytes())
for group, root in (("files", study),("dependencies",demos)):
    for row in manifest[group]:
        raw=(root/row["path"]).read_bytes()
        git_blob=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
        assert sha(raw)==row["sha256"] and len(raw)==row["bytes"] and git_blob==row["git_blob"]
        assert raw in packet
for n in ["paths","results"]:assert (study/(n+".json")).read_bytes()==full[n+".json"]
for j in m["jobs"]:
    assert j["conclusion"]=="success" and "Cleaning up orphan processes" in (p/(j["name"]+".log")).read_text()
assert verdict["verdict"]==identity["verdict"]=="ACCEPTED"
assert not any(verdict[k] for k in ("findings","counterexamples","missing_assumptions"))
assert verdict["native_bridge_status"]=="NOT_DERIVED"
for n in ("verdict.json","identity.json","publication.json","response.json","replay.json"):
    assert (p/n).read_bytes() == full[n]
assert len(m["jobs"]) == len(packs) == m["verified_artifacts"] == 3
assert m["model"] == identity["model"] and m["raw_response_sha256"] == sha(full["response.json"])
assert m["verdict"] == verdict["verdict"] and m["bridge"] == verdict["native_bridge_status"]
print(m["model"], m["verdict"], m["bridge"], m["raw_response_sha256"])
