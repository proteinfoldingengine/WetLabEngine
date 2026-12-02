"""Positive two-edge transfer, its ordering control, and an archived timing control."""
from hashlib import sha1
import importlib.util
import json
from pathlib import Path
import sys
from worker import SOURCE, archive, edit, observe, packets, verifier, worker

L = ()
B = (L,L)
T = (L,L,L)
N = (B,L,L,B)


def recode(state, locations):
    return [sum(1<<dest for old,dest in locations.items() if mask>>old&1) for mask in state]


def anchor_run(tree, start):
    q = verifier.profile_check(tree,len(start),start)
    observations = {}
    old_profile = sys.getprofile()
    def hook(frame,event,_):
        if frame.f_code.co_filename != worker.__file__ or frame.f_code.co_name != 'support' or event!='call':
            return
        local = frame.f_back.f_locals
        if not local.get('middle') or 'first_anchor_prefix' in observations:
            return
        cursor = frame.f_back
        outer = cursor
        while cursor:
            if cursor.f_code is worker._normalize.__code__:
                outer = cursor
            cursor=cursor.f_back
        # In these two presentations the ternary node is an immediate child.
        # Completed sibling paths have already been lifted into the outer path.
        observations['first_anchor_prefix'] = tuple(map(tuple,outer.f_locals['path']))
        observations['ternary_input'] = tuple(local['current'])
    try:
        sys.setprofile(hook)
        path=worker.normalize(start,tree,len(start),q)
    finally:
        sys.setprofile(old_profile)
    end=verifier.model(tree,q,len(start))[2]
    peak=verifier.path_check(tree,len(start),q,path,start,end)
    prefix=observations['first_anchor_prefix']
    assert tuple(map(tuple,path[:len(prefix)]))==prefix
    return path,len(prefix)-1,observations['ternary_input'],peak


def typed_grades(path,tree,label):
    location = (Path(sys.argv[2]).resolve() if len(sys.argv)>2 else
                SOURCE.parents[1]/'foundational-closure-verification/lineage.py')
    raw = location.read_bytes()
    assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='e95e3e978779164dd91f09b80e3389247e6320c2'
    spec = importlib.util.spec_from_file_location('archived_lineage',location)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name]=module
    spec.loader.exec_module(module)
    children,_,_=verifier.topology(tree)
    addresses={0:()}
    for v,kids in children.items():
        for i,c in enumerate(kids):
            addresses[c]=addresses[v]+(i,)
    def sites(mask):
        return [v for v in children if mask>>v&1]
    def carrier(vs):
        return module.Carrier('same-finite-tree',tuple(addresses[v] for v in vs))
    grade={v:1 for v in sites(path[0][label])}
    snapshots=[grade.copy()]
    for a,b in zip(path,path[1:]):
        if a[label]!=b[label]:
            before,after=sites(a[label]),sites(b[label])
            if set(after)<=set(before):
                values=module.Pruning(carrier(before),carrier(after)).aggregate([grade[v] for v in before])
                grade=dict(zip(after,map(int,values)))
            else:
                grade={v:grade.get(v,0) for v in after}
        snapshots.append(grade.copy())
    return snapshots


def before_anchor():
    tree=(N,T)
    ch,par,_=verifier.topology(tree)
    results=[]
    paths=[]
    # Both limb roots already hold the whole palette. The ternary tips hold 0,0,1.
    right=[(1<<10)|(1<<11)|(1<<12),(1<<10)|(1<<13)]
    for tip in (2,7):
        initial9=[479,99|(1<<tip)]
        local=observe(N,[2,1,1],initial9)
        start=[1|(mask<<1)|right[j] for j,mask in enumerate(initial9)]
        q=verifier.profile_check(tree,len(start),start)
        path,prefix,input_at_anchor,peak=anchor_run(tree,start)
        transferred,final=packets(path,par)
        paths.append(path)
        physical=[[1|(mask<<1)|right[j] for j,mask in enumerate(row)] for row in local['path']]
        assert path[:prefix+1]==physical and len(local['path'])==prefix+1
        mark=3
        outgoing,=[(n,ids) for n,(j,v,ids) in transferred.items() if j==1 and v==2 and n<=prefix]
        focal,=[(n,ids) for n,(j,v,ids) in transferred.items() if j==1 and v==mark and n<=prefix]
        typed=typed_grades(path,tree,1)
        assert typed[focal[0]-1][3]==len(focal[1])
        assert typed[outgoing[0]-1][2]==len(outgoing[1])
        assert typed[outgoing[0]][1]-typed[outgoing[0]-1][1]==len(outgoing[1])
        n0=local['boundary']
        _,at_boundary=packets(path[:n0+1],par)
        _,at_anchor=packets(path[:prefix+1],par)
        _,at_entry=packets(path[:1],par)
        anchor_region=worker.vertices(ch,10)
        assert all(at_entry[j,v]==at_anchor[j,v] for j in range(len(start)) for v in anchor_region)
        # Swap the two top-level children while transporting every physical incidence.
        order=[0,10,11,12,13]+list(range(1,10))
        renaming={v:i for i,v in enumerate(order)}
        reverse_start=recode(start,renaming)
        reverse_path,reverse_prefix,reverse_input,_=anchor_run((T,N),reverse_start)
        backward={new:old for old,new in renaming.items()}
        readdressed=[recode(row,backward) for row in reverse_path]
        assert readdressed[0]==start and readdressed[-1]==path[-1]
        _,reverse_owned=packets(readdressed,par)
        assert {k:v for k,v in reverse_owned.items() if v}=={k:v for k,v in final.items() if v}
        def words(trajectory):
            events=[edit(a,b) for a,b in zip(trajectory,trajectory[1:])]
            return [events, [a for a in events if a[1]<10], [a for a in events if a[1]>=10]]
        word,left_word,right_word=words(path)
        reverse_word,reverse_left,reverse_right=words(readdressed)
        assert left_word==reverse_left and right_word==reverse_right
        assert word==left_word+right_word and reverse_word==right_word+left_word
        assert len(right_word)>0

        assert reverse_prefix==0 and reverse_input==input_at_anchor
        assert start[1]>>1&1 and typed[0][1]==1
        results.append(dict(start=start,initial_totals=[m.bit_count() for m in start],
            q=q,source_originals_at_tip=sorted([mark] if start[1]>>mark&1 else []),
            first_pass_cut={'edit':focal[0],'originals':focal[1],
                            'rank_before_after':[verifier.profile_check(tree,len(start),path[t]) for t in (focal[0]-1,focal[0])]},
            state_after_first_four=path[n0], boundary=n0,
            originals_at_sender_then=sorted(at_boundary[1,2]),
            onward_cut={'edit':outgoing[0],'originals':outgoing[1],
                        'rank_before_after':[verifier.profile_check(tree,len(start),path[t]) for t in (outgoing[0]-1,outgoing[0])]},
            receiver_at_anchor=sorted(at_anchor[1,1]),receiver_at_return=sorted(final[1,1]),
            anchor_after_edits=prefix,anchor_raw=input_at_anchor,reverse_anchor_after_edits=reverse_prefix,
            complete_original_custody_in_anchor_subtree_unchanged=True,
            opposite_visit_same_final_holdings_and_all_owners=True,
            limb_edit_counts=[len(left_word),len(right_word)],reverse_anchor_root_prior=1,
            typed_receiver_grade_at_anchor=typed[prefix][1],
            typed_receiver_grade_at_return=typed[-1][1],peak=peak,complete_edits=len(path)-1))
    a,b=results
    assert a['initial_totals']==b['initial_totals']
    assert a['boundary']==b['boundary']==7
    assert paths[0][7:]==paths[1][7:]
    assert [r['onward_cut']['originals'] for r in results]==[(2,3),(2,)]
    assert [r['receiver_at_return'] for r in results]==[[1,2,3,6],[1,2,6]]
    assert [r['receiver_at_anchor'] for r in results]==[r['receiver_at_return'] for r in results]
    return {'two_histories':results,'identical_suffix_edits':len(paths[0])-1-7}


def seat_control():
    row=archive()['records'][2771]
    tree=verifier.frozen(row['tree'])
    q,start=row['q'],row['start']
    ch,par,_=verifier.topology(tree)
    mapping={v:v for v in ch}
    mapping[2],mapping[3]=3,2
    outputs=[]
    for swapped in (False,True):
        encoded=recode(start,mapping) if swapped else start
        run=observe(tree,q,encoded)
        if not swapped:
            assert run['path']==row['path']
        path=[recode(s,mapping) for s in run['path']] if swapped else run['path']
        assert path[0]==start
        transferred,end=packets(path,par)
        chain=[(n,v,packet) for n,(j,v,packet) in transferred.items() if j==2 and 2 in packet]
        assert [v for n,v,packet in chain][:2]==[2,1]
        step=chain[1][0]
        _,at_exit=packets(path[:step+1],par)
        all_x={v:sorted(at_exit[2,v]) for v in ch if path[step][2]>>v&1}
        outputs.append(dict(full_x_carrier_at_outward_cut=path[step][2],all_x_originals_at_outward_cut=all_x,
            all_label_masks_at_outward_cut=path[step],swap_two_leaves=swapped,first_pass_edits=run['boundary'],
            root_plan=run['roots'],clear=run['clear'],original_chain=chain,
            owner_at_return=next(v for v in ch if 2 in end[2,v])))
    a,b=outputs
    assert a['original_chain'][0][0]<=a['first_pass_edits']
    assert b['original_chain'][0][0]>b['first_pass_edits']
    assert a['all_x_originals_at_outward_cut']==b['all_x_originals_at_outward_cut']
    assert a['full_x_carrier_at_outward_cut']==b['full_x_carrier_at_outward_cut']
    assert a['root_plan']==b['root_plan'] and a['clear']==b['clear']
    assert a['original_chain'][1][2]==b['original_chain'][1][2]==(1,2)
    for item in outputs:
        del item['root_plan']
    return dict(certificate_index=2771,identity=row['identity'],same_physical_start=start,
                same_root_plan=True,arms=outputs)


def clearance_control():
    # Preserve the root plan and boundary rows. Change a true input to the stand-alone lift.
    run=observe(N,[2,1,1],[479,103])
    state=list(run['state'])
    altered=state[:]
    for tip in (2,3):
        altered[0] ^= 1<<tip
        altered[1] ^= 1<<tip
    root_path=run['roots']
    arms=[]
    for entry in (state,altered):
        trace=[]
        path=worker.lift_root_path(entry,N,[2,1,1],root_path,[0,1],trace)
        verifier.path_check(N,2,[2,1,1],path,entry,path[-1])
        arms.append(dict(entry=entry,clear=[(v['child'],v['x'],v['y']) for v in trace],
                         endpoint=path[-1],edits=len(path)-1))
    assert arms[0]['endpoint']==arms[1]['endpoint'] and arms[0]['clear']==[(6,0,1)]
    assert arms[1]['clear']==[(1,1,0),(6,0,1)]
    return arms


if __name__=='__main__':
    print(json.dumps({'pre_anchor':before_anchor(),'archive_control':seat_control(),
                      'standalone_clearance_control':clearance_control()},sort_keys=True,indent=2))
