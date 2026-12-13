"""Lossless compact representation of this specific executed result, not a new execution."""
import json,struct,hashlib
from fractions import Fraction as F
from itertools import product
from pathlib import Path
ROOT=Path(__file__).resolve().parent
TS=(F(1,5),F(1,2),F(4,5)); ETAS=(F(1,4),F(1,2),F(3,4))
def words(n):
    for k in range(n+1):yield from product(TS,repeat=k)
def prediction(d,e,w):
    p,q=(1+(d-1)*e)/d,(d-1)*(1-e)/d
    for t in w:
        u=t*p+(1-t)*q/(d-1);p,q=(1+(d-1)*e)*u,(1-e)*(p+q-u)
    return p+q,p/(p+q)
def bits(x):return struct.unpack('>Q',struct.pack('>d',x))[0]
def num(x):return struct.unpack('>d',struct.pack('>Q',x))[0]
def key(w):return ','.join(map(str,w))
def parse(w):return tuple(map(F,w.split(','))) if w else ()
def encode(original):
    compact={'summary':original['summary']}
    for group in ('stock','focus_replays'):
        rows=[]
        for x in original[group]:
            d=x.get('d',3);e=F(x.get('eta','1/2'))
            y={k:v for k,v in x.items() if k!='rows'}
            y['deltas']=[[bits(z)-bits(float(f)) for z,f in zip(row[1:],prediction(d,e,parse(row[0])))] for row in x['rows']]
            if group=='focus_replays':y['keys']=[row[0] for row in x['rows']]
            rows.append(y)
        compact[group]=rows
    return compact
def restore(compact):
    exact=[]
    for d,e in product(range(2,6),ETAS):
        rows=[]
        for w in words(5):
            z,a=prediction(d,e,w)
            fs=[str(1-e+d*e*(t*a+(1-t)*(1-a)/(d-1))) for t in TS]
            rows.append([key(w),str(z),str(a),*fs])
        exact.append({'d':d,'eta':str(e),'rows':rows})
    result={'summary':compact['summary'],'exact':exact}
    for group in ('stock','focus_replays'):
        rows=[]
        for x in compact[group]:
            d=x.get('d',3);e=F(x.get('eta','1/2'))
            y={k:v for k,v in x.items() if k not in ('deltas','keys')}
            keys=x.get('keys',[key(w) for w in words(3)])
            assert len(keys)==len(x['deltas'])
            y['rows']=[[k,*[num(bits(float(f))+delta) for f,delta in zip(prediction(d,e,parse(k)),deltas)]] for k,deltas in zip(keys,x['deltas'])]
            rows.append(y)
        result[group]=rows
    return (json.dumps(result,sort_keys=True,separators=(',',':'))+'\n').encode()
if __name__=='__main__':
    import sys
    if '--encode' in sys.argv:
        original=json.loads((ROOT/'result.json').read_text());c=encode(original)
        (ROOT/'result_compact.json').write_text(json.dumps(c,sort_keys=True,separators=(',',':'))+'\n')
    else:c=json.loads((ROOT/'result_compact.json').read_text())
    restored=restore(c);assert hashlib.sha256(restored).hexdigest()=='2be6e821cdf6cffff6b9629de4ed849a62e9f228583b5a7a04ec2a234e479212'
    out=ROOT/'restored_result.json';out.write_bytes(restored)
    if (ROOT/'result.json').exists():assert restored==(ROOT/'result.json').read_bytes()
    print('PASS: lossless reconstruction, '+str(len(restored))+' bytes, SHA256 '+hashlib.sha256(restored).hexdigest())
