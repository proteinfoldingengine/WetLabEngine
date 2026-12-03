"""Compare opposite openings with the same physical input, rank and endpoint."""
import gzip
from hashlib import sha256
import json
from pathlib import Path
import sys
from replay import BINARY, columns, stock, verifier

def panel(path):
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == 'f2de35e7f7fea13621c332cae71dbdc69da63cf8dd806827601fa90b07145a25'
    doc = json.loads(gzip.decompress(raw))
    entry, = [e for e in doc['entries'] if (e['m'],e['k'])==(2,2)]
    states = entry['graph']['states']
    cases = []
    for common in (0,1):
        for rich_site in (1,2):
            rows = [[0,1],[common],[common]]
            rows[rich_site] = [0,1]
            start = columns(rows,2)
            idx = states.index(start)
            rec = entry['normalizations'][idx]
            assert rec['state'] == idx and rec['q'] == 1
            flat = [states[j] for j in rec['path']]
            nested = stock.normalize(start,BINARY,2,[1])
            canonical = verifier.model(BINARY,[1],2)[2]
            for word in (flat,nested):
                assert verifier.path_check(BINARY,2,[1],word,start,canonical)==0
            other = 1-common
            cut, gain = list(start), list(start)
            cut[other] ^= 1<<rich_site
            gain[other] |= 1<<(3-rich_site)
            assert flat[1]==cut and nested[1]==gain
            cases.append(dict(common_role=common,double_tip=rich_site,star_ids=rec['path'],
                              star=flat,recursive=nested))
    return cases


if __name__ == '__main__':
    archive = (Path(sys.argv[2]) if len(sys.argv)>2 else
               Path(sys.argv[1])/'ResearchHistory/UQCF-GEM/demos/v16.43-star-fiber-classification/evidence/science/scientific/CERTIFICATE.json.gz')
    print(json.dumps(panel(archive),indent=2,sort_keys=True))
