"""Load the unchanged archived worker and its typed P1 comparison."""
import gzip
import hashlib
import json
from pathlib import Path
import sys

SRC = Path(sys.argv[1]).resolve()
for name, digest in {
    "producer.py": "be2e9d565127a97a5c40b8dc90b4c7e317001e738e240edfaf994f08b2adbc17",
    "verifier.py": "c470ae1fc854465d088157c2ea95e81d9a5ade25fd18122ef224e61cb314b6bc",
    "coverage.py": "af32c777264d094f044727d581fafe90d37b2888f69e68e42ad9499b18244c67",
}.items():
    assert hashlib.sha256((SRC / name).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(SRC))
import producer
import verifier

lineage_dir = SRC.parents[1] / "foundational-closure-verification"
blob = (lineage_dir / "lineage.py").read_bytes()
assert hashlib.sha1(b"blob " + str(len(blob)).encode() + b"\0" + blob).hexdigest() == "e95e3e978779164dd91f09b80e3389247e6320c2"
sys.path.insert(0, str(lineage_dir))
from lineage import Carrier, Pruning


def certificate():
    raw = (SRC / "evidence/science/scientific/CERTIFICATE.json.gz").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == "374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9"
    return json.loads(gzip.decompress(raw))


def typed_step(pre, post, owners, j, ch):
    address = {0: ()}
    for p, children in ch.items():
        for k, v in enumerate(children):
            address[v] = address[p]+(k,)
    def carrier(support):
        return Carrier('one-label-fixed-tree', tuple(address[v] for v in ch if support >> v & 1))
    fine, coarse = carrier(pre[j]), carrier(post[j])
    grades = {key: 0 for key in fine.keys}
    for (label, _), site in owners.items():
        if label == j:
            grades[address[site]] += 1
    before = [grades[v] for v in fine.keys]
    after = Pruning(fine,coarse).aggregate(before)
    return int(before[fine.keys.index(())]), int(after[coarse.keys.index(())])


def initial_owners(start):
    return {(j,v):v for j,mask in enumerate(start) for v in range(mask.bit_length()) if mask >> v & 1}


def root_ids(owners):
    return {key for key,site in owners.items() if site == 0}


def move(pre, post):
    j, = (j for j,(a,b) in enumerate(zip(pre,post)) if a != b)
    delta = pre[j] ^ post[j]
    assert delta.bit_count() == 1
    return j, delta.bit_length()-1, pre[j] < post[j]


def transfer(owners, j, v, add, par):
    if not add:
        for token,site in owners.items():
            if token[0] == j and site == v:
                owners[token] = par[v]
