"""Replay the registered two-branch example and audit edge crossings by original identity."""
import json
from pathlib import Path
import sys

from silent_repair_case25 import pinned


def reproduce(root):
    producer = pinned(root, 'membership', 'v16.52-recursive-ternary-composition/producer.py',
                      '90108c926299ca7cb66dca6acc4530bafcdb4a7e')
    sys.path.insert(0,str(Path(producer.__file__).parent))
    check = pinned(root, 'membership_check', 'v16.52-recursive-ternary-composition/verifier.py',
                   '93fb1a7f40e304fc8fd05767a086b912cf4288a6')
    atomic = pinned(root, 'atomic', 'v16.26-consistency-increment-law/engine.py',
                    'c10ac57f988a439144e21898bd2b33ece0838a9b')
    verifier = pinned(root, 'atomic_check', 'v16.26-consistency-increment-law/verify.py',
                      '91cd1e507e955683e744fbdbb0745cac19d66cb3')
    overlap = pinned(root, 'gluing', 'v16.23-overlap-descent/engine.py',
                     'b18f52109ccff9c7dc77542d3b8f3e5d5989102a')
    tree = (((), ()), ((), ()))
    children = producer.layout(tree)
    parents = tuple(next((u for u, row in enumerate(children) if v in row), -1)
                    for v in range(len(children)))
    x, y = 0, 1

    def masks(state):
        return [sum(1 << v for v in sites) for sites in state]

    def execute(path, state):
        transfers = []
        for role, v, sign in path:
            view = state[role]
            if sign == '+':
                assert v not in view and parents[v] in view
                view[v] = []
                continue
            assert sign == '-'
            receipt = atomic.atomic(parents, [tuple(sorted(s)) for s in state], role, v)
            verifier.verify_atomic(receipt)
            packet = view.pop(v)
            view[parents[v]].extend(packet)
            if packet:
                transfers.append([role, v, parents[v], sorted(packet)])
        return transfers

    def common(state):
        views = [tuple(sorted(s)) for s in state]
        grades = [tuple(len(s[v]) for v in view) for s, view in zip(state, views)]
        try:
            source = overlap.glue(parents, *views, *grades, positive=True)
        except ValueError:
            return None
        assert all(overlap.push(parents, tuple(range(7)), v, source) == g for v,g in zip(views,grades))
        return list(map(int, source))

    results = []
    for branch in children[0]:
        def checkpoint():
            state = [{v: [v] for v in range(7)} for role in (x,y)]
            tips = children[branch]
            removals = [(x,v,'-') for v in [*tips,branch]]
            gains = [(x,v,'+') for v in [branch,*tips]]
            clear = [(y,v,'-') for v in range(7) if not children[v]]
            execute(removals+gains+clear,state)
            assert common(state) is None
            return state

        start = masks(checkpoint())
        assert start == [127,19]
        expected = [y,branch,0,sorted([branch,*children[branch]])]
        two = [(y,branch,'-'), (y,branch,'+')]
        both = [(y,v,sign) for v in children[0] for sign in ('-','+')]
        # Empty x can be withdrawn if it has no endpoint obligation.
        detour = ([(y,v,'+') for v in children[branch]]
                  + [(x,v,'-') for v in [*children[branch],branch]])
        variants = {}
        for name, word in [('closed',two),('silent',detour),('extra',both)]:
            state = checkpoint()
            if name=='extra':
                # Also empty x on the initially untouched sibling; otherwise the extra y cut conflicts there.
                other = next(v for v in children[0] if v!=branch)
                order = [*children[other],other]
                # The y tips there are absent; briefly restore them to cover the x deletions.
                word = ([(y,v,'+') for v in children[other]] + [(x,v,'-') for v in order]
                        + [(x,v,'+') for v in reversed(order)] + [(y,v,'-') for v in children[other]] + word)
            packets = execute(word,state)
            source = common(state)
            assert source is not None
            assert (masks(state)==start) == (name!='silent')
            assert (branch in state[x]) == (name!='silent')
            assert (expected in packets) == (name!='silent')
            if name=='closed':
                assert packets==[expected]
            if name=='silent':
                assert not packets
            variants[name]=dict(end=masks(state), source=source, packets=packets)
        native = []
        for palette in ([x,y],[y,x]):
            profile = check.profile_check(tree,2,start)
            canonical = check.model(tree,profile,2)[2]
            path = producer.normalize(start,tree,2,profile,palette)
            check.path_check(tree,2,profile,path,start,[canonical[palette.index(z)] for z in (x,y)])
            state = checkpoint()
            packets = []
            for before,after in zip(path,path[1:]):
                role, = [z for z in (x,y) if before[z]!=after[z]]
                change = before[role]^after[role]
                assert change.bit_count()==1
                packets += execute([(role,change.bit_length()-1,'+' if change&after[role] else '-')],state)
                assert masks(state)==after
            source = common(state)
            assert source is not None
            empty_role_returns = branch in state[x]
            assert empty_role_returns == (palette[0] == x)
            assert (expected in packets) == empty_role_returns
            if empty_role_returns:
                assert [e[:3] for e in packets] == [[y,1,0],[y,4,0]]
            else:
                assert all(e[0] == x for e in packets)
            native.append(dict(palette=palette,end=path[-1],source=source,
                               empty_role_returns=branch in state[x],packet_crossed=expected in packets,
                               packets=packets,path=path))
        results.append(dict(branch=branch,start=start,controls=variants,native=native))
    for first,second in zip(results[0]['native'],results[1]['native']):
        assert first['path']==second['path']
    return results


if __name__ == '__main__':
    print(json.dumps(reproduce(Path(sys.argv[1])),indent=2))
