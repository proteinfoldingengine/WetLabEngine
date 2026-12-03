"""Trace primitive losses to original callers, mapping recursive coordinates back to the root."""
import json
import sys
from campaign import BASE,CERT,anchor_frame,checked,original

def trace(mod,case,idx):
    spec=case['spec']
    tree=mod.TREES[spec['tree']]
    anchor=anchor_frame(mod,case)
    hits=[]
    def observe(frame,event,arg):
        if event!='call' or frame.f_code.co_name not in ('change','replace_role'):
            return
        local=frame.f_locals
        primitive=frame.f_code.co_name
        if primitive=='change':
            if local['add']:
                return
            losses=[(1,local['c'],local['j'])]
        else:
            sites=[v for v in mod.vertices(local['nodes'],local['child']) if local['current'][local['x']]>>v&1]
            losses=[(len(sites)+i,v,local['x']) for i,v in enumerate(reversed(sites),1)]
        cursor=frame
        levels=[]
        paths={}
        calls=[]
        decisions={}
        while cursor and cursor.f_code.co_filename==mod.__file__:
            s=cursor.f_locals
            calls.append([cursor.f_code.co_name,cursor.f_lineno])
            name=cursor.f_code.co_name
            if name=='swap':
                decisions['indices']=[s['i'],s['j']]
            if name=='replace_role':
                decisions['replacement']=[s['child'],s['x'],s['y']]
            if name=='_normalize' and 'flat' in s and 'flat' not in decisions:
                decisions.update(flat=s['flat'][:],owners=s['owner'][:],palette=s['P'][:])
            if 'path' in s:
                paths[id(s['path'])]=s['path']
            if cursor.f_code is mod._normalize.__code__:
                levels.append(s)
            cursor=cursor.f_back
        ends=sum(len(path)-1 for path in paths.values())
        for offset,v,z in losses:
            for s in levels[1:]:
                v,z=s['vs'][v],s['labels'][z]
            step=ends+offset
            if step<=anchor:
                before,after=case['path'][step-1:step+1]
                assert before[z]^after[z]==1<<v and before[z]>after[z]
                hits.append(dict(step=step,site=v,role=z,primitive=primitive,calls=calls,decisions=decisions))
    prior=sys.getprofile()
    try:
        sys.setprofile(observe)
        path=mod.normalize(case['start'],tree,spec['k'],spec['q'])
    finally:
        sys.setprofile(prior)
    assert path==case['path']
    expected=[i for i,(a,b) in enumerate(zip(path,path[1:]),1) if i<=anchor and any(x>y for x,y in zip(a,b))]
    assert [h['step'] for h in hits]==expected
    return dict(index=idx,first_read=anchor,losses=hits)

if __name__=='__main__':
    mod=original('v1652_trace',BASE/'producer.py','90108c926299ca7cb66dca6acc4530bafcdb4a7e')
    cases=checked(BASE/CERT,'374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9')['cases']
    print(json.dumps([trace(mod,cases[i],i) for i in (4599,4521)],indent=2))
