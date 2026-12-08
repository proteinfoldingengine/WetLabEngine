"""Two genuine continuations at one membership-and-custody state in an exact-profile family."""
import json

from v1653_stock_arrival_pair import binary, leaf, producer, verifier, edit_stream

TREE = (binary, leaf, leaf, leaf)
PROFILE = [1, 2]
R, FIRST, SECOND, PEER = 1, 2, 3, 5


def initial_state(k, peer_hole):
    palette = set(range(k))
    peer = palette - {1} if peer_hole else palette
    by_site = [palette, palette-{1,2}, {0}, {3}, palette, peer, palette]
    return [sum(1 << v for v, labels in enumerate(by_site) if j in labels) for j in range(k)]


def origin_states(tree, path):
    children, parents, _ = verifier.topology(tree)
    tags = [{v:1 << v for v in children if z >> v & 1} for z in path[0]]
    def snapshot():
        # -1 distinguishes absent from present with zero originals.
        return tuple(tuple(row.get(v,-1) for v in children) for row in tags)
    states = [snapshot()]
    for i,(v,j,gain) in enumerate(edit_stream(path),1):
        if gain:
            assert v not in tags[j]
            tags[j][v] = 0
        else:
            tags[j][parents[v]] |= tags[j].pop(v)
        assert set(tags[j]) == {v for v in children if path[i][j] >> v & 1}
        states.append(snapshot())
    return states


def audit(k):
    clean, hole = [initial_state(k,flag) for flag in (False,True)]
    assert [j for j in range(k) if clean[j] != hole[j]] == [1]
    assert clean[1] ^ hole[1] == 1 << PEER
    end = verifier.model(TREE,PROFILE,k)[2]
    paths = [producer.normalize(h,TREE,k,PROFILE) for h in (clean,hole)]
    a,b = paths
    for path in paths:
        assert verifier.path_check(TREE,k,PROFILE,path,path[0],end) == 0
    ea,eb = map(edit_stream, paths)
    assert (len(ea),len(eb)) == (4*k-1,4*k)
    assert a[1] == a[3] == b[4]
    state = a[1]
    assert next(i for i,s in enumerate(a) if s==state)==1
    assert next(i for i,s in enumerate(b) if s==state)==4
    assert a[3:] == b[4:]
    assert ea[:6] == [(R,1,True),(R,2,True),(R,2,False),(SECOND,1,True),(SECOND,3,False),(R,3,False)]
    assert eb[:4] == [(R,1,True),(R,2,True),(PEER,1,True),(R,2,False)]
    assert eb[4:7] == ea[3:6]
    tags_a,tags_b = [origin_states(TREE,p[:n]) for p,n in ((a,4),(b,5))]
    assert tags_a[1] == tags_a[3]
    diffs = [(j,v) for j, row in enumerate(tags_a[1]) for v,z in enumerate(row) if z!=tags_b[4][j][v]]
    assert diffs == [(1,PEER)]
    assert tags_a[1][1][PEER] == 1<<PEER and tags_b[4][1][PEER]==0
    # Remove only the two cancelling primitive edits. This is a verifier control.
    shortened = a[:2]+a[4:]
    assert verifier.path_check(TREE,k,PROFILE,shortened,clean,end)==0
    result = dict(k=k,lengths=[len(ea),len(eb)],original_prefix=ea[:6],exterior_hole_prefix=eb[:7])
    if k==4:
        result.update(initial=[clean,hole], common_membership=state,
                      identical_full_origin_state_on_two_visits=tags_a[1],
                      differing_cross_arm_origin_fields=diffs, common_suffix_edits=len(a)-4)
    return result


if __name__=='__main__':
    small=audit(4)
    rows=[audit(k) for k in range(5,33)]
    print(json.dumps(dict(example=small,tested_palette_sizes=[4]+[r['k'] for r in rows],
                          stock_paths_checked=2*(1+len(rows)),peak_rank_excursion=0),indent=2))
