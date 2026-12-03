"""Live stock vacancy guard interventions, and a separate one-read role-slot control."""
import json
from collections import Counter
from pathlib import Path
import sys
from pinned import certificate, producer, verifier, move, initial_owners, transfer, typed_step
from selector import positive, legal_losses
from slot import chain, physical, run


def guard_restore(case, hit):
    spec=case['spec']
    records=run(case)
    h,root,source,destination,_=hit['later_guard']
    ordinal,= [i for i,r in enumerate(records) if (r['start'],r['root'],r['src'],r['dst'])==(h,root,source,destination)]
    calls=0
    native=producer.replace_role
    fired=False
    def wrapper(current,nodes,child,x,y,path):
        nonlocal calls,fired
        call=calls
        calls+=1
        if call==ordinal:
            frames=chain(sys._getframe())
            assert physical(frames,y,child)==(hit['label'],root)
            local,=[v for v in producer.vertices(nodes,child) if physical(frames,y,v)[1]==hit['site']]
            assert not current[y] >> local & 1
            current[y] |= 1 << local
            fired=True
        return native(current,nodes,child,x,y,path)
    producer.replace_role=wrapper
    try:
        try:
            producer.normalize(case['start'],verifier.SHAPES[spec['tree']],spec['k'],spec['q'])
        except producer.ConstructionFailure as exc:
            assert fired and str(exc.original)=='role destination occupied'
            return str(exc.original)
        raise AssertionError('the original guard accepted a present destination')
    finally:
        producer.replace_role=native


def slot_read(case,stale):
    armed=False
    saved=None
    fired=False
    capture=[]
    snap={}
    def trace(f,event,arg):
        nonlocal armed,saved,fired
        if f.f_code.co_filename!=producer.__file__:
            return None
        loc=f.f_locals
        if not armed and event=='line' and f.f_code is producer._normalize.__code__ and f.f_lineno==148:
            frames=chain(f)
            if physical(frames,0,0)[1]==1 and loc['i']==1:
                flat=loc['flat']
                phys=[physical(frames,j,0)[0] for j in flat]
                assert phys[0]==0 and phys[1]==2 and physical(frames,loc['y'],0)[0]==1
                armed=True
                snap.update(physical_flat=phys,physical_target=1)
                if stale:
                    saved=(flat,flat[0])
                    flat[0]=loc['y']
        if armed and event=='call':
            name=f.f_code.co_name
            if not fired and name in ('replace','swap'):
                if saved:
                    flat,original=saved
                    flat[0]=original
                    saved=None
                fired=True
                snap['chosen_branch']=name
            if f.f_code is producer.replace_role.__code__ and len(capture)<3:
                frames=chain(f)
                x,root=physical(frames,loc['x'],loc['child'])
                y,_=physical(frames,loc['y'],loc['child'])
                capture.append((root,x,y))
        return trace
    prev=sys.gettrace()
    spec=case['spec'];tree=verifier.SHAPES[spec['tree']]
    err=None
    try:
        sys.settrace(trace)
        try:
            path=producer.normalize(case['start'],tree,spec['k'],spec['q'])
        except producer.ConstructionFailure as exc:
            path=exc.path
            err=str(exc.original)
    finally:
        sys.settrace(prev)
    assert armed and fired and saved is None and path[:15]==case['path'][:15]
    snap.update(next_helpers=capture,first_write=move(path[14],path[15]) if len(path)>15 else None,
                error=err,edit_count=len(path)-1,same_terminal_table=path[-1]==case['path'][-1])
    try:
        snap['verified_peaks']=verifier.path_check(tree,spec['k'],spec['q'],path,case['start'],case['path'][-1])
    except verifier.InterfaceNotPreserved as exc:
        snap['path_rejection']=str(exc)
    if not stale:assert path==case['path']
    return snap


def main():
    hits=json.loads(Path(__file__).with_name('forks.json').read_text())['guard_witnesses']
    cases=certificate()['cases']
    counts=Counter()
    case_ids=set()
    for h in hits:
        c=cases[h['case']]
        assert guard_restore(c,h)=='role destination occupied'
        counts['live_guard_rejections']+=1
        counts['immediately_next_guard']+=h['later_guard'][0]==h['loss_index']+1
        case_ids.add(h['case'])
    counts['cases']=len(case_ids)
    c=cases[2014]
    q=c['spec']['q']
    tree=verifier.SHAPES[c['spec']['tree']]
    ch,par,_=verifier.cached_topology(tree)
    own=initial_owners(c['start'])
    for a,b in zip(c['path'][:13],c['path'][1:14]):
        transfer(own,*move(a,b),par)
    a,b=c['path'][13:15]
    admissible=legal_losses(tree,tuple(q),tuple(a))
    unique=positive(admissible,own)
    assert unique==[(1,2)]
    # The root of the receiving parent's local carrier is physical vertex 1.
    addresses={0:()}
    for p,kids in ch.items():
        for idx,v in enumerate(kids):addresses[v]=addresses[p]+(idx,)
    from pinned import Carrier,Pruning
    def carrier(table):
        return Carrier('case-2014-label1',tuple(addresses[v] for v in ch if table[1]>>v&1))
    fine,coarse=carrier(a),carrier(b)
    by_site=Counter(v for (j,_),v in own.items() if j==1)
    vals=tuple(by_site[v] for v in ch if a[1] >> v & 1)
    result=Pruning(fine,coarse).aggregate(vals)
    focal=dict(case=2014,admissible=admissible,unique_positive=unique,source_units=by_site[2],
               parent_before=by_site[1],parent_after=int(result[coarse.keys.index(addresses[1])]),
               ordinary=slot_read(c,False),stale_membership_read=slot_read(c,True))
    return dict(counts=counts,focal=focal)


if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True,indent=2))
