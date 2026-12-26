from pathlib import Path
from decimal import Decimal as D
import re, json, hashlib, sys
# Pass the root of the pinned WetLabEngine checkout as argv[1].
data={}
for row in json.loads(Path(__file__).with_name('sources.json').read_text()):
    raw=(Path(sys.argv[1])/row['path']).read_bytes()
    assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==row['blob']
    if row["path"].endswith(".pdf"): continue
    data[row['row']]=raw.decode()
def pair(i):
    return tuple(map(D,re.findall(r'offset[:= ]*\*\*([0-9.]+) kpc',data[i],re.I)))
assert pair(275)==pair(274)==(D('306.0'),D('182.3'))
assert pair(300)==(D('80.6'),D('80.2'))
for i in [274,275,277,300]:
    assert all(s in data[i] for s in ['0.1065','0.0907'])
for a,b in zip(pair(300),pair(275)):
    print(a,b,b-a,round(b/a,3))
assert pair(300)[0]*pair(275)[1]!=pair(300)[1]*pair(275)[0]

from math import hypot
# Bradac et al. Table 2, manual transcription, arcmin. Printed scale 260 kpc/arcmin.
for x,y,u,v,target in [(0.26,-0.01,1.06,0.84,306.0),(-0.05,0,-0.73,0.10,182.3)]:
    a=hypot(x-u,y-v)
    print(round(a*260,3),round(target/a,3))
    print("Upper bound at fixed scale with ±0.005 arcmin per component",round(hypot(abs(x-u)+.01,abs(y-v)+.01)*260,3))
