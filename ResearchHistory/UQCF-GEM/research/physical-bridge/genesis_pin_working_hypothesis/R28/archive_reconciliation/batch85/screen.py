"""Run with Python 3, pdftotext and a directory containing ROW.md or ROW.pdf from the pinned inventory."""
import sys, json, re, hashlib, subprocess
from pathlib import Path
cache=Path(sys.argv[1])
inventory=json.loads(Path(sys.argv[2]).read_text())['documents']
patterns=[r'counterexample|falsif|refut|contradict',r'withdraw|correcti|supersed|retract',r'not derived|not_derived|supplied|assum',r'placeholder|no such file|failed export']
out=[]
for i in sorted(json.loads(Path('rows.json').read_text())):
    collection,path,blob,size,*_=inventory[i]
    f=cache/(str(i)+Path(path).suffix)
    if not f.exists():
        print('missing',i)
        continue
    b=f.read_bytes()
    if len(b)!=size or hashlib.sha1(b'blob '+str(size).encode()+b'\0'+b).hexdigest()!=blob:
        print('mismatch',i)
        continue
    t=subprocess.check_output(['pdftotext',str(f),'-']).decode() if f.suffix=='.pdf' else b.decode()
    if len(t.strip())<40 or re.search(r'^sed: can.t read|Placeholder content\.',t,re.M|re.I):
        print('held',i)
        continue
    out.append([i,blob,size,len(t),*[len(re.findall(p,t,re.I)) for p in patterns]])
Path('ledger.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
print(len(out),sum(x[2] for x in out),[sum(x[k]>0 for x in out) for k in range(4,8)])
