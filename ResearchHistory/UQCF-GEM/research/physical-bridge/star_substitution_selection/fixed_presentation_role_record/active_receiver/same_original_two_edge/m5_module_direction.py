"""Archive M5: does a write orient a module-to-module relation with no input cycle?"""
import hashlib, json, sys, subprocess
from pathlib import Path
from itertools import combinations
f=Path(sys.argv[1]).resolve()
for k,v in {'mechanisms.py':'ab3541cba29d5e1ebd4fe6c56128daf020c1a81f','model.py':'a4a6407990c36084ab3b6e8e7da9022a4f9d63a8','verifier.py':'e19999dfd46cd134d8191a59da7b8bf2cdb74b43'}.items():
    assert subprocess.check_output(['git','hash-object',str(f/k)],text=True).strip()==v
sys.path.insert(0,str(f))
from mechanisms import modules,group_parts,group_core,balance_route
from verifier import independent_m5,verify_record

def mixed(rows,src,dst):
    return {frozenset(e) for e in rows if len(e)==3 and
            len(set(e)&src)==1 and len(set(e)&dst)==2}

def obs(rows,groups,leg,start,end,records):
    A,B=sorted(groups,key=len)
    assert not mixed(leg[start],B,A) and not mixed(leg[start],A,B)
    hit=mixed(leg[end],B,A)
    assert len(hit)==3 and not mixed(leg[end],A,B)
    original_labels=set().union(*(e&B for e in hit))
    assert len(original_labels)==1
    u=original_labels.pop()
    assert hit=={frozenset((u,*pair)) for pair in combinations(A,2)}
    assert not any(len(e)==3 and u in e and set(e)<=B for e in leg[end])
    assert records[0]['label']==u
    return {'mover':u,'star':[sorted(x) for x in sorted(hit,key=lambda e:tuple(sorted(e)))],
            'direction_indices':[records[0]['source'],records[0]['destination']],
            'start':start,'end':end}

fixtures=list(independent_m5(None))
out={}
for sizes in ([3,5],[5,3],[4,4]):
    cand=next(c for c in fixtures if c['identity'][1]['kind']=='balance' and
            c['identity'][1]['form']=='module' and c['identity'][1]['h']==3 and
            c['identity'][1]['sizes']==sizes and c['identity'][1].get('d')==0)
    rec=modules(cand); assert not verify_record(cand,rec),verify_record(cand,rec)
    records=rec['facts']['balancing']; groups=group_parts(sizes)
    if sizes==[4,4]:
        assert records==[]
        out[str(sizes)]={'balancing_steps':0}
    else:
        assert len(records)==1
        r=records[0]
        out[str(sizes)]=obs(cand['identity'][2],groups,rec['path'],r['start'],r['end'],records)
        _,p,base,_=cand['identity']
        assert group_core(groups,3,False)==list(map(frozenset,base))
        for ordered in (base[::-1],base[::2]+base[1::2]):
            leg, rr=balance_route(ordered,p)
            b=obs(ordered,groups,leg,rr[0]['start'],rr[0]['end'],rr)
            assert b['star']==out[str(sizes)]['star']
print(json.dumps(out,sort_keys=True))
