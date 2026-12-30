"""Run in batch87 with Batch 85 source cache and pinned research-documents.json."""
import json,sys,hashlib,re,subprocess
from pathlib import Path
from collections import Counter
cache=Path(sys.argv[1])
docs=json.load(open(sys.argv[2]))['documents']
queue=json.load(open('../batch86/queues.json'))['counterexample language']
out=[]
for i,path,*_ in queue:
    _,p,b,n,*_=docs[i]
    f=cache/(str(i)+Path(p).suffix)
    data=f.read_bytes()
    assert path==p and len(data)==n and hashlib.sha1(b'blob '+str(n).encode()+b'\0'+data).hexdigest()==b
    t=data.decode() if f.suffix=='.md' else subprocess.check_output(['pdftotext',str(f),'-']).decode()
    lines=t.splitlines()
    hits=[j for j,s in enumerate(lines) if re.search('counterexample|refut',s,re.I)]
    assert hits
    def locate(pattern):
        return [j+1 for j in hits if re.search(pattern,' '.join(lines[max(0,j-1):j+2]),re.I)]
    action=locate(r'\bidentity\b|unchanged|non.?trivial|no.?op\b|\bidle\b|forced|stutter|inaction|doing nothing|zero coupling')
    empty=locate(r'no (?:listed |reported )?counterexamples|counterexamples?.{0,15}(?:empty|\[\])|empty.{0,60}counterexamples?|no findings.{0,60}counterexamples?')
    group='action cue' if action else 'only possible boilerplate' if len(empty)==len(hits) else 'other'
    out.append([i,b,group,[j+1 for j in hits],action,empty])
assert len({x[1] for x in out})==len(out)==174
print(Counter(x[2] for x in out),sum(len(x[3]) for x in out))
Path('contexts.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
