"""Locate the two actual instruction sites before the first anchor of indexed case 4631."""
from hashlib import sha256
from importlib.util import module_from_spec,spec_from_file_location
import json
from pathlib import Path
import sys
from archive import BASE, CERT, checked, moves
from preanchor import ledger, table

def test():
    file=BASE/'producer.py'
    modspec=spec_from_file_location('old_ternary',file)
    mod=module_from_spec(modspec)
    modspec.loader.exec_module(mod)
    r=checked(BASE/CERT,'374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9')['cases'][4631]
    args=r['spec']
    t=mod.TREES[args['tree']]
    nodes=mod.layout(t)
    records=[]
    def watch(f,event,fun):
        if event!='c_return' or getattr(fun,'__name__','')!='append':
            return
        if f.f_code.co_filename!=str(file) or f.f_code.co_name not in ('change','replace_role'):
            return
        a=f.f_locals
        if fun.__self__ is not a['path']:
            return
        prev,now=a['path'][-2:]
        z,=[j for j in range(len(prev)) if prev[j]!=now[j]]
        delta=prev[z]^now[z]
        v=delta.bit_length()-1
        sign='+' if now[z]&delta else '-'
        stack=[]
        charts=[]
        while f:
            if f.f_code.co_filename==str(file):
                stack.append((f.f_code.co_name,f.f_lineno))
                if f.f_code is mod._normalize.__code__:
                    charts.append(f.f_locals)
            f=f.f_back
        for parent in charts[1:]:
            v=parent['vs'][v]
            z=parent['labels'][z]
        records.append(dict(edit=(v,z,sign),stack=stack))
    old=sys.getprofile()
    try:
        sys.setprofile(watch)
        path=mod.normalize(r['start'],t,args['k'],args['q'])
    finally:
        sys.setprofile(old)
    hist=ledger([table(s,len(nodes)) for s in path],nodes)
    assert path==r['path'] and [r['edit'] for r in records]==[e[:3] for e in hist]
    assert path[13]==path[15] and hist[13][3]==(9,10) and hist[16][3]==(11,)
    return dict(index=4631,producer_sha256=sha256(file.read_bytes()).hexdigest(),
                before_first_anchor=23,common_frames=[13,15],
                actions=[dict(step=i+1,**records[i],origins=hist[i][3]) for i in range(12,17)])

if __name__=='__main__':
    print(json.dumps(test(),indent=2,sort_keys=True))
