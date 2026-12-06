"""Closed custody loops and one fixed complete readout sequence."""
import hashlib
import importlib.util
import json
from itertools import product
from v1653_live_frame import origin_states
from v1653_stock_arrival_pair import producer, verifier, edit_stream, root
from v1653_equal_amount_sources import fixture

archive = root / "demos/v16.25-pruning-refinement-closure/engine.py"
data = archive.read_bytes()
assert hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest() == "e9c576a2590c8e16812f1b3fa0436111e3648f1c"
spec = importlib.util.spec_from_file_location("v1625_exact", archive)
p1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p1)


def ideals(children, v):
    choices = [[0] + ideals(children, c) for c in children[v]]
    return [(1 << v) + sum(branch) for branch in product(*choices)]


def loop(initial, keep):
    path = [initial]
    dropped = [v for v in reversed(range(initial[1].bit_length())) if not keep >> v & 1]
    for v in dropped + dropped[::-1]:
        path.append([initial[0], path[-1][1] ^ (1 << v)])
    assert path[-1] == initial
    return path


def audit(depth):
    tree = ()
    for _ in range(depth):
        tree = (tree, tree)
    children, parents, internal = verifier.topology(tree)
    parent = [parents.get(v, -1) for v in range(len(children))]
    full = (1 << len(children)) - 1
    initial = [full, full]
    profile = [1] * len(internal)
    target = verifier.model(tree, profile, 2)[2]
    suffix = producer.normalize(initial, tree, 2, profile)
    actions = edit_stream(suffix)
    sizes = {v:1 for v in children}
    for v in reversed(range(1,len(children))):
        sizes[parent[v]] += sizes[v]
    assert sorted(actions) == [(v,1,False) for v in range(1,len(children))]
    assert all(actions.index((v,1,False)) < actions.index((parent[v],1,False))
               for v in range(1,len(children)) if parent[v] != 0)
    kept = ideals(children, 0)
    flows = set()
    root_paths = {}
    equal_root = 0
    shapes = set()
    timed_groups = {}
    def shape(keep,v):
        return '(' + ''.join(sorted(shape(keep,c) for c in children[v] if keep >> c & 1)) + ')'

    for keep in kept:
        orbit = shape(keep,0)
        shapes.add(orbit)
        prefix = loop(initial, keep)
        path = prefix + suffix[1:]
        assert verifier.path_check(tree, 2, profile, path, initial, target) == 0
        tags = origin_states(tree, path)
        returned = tags[len(prefix)-1][1]
        assert sum(1<<v for v,m in enumerate(returned) if m > 0) == keep
        # Check all original owners on return, including those from dropped sites.
        for origin in children:
            owner = origin
            while not (keep >> owner & 1):
                owner = parent[owner]
            assert returned[owner] & (1 << origin)
        counts = [m.bit_count() for m in returned]
        packets = []
        receipts = []
        for i,(v,role,_) in enumerate(actions):
            fine = [s for s in children if suffix[i][role] >> s & 1]
            coarse = [s for s in fine if s != v]
            packets.append(counts[v])
            assert counts[v] == (sizes[v] if keep >> v & 1 else 0)
            if parent[v] == 0:
                receipts.append(counts[v])
            pushed = p1.push_between(parent, fine, coarse, [counts[s] for s in fine])
            counts = [0] * len(parent)
            for s,m in zip(coarse,pushed):
                assert m == tags[len(prefix)+i][role][s].bit_count()
                counts[s] = int(m)
        assert counts[0] == len(children)
        flows.add(tuple(packets))
        root_key = (returned[0].bit_count(),tuple(receipts))
        root_paths[root_key] = root_paths.get(root_key,0) + 1
        if all(keep >> c & 1 for c in children[0]):
            assert root_key == (1,tuple(sizes[c] for c in children[0]))
            equal_root += 1
            # Match the complete root membership and origin masks frame by frame,
            # including preparation duration and the two incoming packets.
            signature = tuple((tuple(frame[j] & 1 for j in (0,1)),
                               tuple(tag[j][0] for j in (0,1)))
                              for frame,tag in zip(path,tags))
            length = len(prefix)-1
            if length not in timed_groups:
                timed_groups[length] = [signature,0,set()]
            group = timed_groups[length]
            assert group[0] == signature
            group[1] += 1
            group[2].add(orbit)
    assert len(flows) == len(kept) and len(root_paths) == 4
    pairs = 0
    if depth <= 2:
        for a,b in product(kept,repeat=2):
            def endpoint(sequence):
                path = [initial]
                for k in sequence:
                    path += loop(initial,k)[1:]
                return origin_states(tree,path)[-1]
            assert endpoint((a,b)) == endpoint((b,a)) == endpoint((a&b,))
            assert endpoint((a,a)) == endpoint((a,))
            pairs += 1
    length = max(timed_groups,key=lambda k: timed_groups[k][1])
    if depth == 3:
        assert (len(shapes),length,timed_groups[length][1]) == (66,10,116)
    return dict(unlabeled_flow_shapes=len(shapes),matched_root_prefix_edits=length,
                matched_framewise_root_patterns=timed_groups[length][1],
                matched_framewise_unlabeled_shapes=len(timed_groups[length][2]),
                depth=depth,sites=len(children),withdrawals=len(actions),distinct_flows=len(flows),
                common_two_positive_root_receipts=equal_root,distinct_root_transcripts=len(root_paths),
                ordered_loop_pairs_checked=pairs)


def stock_return():
    tree,profile,h,(_,r,d),_,_ = fixture(8,(0,1,2,3))
    path = producer.normalize(h,tree,4,profile)
    assert verifier.path_check(tree,4,profile,path,h,verifier.model(tree,profile,4)[2]) == 0
    tags = origin_states(tree,path)
    cuts = [i for i,e in enumerate(edit_stream(path)) if e == (d,2,False)]
    a,b = cuts
    assert path[a:a+2] == path[b:b+2] and [tags[i][2][d].bit_count() for i in cuts] == [12,0]
    assert d in producer.layout(tree)[r]
    return dict(whole_call=True,precut_offsets=cuts,donor_amounts=[12,0])


if __name__ == "__main__":
    print(json.dumps(dict(controls=[audit(d) for d in (1,2,3)],stock=stock_return()),indent=2))
