"""Run causal, zero-original, traversal and genuine re-presentation controls."""
from hashlib import sha256
from itertools import permutations
import json
from assay import Experiment, edit, packets, validate_prefix, verifier

L=()
B=(L,L)
T=(L,L,L)
Q=(L,L,L,L)
compact_tree=((B,L,L,B),T)
reentry_tree=(((B,L),L,L,L),T)
natural_tree=((Q,L,L,L),T)


def encode(state,mapping):
    return [sum(1<<dest for v,dest in mapping.items() if mask>>v&1) for mask in state]


def custody(owners):
    return {k:sorted(v) for k,v in owners.items() if v}


def measure(tree,start,target,reverse=False):
    # The first subtree has nine sites and the ternary subtree has four.
    ch,par,_=verifier.topology(tree)
    reverse_map={v:i for i,v in enumerate([0,10,11,12,13]+list(range(1,10)))} if reverse else {v:v for v in ch}
    inverse={i:v for v,i in reverse_map.items()}
    actual_tree=tree[::-1] if reverse else tree
    encoded=encode(start,reverse_map)
    q=verifier.profile_check(actual_tree,len(start),encoded)
    x,v=target
    removed=[row ^ (1<<v) if j==x else row for j,row in enumerate(start)]
    # Two preparations on exactly the same original table. The comparison loses
    # and regains x before the call and therefore returns a zero-original holding.
    assert start[x]>>v&1 and verifier.profile_check(tree,len(start),removed)==verifier.profile_check(tree,len(start),start)
    data={}
    returned=[]
    for mode,prep in [('positive',[start]),('reacquired',[start,removed,start])]:
        for skip in (False,True):
            exp=Experiment((x,reverse_map[v]) if skip else None)
            path=exp.run(actual_tree,encoded,q,calibrate=not skip)
            peak=validate_prefix(actual_tree,q,path)
            if not exp.error:
                canonical=verifier.model(actual_tree,q,len(start))[2]
                assert verifier.path_check(actual_tree,len(start),q,path,encoded,canonical)==peak
            physical_path=[encode(row,inverse) for row in path]
            assert physical_path[0]==start
            _,initial=packets(prep,par)
            transfers,end=packets(prep[:-1]+physical_path,par)
            offset=len(prep)-1
            cuts=[(k-offset,ids) for k,(j,s,ids) in transfers.items() if k>offset and j==x and s==v]
            reads=[(j,b) for j,s,b in exp.expansion_reads if inverse[s]==v]
            writes=[j for j,s in exp.expansion_writes if inverse[s]==v]
            item=dict(source_grade_at_entry=len(initial[x,v]),receiving_label0_grade_at_entry=len(initial[0,v]),
                      blocked=bool(exp.blocked),error=exp.error,primitive_edits=len(path)-1,peak=peak,
                      original_first_anchor_prefix=exp.anchor, signed_edits=[edit(a,b) for a,b in zip(physical_path,physical_path[1:])],
                      root_guard=[(j,inverse[s],u,w) for j,s,u,w in exp.guards],
                      source_originals_at_focal_cuts=cuts,
                      clearances=[(inverse[c],j,y,[inverse[t] for t in sites]) for c,j,y,sites in exp.clearances],
                      local_expansion_reads=reads, local_expansion_writes=writes,endpoint=physical_path[-1])
            key=mode+'_'+('withheld' if skip else 'executed')
            data[key]=item
            if exp.error is None:
                returned.append(custody(end))
            assert bool(exp.blocked)==skip
            if mode=='reacquired':
                other=data['positive_'+('withheld' if skip else 'executed')]
                comparison_fields=set(item)-{'source_grade_at_entry','source_originals_at_focal_cuts'}
                assert all(other[key]==item[key] for key in comparison_fields)
    assert returned and all(r==returned[0] for r in returned)
    assert data['positive_executed']['source_grade_at_entry']==1
    assert data['reacquired_executed']['source_grade_at_entry']==0
    return data


def main_controls():
    # The two source tables are published verbatim; only the specified emitter
    # is ablated. The zero-original controls use the same initial labeled atoms.
    strict=[8127,9423|9671]
    flexible=[7555,9823,1135]
    results={}
    for reverse in (False,True):
        strict_runs=measure(compact_tree,strict,(1,3),reverse)
        flex_runs=measure(reentry_tree,flexible,(2,6),reverse)
        for mode in ('positive','reacquired'):
            allowed=strict_runs[mode+'_executed']
            missed=strict_runs[mode+'_withheld']
            assert allowed['error'] is None and missed['error']=='proper union not compact'
            assert (1,2,[0],1) in allowed['root_guard'] and (1,2,[0,1],1) in missed['root_guard']
            assert missed['original_first_anchor_prefix']==(0 if reverse else None)
            assert allowed['original_first_anchor_prefix']==(0 if reverse else 16)
            allowed=flex_runs[mode+'_executed']
            missed=flex_runs[mode+'_withheld']
            assert not allowed['error'] and not missed['error'] and allowed['endpoint']==missed['endpoint']
            assert allowed['clearances']==[(2,2,0,[3,5])] and missed['clearances']==[(2,2,0,[3,5,6])]
            assert allowed['root_guard']==missed['root_guard']
            assert (0,False) in allowed['local_expansion_reads'] and (0,True) in missed['local_expansion_reads']
            assert allowed['local_expansion_writes']==[0] and missed['local_expansion_writes']==[]
            assert allowed['original_first_anchor_prefix']==missed['original_first_anchor_prefix']==(0 if reverse else 26)
        def compact(runs):
            arm_data={}
            for treatment in ('executed','withheld'):
                normal=dict(runs['positive_'+treatment])
                reacquired=runs['reacquired_'+treatment]
                moves=normal.pop('signed_edits')
                normal['signed_edit_sequence_sha256']=sha256(json.dumps(moves,separators=(',',':')).encode()).hexdigest()
                normal['positive_initial_grade']=normal.pop('source_grade_at_entry')
                normal['positive_cuts']=normal.pop('source_originals_at_focal_cuts')
                normal['reacquired_initial_grade']=reacquired['source_grade_at_entry']
                normal['reacquired_cuts']=reacquired['source_originals_at_focal_cuts']
                normal['both_preparations_same_native_trace']=True
                arm_data[treatment]=normal
            return arm_data
        results['ternary_first' if reverse else 'source_first']={
            'compactness':compact(strict_runs),'reentry':compact(flex_runs)}
    return results


def natural_control():
    # Both arms execute the unmodified worker. Exchange positions of physical
    # leaves 3 and 6 inside the first four-leaf child, keeping the input physical.
    start=[7555,9791,1095]
    tree=natural_tree
    ch,par,_=verifier.topology(tree)
    rows=[]
    for swap in (False,True):
        mapping={v:v for v in ch}
        if swap:
            mapping[3],mapping[6]=6,3
        entry=encode(start,mapping)
        q=verifier.profile_check(tree,len(start),entry)
        e=Experiment()
        path=e.run(tree,entry,q,calibrate=True)
        assert e.error is None
        peak=verifier.path_check(tree,len(start),q,path,entry,verifier.model(tree,q,len(start))[2])
        phys=[encode(t,mapping) for t in path]
        assert phys[0]==start
        events=[(n,edit(a,b)) for n,(a,b) in enumerate(zip(phys,phys[1:]),1)]
        tx,_=packets(phys,par)
        chain=[(n,s,list(ids)) for n,(j,s,ids) in tx.items() if j==2 and 6 in ids]
        clearance=[(mapping[c],x,y,[mapping[v] for v in sites]) for c,x,y,sites in e.clearances]
        two_reads=[present for j,v,present in e.four_row_reads if j==0 and mapping[v]==6]
        assert two_reads==([True] if not swap else [False])
        rows.append(dict(local_label0_membership_on_reentry=two_reads,swapped=swap,initial=start,end=phys[-1],q=q,peak=peak,anchor_prefix=e.anchor,
                         focal_events=[a for a in events if a[1][1]==6],source_chain=chain,clearance=clearance))
    assert rows[0]['clearance']==[(2,2,0,[6])] and rows[1]['clearance']==[(2,2,0,[3])]
    assert [r['anchor_prefix'] for r in rows]==[33,33]
    assert rows[0]['source_chain'][1:]==rows[1]['source_chain'][1:]
    return rows


def initially_absent():
    tree=reentry_tree
    start=[7555,9823,1135 ^ (1<<6)]
    q=verifier.profile_check(tree,3,start)
    e=Experiment()
    path=e.run(tree,start,q,calibrate=True)
    assert not e.error
    verifier.path_check(tree,3,q,path,start,verifier.model(tree,q,3)[2])
    _,par,_=verifier.topology(tree)
    tx,_=packets(path,par)
    events=[(n,edit(a,b)) for n,(a,b) in enumerate(zip(path,path[1:]),1)]
    early=[(n,gain) for n,(j,v,gain) in events if j==2 and v==6]
    assert [gain for n,gain in early]==[True,False]
    assert tx[early[1][0]][2]==() and (0,6,False) in e.expansion_reads and (0,6) in e.expansion_writes
    return dict(initial=start,early_gain_and_loss=early,originals_moved_at_loss=0,
                receiver_expansion_writes=[j for j,v in e.expansion_writes if v==6],
                clearance=e.clearances,anchor_prefix=e.anchor)


def palettes():
    start=[7555,9823,1135]
    result=[]
    for order in permutations(range(3)):
        encoded=[start[j] for j in order]
        q=verifier.profile_check(reentry_tree,3,encoded)
        e=Experiment()
        path=e.run(reentry_tree,encoded,q,calibrate=True)
        verifier.path_check(reentry_tree,3,q,path,encoded,verifier.model(reentry_tree,q,3)[2])
        phys=[[t[order.index(j)] for j in range(3)] for t in path]
        edits=[edit(a,b) for a,b in zip(phys,phys[1:])]
        focal=next(z for z in edits if z[1]==6 and not z[2])
        result.append(dict(palette=order,first_edit=edits[0],first_focal_loss=focal,
                   clearances=[(c,order[x],order[y],sites) for c,x,y,sites in e.clearances]))
    return result


if __name__=='__main__':
    print(json.dumps(dict(controls=main_controls(),natural=natural_control(),initially_absent=initially_absent(),palettes=palettes()),
                     indent=2,sort_keys=True))
