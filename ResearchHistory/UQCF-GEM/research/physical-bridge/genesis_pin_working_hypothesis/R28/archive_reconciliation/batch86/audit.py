"""Run from this directory with a Batch 85 cache of ROW.md or ROW.pdf and pdftotext."""
import json,hashlib,re,sys,subprocess
from pathlib import Path
from collections import Counter
base=Path(sys.argv[1])
result=[]
for i,blob,size,chars,h,r,*_ in json.loads(Path('../batch85/ledger.json').read_text()):
    if not (h or r): continue
    f=base/f'{i}.md'
    if not f.exists(): f=base/f'{i}.pdf'
    b=f.read_bytes()
    assert len(b)==size and hashlib.sha1(b'blob '+str(size).encode()+b'\0'+b).hexdigest()==blob
    t=b.decode() if f.suffix=='.md' else subprocess.check_output(['pdftotext',str(f),'-']).decode()
    lines=t.splitlines()
    def hits(pattern):
        return [j for j,s in enumerate(lines,1) for m in re.finditer(pattern,s,re.I)]
    a=hits('counterexample|falsif|refut|contradict')
    c=hits('withdraw|correcti|supersed|retract')
    assert (len(a),len(c))==(h,r)
    result.append([i,blob,f.suffix,a,c])
assert len(set(x[1] for x in result))==len(result)==338
print(Counter((bool(a),bool(c)) for i,b,f,a,c in result),Counter(x[2] for x in result))
Path('hits.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
