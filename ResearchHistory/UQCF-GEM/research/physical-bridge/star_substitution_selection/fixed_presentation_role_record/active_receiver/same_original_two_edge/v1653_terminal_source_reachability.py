"""Faithful grade reconstruction under the archive's total rank budget."""
from itertools import permutations
import json

from v1653_return_joint_grade import basis, members, read, stock
from v1653_disagreement_trigger_test import structural, atomic_verifier
from v1653_stock_arrival_pair import binary, leaf, producer, verifier, edit_stream


def fixture(depth):
    wide = binary
    for _ in range(depth):
        wide = (wide,wide)
    tree = (((wide,binary,(leaf,leaf,leaf)),leaf,leaf,leaf),leaf,leaf,leaf)
    ch,parents,internal = verifier.topology(tree)
    sites = producer.vertices(producer.layout(tree),3)
    forks = [v for v in sites if ch[v] and all(not ch[c] for c in ch[v])]
    roles = [{0} for v in ch]
    roles[0],roles[1],roles[2] = {0,1,2,3},{0,2,3},{0,2}
    for v in sites:
        if ch[v]:
            roles[v] = {0,2}
    for v in forks:
        roles[ch[v][1]] = {2}
    h = [sum(1<<v for v,row in enumerate(roles) if j in row) for j in range(4)]
    q = [2 if v in forks else 1 for v in internal]
    return tree,q,h,forks


def ranks(tree,q,path):
    return [sum(abs(a-b) for a,b in zip(verifier.profile_check(tree,4,h),q))
            for h in path]


def toggle(steps,role,v):
    after = steps[-1][:]
    after[role] ^= 1<<v
    steps.append(after)


def audit(depth):
    tree,q,h,forks = fixture(depth)
    ch,par,internal = verifier.topology(tree)
    layout = producer.layout(tree)
    n = len(ch)
    k = len(forks)
    assert k == 2**depth
    path,peak = stock(tree,q,h)
    assert peak==0
    edits = edit_stream(path)
    donor = ch[2][1]
    unit = basis(n,donor)
    frames = read(tree,path,unit,range(len(path)))
    assert all(snapshot[1][0] == unit for snapshot in frames.values())
    terminal = path[-1]
    keep = frames[len(path)-1][2]
    def holders(masks,v):
        return [j for j,m in enumerate(masks) if m>>v&1]
    assert holders(keep,1)==[0] and holders(terminal,1)==[0,1]
    assert frames[len(path)-1][0] is None
    # Every fork lies below 1 and 2; neither a role lost in the past nor a
    # previously absent role can recreate a positive subtree sum by an empty gain.
    assert set(forks)<=set(producer.vertices(layout,2))
    inside = set(producer.vertices(layout,1))
    lost = {v for v in ch if not holders(keep,v)}
    assert lost == {ch[f][1] for f in forks}
    assert all(0 in holders(keep,v) for v in inside-lost)

    # All sites below 1 must hold only role 0 in any faithful repair of a
    # positive source below 1. Count the forced differences and realize them.
    needs_zero = [v for v in sorted(inside) if not terminal[0]>>v&1]
    drop_one = [v for v in sorted(inside,reverse=True) if terminal[1]>>v&1]
    assert set(needs_zero)==lost and len(drop_one)==3*k+1
    detour = [terminal]
    for v in needs_zero:
        toggle(detour,0,v)
    for v in drop_one:
        toggle(detour,1,v)
    assert all(holders(detour[-1],v)==[0] for v in inside)
    risk = ranks(tree,q,detour)
    assert len(detour)-1==4*k+1 and max(risk)==risk[-1]==k
    assert [v for v,a,b in zip(internal,verifier.profile_check(tree,4,detour[-1]),q) if a!=b]==forks
    combined = path+detour[1:]
    last = len(combined)-1
    # Check each point source including the sources whose last holder was lost.
    outside = safe = unrecoverable = 0
    for site in ch:
        s = basis(n,site)
        snap = read(tree,combined,s,[len(path)-1,last])
        before,after = snap[len(path)-1][0],snap[last][0]
        if site in lost:
            assert before!=s and after!=s
            unrecoverable+=1
        elif site in inside:
            assert before is None and after==s
            safe+=1
        else:
            assert before==after==s
            outside+=1
    if k==1:
        roundtrip = combined+detour[-2::-1]
        assert verifier.path_check(tree,4,q,roundtrip,h,terminal)==1
        assert read(tree,roundtrip,unit,[len(roundtrip)-1])[len(roundtrip)-1][0] is None
    else:
        try:
            verifier.path_check(tree,4,q,combined+detour[-2::-1],h,terminal)
        except verifier.InterfaceNotPreserved as exc:
            assert 'excursion' in str(exc)
        else:
            raise AssertionError('over-budget detour admitted')

    # Immediately before the critical withdrawal, reversing the actual recent
    # membership segment is a legal recovery. Recompute all grades forward.
    crossing = next(i for i in range(1,len(path)) if holders(frames[i][2],2)==[0])
    assert edits[crossing-1]==(2,2,False)
    assert holders(frames[crossing-1][2],2)==[0,2]
    assert frames[crossing-1][0] is None and frames[crossing][0] is None
    assert frames[42][0]==unit and crossing>43
    back = path[crossing-2:41:-1]
    retrace = path[:crossing]+back
    assert retrace[-1]==path[42]
    assert read(tree,retrace,unit,[len(retrace)-1])[len(retrace)-1][0]==unit
    # Complete the control with the stock suffix. The recovery was at the
    # intermediate visit, not at the final canonical endpoint.
    assert verifier.path_check(tree,4,q,retrace+path[43:],h,terminal)==0
    parent = tuple(par.get(v,-1) for v in ch)
    atom = structural.atomic(parent,[members(m,n) for m in path[crossing-1]],2,2)
    atomic_verifier.verify_atomic(atom)
    assert not atom['trigger'] and atom['delta_h']==0

    # Distinguish impossibility of faithful recovery from mere agreement.
    rotated = producer.normalize(terminal,tree,4,q,order=[3,2,1,0])
    restored = producer.normalize(rotated[-1],tree,4,q)
    shifted = path+rotated[1:]+restored[1:]
    assert restored[-1]==terminal
    assert verifier.path_check(tree,4,q,shifted,h,terminal)==1
    assert read(tree,shifted,unit,[len(shifted)-1])[len(shifted)-1][0]==basis(n,0)
    return dict(sites=n,forks=forks,stock_edits=len(edits),stock_peak=peak,source=donor,
                site2_last_continuous_role2_loss=crossing,
                pre_loss_faithful_control_edits=len(back),
                post_loss_fork_lower_bound=k,
                terminal_min_edits_for_faithful_donor=4*k+1,
                terminal_min_peak_for_faithful_donor=k,
                point_sources=dict(already_faithful=outside,recoverable_at_peak_k=safe,
                                   lost_last_holder=unrecoverable),
                supplied_reordered_calls=[len(rotated)-1,len(restored)-1],
                final_joint_source_after_reordered_calls=0)


def order_control():
    tree,q,h,_ = fixture(1)
    nodes = producer.layout(tree)
    source = nodes[2][1]
    unit = basis(len(nodes),source)
    outcomes = {'faithful':[], 'returned_parent':[], 'refused':[]}
    for order in permutations(range(4)):
        path = producer.normalize(h,tree,4,q,order=order)
        # Validate against the canonical endpoint appropriate to this order.
        local,peak = stock(tree,q,[h[j] for j in order])
        assert local == [[frame[j] for j in order] for frame in path]
        assert peak <= 1
        result = read(tree,path,unit,[len(path)-1])[len(path)-1][0]
        if result is None:
            status = 'refused'
        elif result == unit:
            status = 'faithful'
        else:
            assert result==basis(len(nodes),2)
            status = 'returned_parent'
        outcomes[status].append(list(order))
    assert outcomes['faithful']==[[0,2,1,3],[0,2,3,1]]
    assert outcomes['returned_parent']==[[2,0,1,3],[2,0,3,1]]
    assert len(outcomes['refused'])==20
    return outcomes


if __name__=='__main__':
    print(json.dumps(dict(fixtures=[audit(d) for d in range(4)],
                          role_order_control_23_sites=order_control()),indent=2))
