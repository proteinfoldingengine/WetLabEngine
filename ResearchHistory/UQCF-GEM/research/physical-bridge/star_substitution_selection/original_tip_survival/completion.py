"""Construct surviving compact endpoints directly from the surviving original tip roles."""
from itertools import product
import json
from pathlib import Path
import sys
from preanchor import HERE, G, H, K, NODES, TREE, columns, edges, ledger, profile, source, stock, table, verifier
sys.path.insert(0,str(HERE.parent/'peer_source'))
from workers import panel as worker_paths


def completions(history):
    start=list(history[-1])
    q=profile(tuple(history[0]))
    _,_,width=stock.data(TREE,list(q))
    tips=[v for v,cs in enumerate(NODES) if not cs]
    choices=[[z for z in range(K) if all(m[z]>>v&1 for m in history)] for v in tips]
    good=[]
    for assignment in product(*choices):
        rows=[set() for cs in NODES]
        for v,z in zip(tips,assignment):
            rows[v]={z}
        for v in reversed(range(1,len(rows))):
            if NODES[v]:
                rows[v]=set.union(*(rows[c] for c in NODES[v]))
        rows[0]=set(range(K))
        if any(len(s)!=width[v] for v,s in enumerate(rows)):
            continue
        end=columns(rows,K)
        if profile(tuple(end))!=q:
            continue
        assert all(b & ~a == 0 for a,b in zip(start,end))
        good.append(end)
    return good


def change(path,v,z,sign):
    state=path[-1].copy()
    assert bool(state[z]>>v&1)==(sign=='-')
    state[z]^=1<<v
    assert profile(tuple(state))==profile(tuple(path[0]))
    path.append(state)


def study(archive):
    start=source(True)
    a,b=NODES[H]
    direct=[start]
    change(direct,b,5,'-')
    change(direct,H,5,'-')
    assert completions([start]) == [direct[-1]]
    signed=[start]
    change(signed,a,5,'+')
    change(signed,a,5,'-')
    change(signed,b,5,'-')
    change(signed,H,5,'-')
    alternative=[start]
    for v,z,s in [(a,5,'+'),(a,3,'-'),(b,3,'-'),(H,3,'-')]:
        change(alternative,v,z,s)
    assert completions(signed)==[signed[-1]] and not completions(alternative)
    _,_,width=stock.data(TREE,list(profile(tuple(start))))
    assert all(len(row)==width[v] for v,row in enumerate(table(alternative[-1],len(NODES))))
    out=[]
    for word in (direct,signed,alternative):
        events=ledger([table(m,len(NODES)) for m in word],NODES)
        out.append(dict(physical=[e[:3] for e in events],positive=[e for e in events if e[3]],
                        viable_endpoints=len(completions(word))))
    assert out[0]['positive']==out[1]['positive']
    # The only original units not pinned by the terminal singleton tips are precisely these two.
    rows=table(direct[-1],len(NODES))
    tips=[v for v,cs in enumerate(NODES) if not cs]
    pinned={(u,z) for v in tips for z in rows[v] for u in range(len(NODES)) if v in stock.vertices(NODES,u)}
    unpinned={(v,z) for v,r in enumerate(table(start,len(NODES))) for z in r if (v,z) not in pinned}
    assert unpinned=={(H,5),(b,5)}
    isolated=direct.copy()
    gtip=NODES[G][0]
    for v,z,sign in [(G,5,'+'),(gtip,5,'+'),(gtip,3,'-'),(G,3,'-')]:
        change(isolated,v,z,sign)
    final=table(isolated[-1],len(NODES))
    blind=[v for v in tips if not any(all(st[z]>>v&1 for st in isolated) for z in final[v])]
    assert blind==[gtip] and all(len(row)==width[v] for v,row in enumerate(final))
    vr=NODES[0][-1]
    gr,hr,lr=NODES[vr]
    assert final[gr]==final[lr] and set(final[hr]).isdisjoint(final[gr])
    tradeoff=dict(total_tips=len(tips),blind_tips=blind,physical=edges(isolated),
                  original_transfers=[e for e in ledger([table(st,len(NODES)) for st in isolated],NODES) if e[3]])
    # Undo and repeat the role replacement after the two affected originals left G.
    forward=edges(isolated)[2:]
    reverse=[(v,z,'-' if sign=='+' else '+') for v,z,sign in reversed(forward)]
    cycling=isolated.copy()
    checkpoints=[]
    for word,target in [(reverse,direct[-1]),(forward,isolated[-1])]*3:
        for v,z,sign in word:
            change(cycling,v,z,sign)
        assert cycling[-1]==target
        checkpoints.append(len(cycling)-1)
    cycle_events=ledger([table(st,len(NODES)) for st in cycling],NODES)[len(isolated)-1:]
    assert len(cycle_events)==24 and not any(e[3] for e in cycle_events)
    tradeoff.update(cycle_checkpoints=checkpoints,subsequent_zero_payload_edits=len(cycle_events))
    comparison=[]
    for case in worker_paths(archive):
        records=[]
        for name in ('star','recursive'):
            p=case[name]
            ev=ledger([table(m,3) for m in p],stock.layout(((),())))
            positive=[e for e in ev if e[3]]
            survivor=[sorted(z for z in range(2) if all(m[z]>>v&1 for m in p)) for v in (1,2)]
            records.append(dict(first_positive=positive[0],positive=positive,final_tip_originals=survivor))
        equal=records[0]['positive']==records[1]['positive']
        assert equal==(case['common_role']==0)
        if not equal:
            assert records[0]['final_tip_originals']!=records[1]['final_tip_originals']
            assert records[0]['first_positive'][1]!=records[1]['first_positive'][1]
        comparison.append(dict(common_role=case['common_role'],double_tip=case['double_tip'],
                               star_recursive=records))
    return dict(enriched=out,isolated_H_with_one_blind_tip=tradeoff,unpinned_originals=sorted(unpinned),isolated_workers=comparison)


if __name__=='__main__':
    cert=(Path(sys.argv[2]) if len(sys.argv)>2 else Path(sys.argv[1])/'ResearchHistory/UQCF-GEM/demos/v16.43-star-fiber-classification/evidence/science/scientific/CERTIFICATE.json.gz')
    print(json.dumps(study(cert),indent=2,sort_keys=True))
