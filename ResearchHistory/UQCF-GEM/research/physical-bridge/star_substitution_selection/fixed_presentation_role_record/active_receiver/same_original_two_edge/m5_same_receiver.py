"""Exact replay of two prepared fixed-receiver noncyclic M5 inputs."""
import itertools,json,subprocess,sys
from pathlib import Path
d=Path(sys.argv[1]).resolve()
for fn,sha in {'model.py':'a4a6407990c36084ab3b6e8e7da9022a4f9d63a8',
               'mechanisms.py':'ab3541cba29d5e1ebd4fe6c56128daf020c1a81f',
               'verifier.py':'e19999dfd46cd134d8191a59da7b8bf2cdb74b43'}.items():
    assert subprocess.check_output(['git','hash-object',str(d/fn)],text=True).strip()==sha
sys.path.insert(0,str(d))
from mechanisms import modules,group_parts,group_core
from verifier import item,verify_record
A={0,1,2}
out=[]
starts=[]
ends=[]
for sizes in ([3,5,4],[3,4,5]):
    groups=group_parts(sizes); rows=group_core(groups,3,False)
    c=item('M5','balance',12,[3]*len(rows),6,rows,{},form='module',h=3,sizes=sizes,extras='P',d=0)
    r=modules(c); assert not verify_record(c,r),verify_record(c,r)
    ev,=r['facts']['balancing']; B=groups[ev['source']]; u=ev['label']
    starts.append(groups);ends.append(r['path'][-1])
    t=ev['end']
    assert t==39 and ev['start']==0 and ev['destination']==0
    assert [e for e in r['path'][0] if A.intersection(e)]==[[0,1,2]]
    assert all(w[0]==[0,1,2] for w in r['path'][:t+1])
    star=[list(x) for x in (sorted({*p,u}) for p in itertools.combinations(sorted(A),2))]
    got=[(j,e) for j,e in enumerate(r['path'][t]) if len(e)==3 and len(set(e)&A)==2]
    assert [e for j,e in got]==star and all(j in ev['slots'] and set(r['path'][0][j])<=B for j,e in got)
    old_word=[list(x) for x,_ in itertools.groupby(w[0] for w in r['path'])]
    out.append({'sizes':sizes,'mover':u,'source':ev['source'],'new_rows':got,
                'relocation_end':t,'slot0_word':old_word,'whole_path_edits':len(r['path'])-1})
assert starts[0][0]==starts[1][0] and starts[0][1]-starts[1][1]==starts[1][2]-starts[0][2]=={7}
assert starts[1][1]<=starts[0][1] and starts[0][2]<=starts[1][2]
assert (out[0]['source'],out[0]['mover'],out[1]['source'],out[1]['mover'])==(1,3,2,7)
assert all(a['slot0_word']==[[0,1,2]] for a in out)
assert ends[0]==ends[1]
print(json.dumps({'arms':out,'same_complete_return':True},sort_keys=True))
