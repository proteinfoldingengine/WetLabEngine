"""Look-ahead certificate from current grades; never called by the stock worker."""
from fractions import Fraction
import json

from v1653_terminal_source_reachability import (
    basis, binary, edit_stream, fixture, leaf, producer, read, stock, toggle, verifier)
from v1653_unique_grade_repair import candidates
from v1653_return_joint_grade import members
from v1653_disagreement_trigger_test import structural, atomic_verifier


def subtree_totals(children, records):
    totals = [list(row) for row in records]
    for row in totals:
        for v in reversed(children):
            row[v] += sum(row[c] for c in children[v])
    return totals


def would_block(children, profile, totals, edit=None):
    """Sufficient obstruction based solely on the live grade vectors and ranks."""
    holders = [sum(row[v]>0 for row in totals) for v in children]
    if edit is not None:
        v,role,gain = edit
        if not gain and totals[role][v]>0:
            holders[v] -= 1
            if holders[v]==0:
                return True
    targets = iter(profile)
    floor = 0
    caps = {0:len(totals)}
    for v,kids in children.items():  # archived topology is in preorder
        if holders[v]>0:
            caps[v] = min(caps[v],holders[v])
        if kids:
            floor += max(0,next(targets)-caps[v])
        for c in kids:
            caps[c] = caps[v]
    return floor>1


def full_census():
    tree,q,h,forks = fixture(1)
    ch,parents,internal = verifier.topology(tree)
    path,peak = stock(tree,q,h)
    checkpoint = 63
    frame = path[checkpoint]
    moves = list(candidates(tree,frame,q))
    assert len(moves)==33 and all(exc<=1 for e,a,exc in moves)
    assert edit_stream(path)[checkpoint]==(2,2,False) and peak==0
    # For each candidate use the same recovery control across every source.
    # Local masks retrace history; all grades are propagated forward.
    controls = []
    for e,after,exc in moves:
        prefix = path[:checkpoint+1]+[after,frame]+path[checkpoint-1:41:-1]
        tail = path[43:]
        if e==(1,3,False):
            toggle(prefix,3,1)
            tail = [path[42]]+tail
        assert verifier.path_check(tree,4,q,prefix+tail,h,path[-1])<=1
        controls.append(prefix)
    unsafe = {}
    already = []
    good = 0
    flags = 0
    for site in ch:
        source = basis(len(ch),site)
        input_record = read(tree,path,source,[checkpoint])[checkpoint]
        totals = subtree_totals(ch,input_record[1])
        blocked_before = would_block(ch,q,totals)
        if blocked_before:
            already.append(site)
        unsafe[site] = []
        for (e,_,_),prefix in zip(moves,controls):
            flag = would_block(ch,q,totals,e)
            result = read(tree,prefix,source,[len(prefix)-1])[len(prefix)-1][0]
            if flag:
                assert result!=source
                unsafe[site].append(e)
            else:
                assert result==source
            if not blocked_before:
                flags += int(flag)
                good += int(not flag)
        if blocked_before:
            assert len(unsafe[site])==len(moves)
    assert already==list(range(3,10))
    for v in ch:
        if v in already:
            continue
        expected = []
        if v==2 or 10<=v<=16:
            expected = [(2,2,False)]
        if 20<=v<=22:
            expected = [(v,0,False)]
        assert unsafe[v]==expected
    assert (flags,good)==(11,517)
    # All 16 subsets of four independent vetoes can occur at this same table.
    # Each source has unit total. A root component fills the empty case.
    marks = (10,20,21,22)
    edit_for_mark = [(2,2,False)]+[(v,0,False) for v in marks[1:]]
    for mask in range(16):
        selected = [i for i in range(4) if mask>>i&1]
        source = tuple(Fraction(int(v in [marks[i] for i in selected]),len(selected))
                       for v in ch) if selected else basis(len(ch),0)
        records = read(tree,path,source,[checkpoint])[checkpoint][1]
        totals = subtree_totals(ch,records)
        flagged = {e for e,_,_ in moves if would_block(ch,q,totals,e)}
        assert flagged == {edit_for_mark[i] for i in selected}
        for (e,_,_),prefix in zip(moves,controls):
            outcome = read(tree,prefix,source,[len(prefix)-1])[len(prefix)-1][0]
            assert (outcome==source) == (e not in flagged)
    return dict(checkpoint=checkpoint,structural_moves=len(moves),point_sources=len(ch),
                irrecoverable_at_probe=already,viable_source_move_pairs=flags+good,
                irreversible_pairs=flags,witnessed_recoverable_pairs=good,
                donor_source=10,donor_irreversible_moves=unsafe[10],
                distinct_veto_subsets=16)


def remote_pair(spacers):
    wide = (binary,binary)
    for _ in range(spacers):
        wide = (wide,leaf)
    tree = (((wide,binary,(leaf,leaf,leaf)),leaf,leaf,leaf),leaf,leaf,leaf)
    ch,parents,internal = verifier.topology(tree)
    layout = producer.layout(tree)
    source = basis(len(ch),ch[2][1])
    hub = 3
    for _ in range(spacers):
        hub=ch[hub][0]
    snapshots = []
    rows = []
    for two in (False,True):
        forks = ch[hub] if two else ch[hub][:1]
        roles = [{0} for v in ch]
        roles[0],roles[1],roles[2] = {0,1,2,3},{0,2,3},{0,2}
        for v in producer.vertices(layout,3):
            if ch[v] and (v!=ch[hub][1] or two):
                roles[v]={0,2}
        for f in forks:
            roles[ch[f][1]]={2}
        h = [sum(1<<v for v,s in enumerate(roles) if j in s) for j in range(4)]
        q = [2 if v in forks else 1 for v in internal]
        path,peak=stock(tree,q,h)
        idx = edit_stream(path).index((2,2,False))
        record = read(tree,path,source,[idx])[idx]
        assert peak==0 and record[0] is None
        totals = subtree_totals(ch,record[1])
        assert not would_block(ch,q,totals)
        assert would_block(ch,q,totals,(2,2,False))==two
        live_ranks = verifier.profile_check(tree,4,path[idx])
        widths = producer.data(tree,q)[2]
        cut = structural.atomic(tuple(parents.get(v,-1) for v in ch),
                                [members(row,len(ch)) for row in path[idx]],2,2)
        atomic_verifier.verify_atomic(cut)
        assert (cut['trigger'],cut['h_before'],cut['h_after'],cut['tau_before'],cut['tau_after']) == (False,2,2,1,1)
        snapshots.append((dict(zip(internal,q)),dict(zip(internal,live_ranks)),widths,
                          path[idx],record[1],totals))
        if two:
            retrace=path[:idx+1]+list(reversed(path[:idx]))
            replay=read(tree,retrace,source,range(idx,len(retrace)))
            recovery=next(i for i in range(idx,len(retrace)) if replay[i][0]==source)
            earlier=2*idx-recovery
            assert retrace[recovery]==path[earlier]
            assert verifier.path_check(tree,4,q,retrace[:recovery+1]+path[earlier+1:],h,path[-1])==0
        else:
            # After the same stock cut, reach the terminal frame and construct
            # an admitted repair using the sole remaining role under site 1.
            detour=[path[-1]]
            inside=producer.vertices(layout,1)
            for v in inside:
                if not path[-1][0]>>v&1:
                    toggle(detour,0,v)
            for v in reversed(inside):
                if path[-1][1]>>v&1:
                    toggle(detour,1,v)
            control=path+detour[1:]
            assert read(tree,control,source,[len(control)-1])[len(control)-1][0]==source
            assert verifier.path_check(tree,4,q,control+detour[-2::-1],h,path[-1])==1
        rows.append(dict(forks=len(forks),precut=idx,complete_stock_edits=len(path)-1))
    distance={2:0}
    visit=[2]
    for v in visit:
        for u in ch[v]+([parents[v]] if v in parents else []):
            if u not in distance:
                distance[u]=distance[v]+1
                visit.append(u)
    def at(s,v):
        goals,live_ranks,widths,masks,grades,totals=s
        return (goals.get(v),live_ranks.get(v),widths[v],tuple((m>>v)&1 for m in masks),
                tuple(row[v] for row in grades),tuple(row[v] for row in totals))
    different = [v for v in ch if at(snapshots[0],v)!=at(snapshots[1],v)]
    nearest=min(distance[v] for v in different)
    assert nearest==spacers+2
    return dict(sites=len(ch),spacers=spacers,matching_radius=nearest-1,
                first_different_distance=nearest,source=ch[2][1],two_runs=rows)


if __name__=='__main__':
    print(json.dumps(dict(census=full_census(),local_tests=[remote_pair(n) for n in (0,2,8)]),indent=2))
