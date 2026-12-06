"""Original M2 element calls with one live vacancy and a matched target."""
from pathlib import Path
from itertools import permutations
import json, subprocess,sys
d=Path(sys.argv[1]).resolve()
expected={'model.py':'a4a6407990c36084ab3b6e8e7da9022a4f9d63a8',
          'mechanisms.py':'ab3541cba29d5e1ebd4fe6c56128daf020c1a81f',
          'verifier.py':'e19999dfd46cd134d8191a59da7b8bf2cdb74b43'}
for n,oid in expected.items():
    assert subprocess.check_output(['git','hash-object',str(d/n)],text=True).strip()==oid
sys.path.insert(0,str(d))
from mechanisms import element
from verifier import item,verify_record

def run(order,phi):
    initial=[[[1],[0,2],[3]],[[1],[0],[2,3]]]
    targets=[[0],[1,2],[3]]
    widths=[1,2,2]
    enc=lambda rows:[sorted(phi[x] for x in rows[j]) for j in order]
    unrename={x:i for i,x in enumerate(phi)}
    reports=[]
    for arm,raw in enumerate(initial):
        caps=[widths[j] for j in order]
        c=item('M2','element',4,[0]*3,None,enc(raw),dict(target=enc(targets)),
                   capacities=caps,representation='blocks')
        r=element(c);P=r['path'];events=r['events']
        assert not (errors:=verify_record(c,r)),errors
        assert P[0]==enc(raw) and P[-1]==enc(targets)
        assert P[0][order.index(0)]==[phi[1]]
        vacancies=lambda f:[order[i] for i in range(3) if len(P[f][i])<caps[i]]
        assert vacancies(0)==[2-arm]
        labels=lambda f: [sum(x in row for row in P[f]) for x in range(4)]
        assert len(P)==2*len(events)+1
        assert all(labels(f)==[1]*4 for f in range(0,len(P),2))
        assert all(sum(labels(f))==5 and sorted(labels(f))==[1,1,1,2] for f in range(1,len(P),2))
        assert all(len(vacancies(f))==1 for f in range(0,len(P),2))
        translated=[]
        for e in events:
            assert e['end']==e['start']+2
            if e['kind']=='element_buffer':
                assert vacancies(e['start'])==[order[e['target']]]
            translated.append((e['kind'],unrename[e['label']],order[e['source']],order[e['target']]))
        if phi[0]<min(phi[1],phi[2]):
            want0=[('element_buffer',1,0,2),('element_transfer',0,1,0),('element_transfer',1,2,1)]
            want1=[('element_buffer',1,0,1),('element_transfer',0,1,0),('element_transfer',2,2,1)]
            assert translated==(want0,want1)[arm]
            # A later inherited consumer really reads the symbol from its generated
            # owner, rather than logging an inferred transfer or using a new label.
            if arm==0:
                assert [order[i] for i,v in enumerate(P[4]) if phi[1] in v]==[2]
                assert phi[1] in P[5][order.index(1)] and phi[1] not in P[6][order.index(2)]
        reports.append(dict(reordered_slots=order,encoded_labels=phi,complete_verifier=True,
                            vacancy=vacancies(0),events=translated,initial=P[0],terminal=P[-1]))
    return reports

fixed=[];order_labels=[];adverse=None
for s in permutations(range(3)):fixed+=run(s,tuple(range(4)))
for phi in permutations(range(4)):
    paths=run(tuple(range(3)),phi)
    if phi[0]<min(phi[1],phi[2]):order_labels+=paths
    if phi==(2,1,0,3):adverse=paths
assert len(fixed)==12 and len(order_labels)==16
assert adverse[1]['events'][0]==('element_transfer',2,2,1)
print(json.dumps(dict(stock_row_permutation_runs=fixed,ordered_label_renaming_runs=len(order_labels),
    all_label_renaming_runs=48,numeric_priority_counterexample=adverse),sort_keys=True))
