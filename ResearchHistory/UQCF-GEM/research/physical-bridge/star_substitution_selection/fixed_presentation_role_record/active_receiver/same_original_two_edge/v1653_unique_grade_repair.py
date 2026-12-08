"""Exhaust every one-incidence move at two complete, stock-generated returns."""
import json
from v1653_return_joint_grade import basis, members, read, stock, grade, p1
from v1653_stock_arrival_pair import binary, leaf, producer, verifier, edit_stream
from v1653_equal_amount_sources import fixture


def two_donors():
    receiver = (binary,binary,binary)
    tree = ((receiver,leaf,leaf,leaf),leaf,leaf,leaf)
    profile = [1,1,1,2,1,1]
    initial = [262111,1,623,3]
    return tree,profile,initial


def candidates(tree,frame,profile):
    # A change at the root would violate the fixed full root palette.
    count = len(producer.layout(tree))
    for v in range(1,count):
        for j,mask in enumerate(frame):
            after = frame[:]
            after[j] ^= 1<<v
            try:
                ranks = verifier.profile_check(tree,len(frame),after)
            except verifier.InterfaceNotPreserved:
                continue
            excursion = sum(abs(x-y) for x,y in zip(ranks,profile))
            yield (v,j,not bool(mask & (1<<v))),after,excursion


def updated(parents,frame,records,edit,after):
    _,j,gain = edit
    n = len(parents)
    views = [members(m,n) for m in after]
    values = [tuple(record[v] for v in view) for record,view in zip(records,views)]
    if not gain:
        old = members(frame[j],n)
        values[j] = p1.push_between(parents,old,views[j],[records[j][v] for v in old])
    # On gain the ambient representation already contains zero in the fresh slot.
    try:
        return grade['glue_many'](parents,views,values,positive=True)
    except ValueError as exc:
        assert str(exc) == 'incompatible overlap sources'
        return None


def check(tree,profile,h,offset,donors):
    path,peak = stock(tree,profile,h)
    frame = path[offset]
    nodes,par,_ = verifier.topology(tree)
    parents = tuple(par.get(v,-1) for v in nodes)
    options = list(candidates(tree,frame,profile))
    moves = edit_stream(path)
    actual = moves[offset]
    descendant_sets = [set(producer.vertices(producer.layout(tree),d)) for d in donors]
    # Common one-bit lookup with no site or role filter; the controls also
    # include all structurally allowed moves that exceed the excursion budget.
    snapshots = {}
    summary = {}
    for origin in nodes:
        s = basis(len(nodes),origin)
        record = read(tree,path,s,[offset])[offset]
        snapshots[origin] = record[1]
        assert record[3] == sum(1<<d for d in donors)
        active = [d for d,vs in zip(donors,descendant_sets) if origin in vs]
        assert len(active)<=1
        if not active:
            assert record[0] == s
            continue
        assert record[0] is None
        restored = []
        for e,after,excursion in options:
            answer = updated(parents,frame,record[1],e,after)
            if answer is not None:
                assert answer==s and excursion<=1
                restored.append(e)
        assert restored == [(active[0],2,False)]
        summary.setdefault(active[0],[]).append(origin)
    n_struct = len(options)
    result = dict(sites=len(nodes),edits=len(moves),peak=peak,probe=offset,
                  earlier_equal_frames=[i for i in range(offset) if path[i]==frame],
                  structural_candidates=n_struct,
                  admitted_by_unit_excursion=sum(g<=1 for _,_,g in options),
                  exact_rank_candidates=sum(g==0 for _,_,g in options),
                  unique_repairs_by_source_subtree=summary,actual_next_edit=actual)
    if len(donors)==1:
        assert path[21:23]==path[69:71]
        return result

    left,right = donors
    assert frame==h and path[4]==path[26]==path[30] and actual==(left,2,False)
    assert [j for j in range(len(h)) if snapshots[left][j]!=snapshots[right][j]] == [0]
    assert snapshots[left][2] == snapshots[right][2] == basis(len(nodes),2)
    # Role 2's recorded grade and local membership agree throughout this window.
    window = list(range(10,offset+1))
    for d in donors:
        obs = read(tree,path,basis(len(nodes),d),window+[31,35,36])
        assert all(obs[i][1][2] == basis(len(nodes),2) for i in window)
        assert obs[31][0] == (basis(len(nodes),left) if d==left else None)
        assert obs[36][0] == basis(len(nodes),d)
        assert moves[35] == (right,2,False)
    mass = tuple(int(v in donors) for v in nodes)
    record = read(tree,path,mass,[offset,31,36])
    assert record[offset][0] is None and record[31][0] is None and record[36][0]==mass
    assert all(updated(parents,frame,record[offset][1],e,after) is None for e,after,_ in options)
    # Both two-deletion orders are verifier-admitted prefixes and recover both units.
    for first,second in ((left,right),(right,left)):
        branch = path[:offset+1]
        for d in (first,second):
            branch = branch+[next(a for e,a,g in candidates(tree,branch[-1],profile)
                                  if e==(d,2,False) and g==0)]
        assert branch[-1] == path[36]
        assert verifier.path_check(tree,len(h),profile,branch+path[37:],h,path[-1]) == 0
        obs = read(tree,branch,mass,[offset+1,offset+2])
        assert obs[offset+1][0] is None and obs[offset+2][0] == mass
    result.update(role2_identical_window=[window[0],window[-1]],only_different_role=0,
                  two_positive_subtrees_minimum_edits=2,successful_two_deletion_orders=2)
    return result


def matched_entry():
    # A separate full call with the two recipient slots initially absent.
    tree,profile,_ = two_donors()
    h = [262111,1,47,3]
    path,peak = stock(tree,profile,h)
    assert peak==0 and path[2]==path[6]==path[28]==path[32]
    assert path[32] == two_donors()[2] and path[38]==h
    nodes,par,_ = verifier.topology(tree)
    parents = tuple(par.get(v,-1) for v in nodes)
    options = list(candidates(tree,path[32],profile))
    streams = []
    for d in (6,9):
        s = basis(len(nodes),d)
        obs = read(tree,path,s,range(39))
        streams.append(obs)
        assert obs[0][0] == s and obs[32][0] is None
        assert all(obs[i][1][2] == basis(len(nodes),2) for i in range(33))
        assert [e for e,a,g in options if updated(parents,path[32],obs[32][1],e,a) is not None] == [(d,2,False)]
        assert obs[33][0] == (s if d==6 else None) and obs[38][0]==s
    for i in range(33):
        assert [j for j,(a,b) in enumerate(zip(streams[0][i][1],streams[1][i][1])) if a!=b] == [0]
    return dict(stock_edits=len(path)-1,complete_receiver_window=[0,32],probe=32,
                equal_earlier_frames=[i for i in range(32) if path[i]==path[32]],
                initial_membership_restored_after_pair=path[38]==h,
                only_different_role_each_frame=0)

if __name__=='__main__':
    t,q,h,(_,_,d),_,_ = fixture(8,(0,1,2,3))
    print(json.dumps(dict(single=check(t,q,h,69,[d]),paired=check(*two_donors(),30,[6,9]),
                          fixed_receiver_from_entry=matched_entry()),indent=2))
