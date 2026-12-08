"""Follow the live leaf record into a later withdrawal of the same role in both stock programs."""
from itertools import permutations
import json
from v1653_only_spare import initial, changed, tree, profile, receiver, first_leaf, second_leaf, roles
from v1653_stock_arrival_pair import verifier, producer, edit_stream


def trace_boundary(state):
    shape, parents, _ = verifier.topology(tree)
    path = producer.normalize(state,tree,5,profile)
    end = verifier.model(tree,profile,5)[2]
    assert verifier.path_check(tree,5,profile,path,state,end)==1
    edits = edit_stream(path)
    sites = (receiver,first_leaf,second_leaf)
    local = [e for e in edits if e[0] in sites]
    offset, = [i+1 for i,e in enumerate(edits) if e==(receiver,4,True)]
    assert [e for e in edits[:offset] if e[0] in sites]==local[:6]
    at = path[offset]
    root_children = shape[0]
    remaining_root_edits = [e for e in edits[offset:] if e[0] in root_children]
    assert remaining_root_edits[0]==(receiver,3,False)
    before = [roles(at,v) for v in root_children]
    after = [s.copy() for s in before]
    after[root_children.index(receiver)].remove(3)
    retire = next(i+1 for i,e in enumerate(edits[offset:],offset) if e==(receiver,3,False))
    # Check the archived local rule on the exact stock boundary with each possible local palette.
    words = set()
    for order in permutations(range(5)):
        piece = producer.lift_root_path(at,tree,profile,[before,after],order,[])
        words.add(tuple(edit_stream(piece)))
        if order==tuple(range(5)):
            assert piece==path[offset:retire+1]
    tags = [{v:1<<v for v in shape if m>>v&1} for m in state]
    def local_tags():
        return [[row.get(v,0) for v in sites] for row in tags]
    boundary_tags = None
    for i,(v,j,gain) in enumerate(edits,1):
        if gain:
            assert v not in tags[j]
            tags[j][v]=0
        else:
            tags[j][parents[v]] |= tags[j].pop(v)
        if i==offset:
            boundary_tags=local_tags()
    return dict(state=at, local=local, offset=offset, retire=retire, suffix=path[retire:],
                remaining_root_edits=remaining_root_edits, legal_words=sorted(words),
                boundary_tags=boundary_tags, final_tags=tags)


def main():
    a,b = map(trace_boundary,(initial,changed))
    assert (a['offset'],b['offset'])==(22,25)
    assert (a['retire'],b['retire'])==(25,26)
    xor = [x^y for x,y in zip(a['state'],b['state'])]
    assert xor==[0,0,1<<second_leaf,1<<second_leaf,0]
    assert a['remaining_root_edits']==b['remaining_root_edits']
    assert a['boundary_tags']==b['boundary_tags']
    assert a['suffix']==b['suffix'] and len(a['suffix'])-1==13
    assert a['legal_words']==[((6,j,True),(6,3,False),(4,3,False)) for j in (2,4)]
    assert b['legal_words']==[((4,3,False),)]
    # Fix the two initially held roles. Test one consistent renaming for the entire prefix.
    matches = []
    for unseen in permutations((2,3,4)):
        rho = (0,1,*unseen)
        word = [(v,rho[j],gain) for v,j,gain in a['local']]
        if word[:6]==b['local'][:6]:
            matches.append(rho)
        assert word[:7]!=b['local'][:7]
    assert matches==[(0,1,3,2,4)]
    final_diff=[(j,v,row[v]^b['final_tags'][j][v]) for j,row in enumerate(a['final_tags'])
                for v in row if row[v]!=b['final_tags'][j][v]]
    assert final_diff==[(3,0,2)]
    print(json.dumps(dict(before_offsets=[a['offset'],b['offset']], before_states=[a['state'],b['state']],
                          before_xor=xor, matching_local_origin_masks=a['boundary_tags'],
                          local_words=[a['local'],b['local']], matching_first_six_role_map=matches[0],
                          possible_local_words=[a['legal_words'],b['legal_words']],
                          remaining_root_edits=a['remaining_root_edits'], join_offsets=[a['retire'],b['retire']],
                          common_suffix_edits=len(a['suffix'])-1, final_tag_xor=final_diff),indent=2))


if __name__=='__main__':
    main()
