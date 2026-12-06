"""Publication audit for the original completed independent review, without another model call."""
import json, os, subprocess, sys
from pathlib import Path
from uqcf_v1514_branch_provenance_review import SCIENCE, PATHS, OUT, digest, gitshow, packet, parse_response

EXPECTED_RUN="47710730216"
EXPECTED_HEAD="39c3da77e8354b15b66ed48b2ee62bf5af422594"
EXPECTED_ZIP="a8b7c0c2606867ce8a1d5f57b469d02e1e6523e75602bdceb57c6e7574e7f8d4"
EXPECTED_PROMPT="7bf48911dde304d5d172eb7fa7516c285dd68b7fb7f9bad8febc0e1b42e0cbd0"
EXPECTED_RESPONSE="e5be1c3a4705d77255fb384d1afea2f026953ed282cf305a7d7694a032a9083a"
n="v1514_branch_provenance.json"
members={p.name:digest(p.read_bytes()) for p in OUT.iterdir() if p.is_file()}
ident=json.loads((OUT/"identity.json").read_bytes())
assert ident["run_id"]==EXPECTED_RUN and ident["workflow_head"]==EXPECTED_HEAD and ident["workflow_git_oid"]==EXPECTED_HEAD
assert ident["attempt"]=="1" and ident["science_sha"]==SCIENCE
rep=json.loads((OUT/"replay.json").read_bytes())
assert rep["run_id"]==EXPECTED_RUN and rep["workflow_head"]==EXPECTED_HEAD and rep["attempt"]=="1" and rep["science_sha"]==SCIENCE
assert rep["sha256"]=={str(p):digest(gitshow(p)) for p in PATHS}
for p in PATHS:
    assert p.read_bytes()==gitshow(p)
assert members[n]==rep["reproduced"][n]
raw=(OUT/"response.json").read_bytes()
assert digest(raw)==ident["response_sha256"]==EXPECTED_RESPONSE
request=json.loads((OUT/"request.json").read_bytes())
assert packet()==(OUT/"prompt.txt").read_bytes()==request["contents"][0]["parts"][0]["text"].encode()
assert digest(packet())==ident["prompt_sha256"]==EXPECTED_PROMPT
txt,verdict,model=parse_response(raw)
assert txt==(OUT/"review.txt").read_bytes()
assert verdict==json.loads((OUT/"verdict.json").read_bytes()) and verdict["verdict"]==ident["verdict"]=="ACCEPTED"
assert model==ident["model"]==ident["model_requested"]=="gemini-3.1-pro-preview"
assert json.loads((OUT/"model_metadata.json").read_bytes())["name"]=="models/"+model
new=subprocess.check_output([sys.executable,"-B","ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/v1514_branch_provenance.py"])
# Adjust values only within each numeric row of the exact replayed data. IEEE signed-zero
# serialization, not rounding tolerance for other values, is the only allowed byte difference.
old=(OUT/n).read_bytes()
import re
normalize=lambda x:re.sub(rb"(?m)^( +)-0\.0(?=,?\r?$)",rb"\g<1>0.0",x)
assert normalize(new)==normalize(old) and json.loads(new)==json.loads(old)
assert members=={p.name:digest(p.read_bytes()) for p in OUT.iterdir() if p.is_file()}
manifest=dict(artifact_sha256=members,science_sha=SCIENCE,review_run_id=EXPECTED_RUN,
              review_head=EXPECTED_HEAD,review_attempt="1",review_zip_sha256=EXPECTED_ZIP,
              audit_run_id=os.environ["GITHUB_RUN_ID"],audit_head=os.environ["GITHUB_SHA"],
              audit_attempt=os.environ["GITHUB_RUN_ATTEMPT"],review_verdict=verdict["verdict"],
              local_replay_sha256=digest(new),normalized_replay_sha256=digest(normalize(new)),
              raw_review_replay_sha256=digest(old))
Path("v1514_verified_publication.json").write_text(json.dumps(manifest,indent=2,sort_keys=True)+"\n")
