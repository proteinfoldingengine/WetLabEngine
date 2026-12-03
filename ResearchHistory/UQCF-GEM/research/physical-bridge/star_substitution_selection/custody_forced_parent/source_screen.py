"""Bounded literal caller search on pinned scientific kernels, with blob verification."""
from hashlib import sha1
import json
from pathlib import Path
import re
import sys

def scan(root):
    pattern=re.compile(r'\bglue(?:_many)?\s*\(|incompatible overlap sources|v16\.23-overlap-descent')
    files=json.loads(Path(__file__).with_name('source_manifest.json').read_text())
    matches={}
    for entry in files:
        name=entry['path']
        raw=(root/name).read_bytes()
        assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==entry['git_blob'],name
        hits=[i for i,line in enumerate(raw.decode().splitlines(),1) if pattern.search(line)]
        if hits:
            matches[name]=hits
    return dict(scientific_kernels=len(files),matches=matches)

if __name__=='__main__':
    print(json.dumps(scan(Path(sys.argv[1])),indent=2,sort_keys=True))
