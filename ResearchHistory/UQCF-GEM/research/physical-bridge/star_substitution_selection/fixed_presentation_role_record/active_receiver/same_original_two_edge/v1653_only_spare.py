"""Unmodified stock paths, original-unit audit and all local scan orders at the first clearance."""
from itertools import permutations
import json
from v1653_stock_arrival_pair import binary, leaf, producer, verifier, edit_stream

tree = (binary, binary, leaf, binary)
profile = [3, 2, 2, 2]
receiver = 4
first_leaf, second_leaf = 5, 6
peer = 1
initial = [49, 81, 775, 1281, 139]
changed = [49, 81, 775, 1283, 139]


def roles(state, node):
    return {j for j, mask in enumerate(state) if mask >> node & 1}


def origins_at_write(start, prefix, arrival, sender_loss):
    nodes, parents, _ = verifier.topology(tree)
    tags = [{v: 1 << v for v in nodes if bits >> v & 1} for bits in start]
    sent = None
    for i, (v, j, gain) in enumerate(prefix, 1):
        if gain:
            assert v not in tags[j]
            tags[j][v] = 0
        else:
            moved = tags[j].pop(v)
            tags[j][parents[v]] |= moved
            if i == sender_loss:
                sent = moved
        if i == arrival:
            assert v == receiver and gain and tags[j][v] == 0
            if sent is not None:
                assert sent and tags[j][0] & sent == sent
    local = [[row.get(v, 0) for v in (receiver, first_leaf, second_leaf)] for row in tags]
    return sent, local


def run(state):
    k = len(state)
    trace = []
    path = producer.normalize(state, tree, k, profile, trace=trace)
    assert path == producer.normalize(state, tree, k, profile)
    end = verifier.model(tree, profile, k)[2]
    peak = verifier.path_check(tree, k, profile, path, state, end)
    edits = edit_stream(path)
    pos = next(i for i, edit in enumerate(edits) if edit[0] in (first_leaf, second_leaf))
    node, spare, gain = edits[pos]
    assert (node, gain) == (second_leaf, True)
    assert edits[pos+1:pos+3] == [(second_leaf, 1, False), (receiver, 1, False)]
    clear = next(t for t in trace if t['kind']=='fixed_root_clearance' and t['child']==receiver)
    assert (clear['x'], clear['y']) == (1, spare)
    pre = path[pos]
    eligible = roles(pre, receiver) - roles(pre, first_leaf) - roles(pre, second_leaf)
    assert eligible == {spare}
    assert [e for e in edits[:pos] if e[0] in (receiver,first_leaf,second_leaf)] == [(receiver,spare,True)]
    arrival = edits.index((receiver, spare, True)) + 1
    sender_loss = arrival-1 if arrival>1 and edits[arrival-2] == (peer,spare,False) else None
    sent, prior_tags = origins_at_write(state, edits[:pos], arrival, sender_loss)

    children = producer.layout(tree)[0]
    supports = [roles(pre, v) for v in children]
    pending = [s.copy() for s in supports]
    pending[children.index(receiver)].remove(1)
    for order in permutations(range(k)):
        piece = producer.lift_root_path(pre, tree, profile, [supports,pending], order, [])
        assert piece == path[pos:pos+4]

    return dict(initial=state, receiver_initial=[sorted(roles(state,v)) for v in (4,5,6)],
                receiver_before_write=[sorted(roles(pre,v)) for v in (4,5,6)], eligible=sorted(eligible),
                first_leaf_write=pos+1, receiver_gain=arrival, sender_loss=sender_loss,
                sender_original_mask=sent, receiver_gain_original_mask=0, live_original_masks=prior_tags,
                local_orders=120, length=len(edits), peak=peak, endpoint=end, edits=edits)


def main():
    a,b = map(run,(initial,changed))
    assert [x^y for x,y in zip(initial,changed)] == [0,0,0,1<<peer,0]
    assert a['receiver_initial'] == b['receiver_initial'] == [[0,1],[0],[1]]
    assert a['live_original_masks'] == b['live_original_masks']
    assert (a['eligible'],b['eligible']) == ([3],[2])
    assert (a['receiver_gain'],a['first_leaf_write'],a['sender_loss']) == (1,11,None)
    assert (b['receiver_gain'],b['first_leaf_write'],b['sender_loss']) == (15,16,14)
    assert b['sender_original_mask'] == (1<<1)|(1<<2)
    assert (a['length'],b['length']) == (38,39) and a['peak'] == b['peak'] == 1
    assert a['endpoint'] == b['endpoint'] == [55,779,1361,129,1]
    print(json.dumps(dict(peer_lacks_3=a,peer_holds_3=b),indent=2))


if __name__ == '__main__':
    main()
