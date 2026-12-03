"""Run the signed gain control on the exact distant-tip family."""
from pathlib import Path
import json
import sys

from first_anchor_input import edits
from silent_repair_case25 import pinned


def engines(root):
    sub = 'v16.52-recursive-ternary-composition/'
    producer = pinned(root, 'producer', sub + 'producer.py', '90108c926299ca7cb66dca6acc4530bafcdb4a7e')
    sys.path.insert(0, str(root / 'ResearchHistory/UQCF-GEM/demos' / sub))
    check = pinned(root, 'verifier', sub + 'verifier.py', '93fb1a7f40e304fc8fd05767a086b912cf4288a6')
    cut = pinned(root, 'cut', 'v16.26-consistency-increment-law/engine.py',
                 'c10ac57f988a439144e21898bd2b33ece0838a9b')
    verifier = pinned(root, 'cut_check', 'v16.26-consistency-increment-law/verify.py',
                      '91cd1e507e955683e744fbdbb0745cac19d66cb3')
    glue = pinned(root, 'glue', 'v16.23-overlap-descent/engine.py',
                  'b18f52109ccff9c7dc77542d3b8f3e5d5989102a')
    return producer, check, cut, verifier, glue


def move(state, parent, cut, verifier, role, site, sign):
    row = state[role]
    if sign == '+':
        assert site not in row and parent[site] in row
        row[site] = []
        return []
    assert sign == '-'
    receipt = cut.atomic(parent, [tuple(sorted(r)) for r in state], role, site)
    verifier.verify_atomic(receipt)
    units = row.pop(site)
    row[parent[site]].extend(units)
    return sorted(units)


def masks(state):
    return [sum(1 << site for site in row) for row in state]


def compatible(state, parent, glue):
    views = [tuple(sorted(row)) for row in state]
    grades = [tuple(len(row[v]) for v in view) for row, view in zip(state, views)]
    try:
        common = glue.glue_many(parent, views, grades, positive=True)
    except ValueError:
        return False
    union = tuple(sorted(set.union(*map(set, views))))
    assert all(glue.push(parent, union, view, common) == grade for view, grade in zip(views, grades))
    return True


def prepare_comb(parent, top, tip, tip_holder, cut, verifier):
    sites = range(len(parent))
    state = [{i: [i] for i in sites} for _ in (0, 1)]
    # Restore x before trimming y so the union stays covered.
    for role, keep in [(0, {0}), (1, {0, top})]:
        for i in reversed(sites):
            if i not in keep:
                move(state, parent, cut, verifier, role, i, '-')
        for i in sites:
            if i not in keep and not (i == tip and role == 1 and tip_holder == 0):
                move(state, parent, cut, verifier, role, i, '+')
    if tip_holder == 1:
        assert not move(state, parent, cut, verifier, 0, tip, '-')
    return state


def run(root):
    producer, check, cut, verifier, glue = engines(root)
    records = []
    for distance in (1, 2, 4, 8):
        spine = ()
        for _ in range(distance):
            spine = (spine, ())
        tree = (spine, ())
        children = producer.layout(tree)
        parent = tuple(next((i for i, cs in enumerate(children) if v in cs), -1)
                       for v in range(len(children)))
        top = children[0][0]
        tip = top
        while children[tip]:
            tip = children[tip][0]
        subtree = producer.vertices(children, top)
        assert len(subtree) == 2 * distance + 1
        for tip_holder in (0, 1):
            state = prepare_comb(parent, top, tip, tip_holder, cut, verifier)
            assert not compatible(state, parent, glue) and sorted(state[1][top]) == sorted(subtree)
            minimum_gains = int(tip_holder == 0)
            if minimum_gains:
                move(state, parent, cut, verifier, 1, tip, '+')
            losses = 0
            for site in reversed(subtree):
                if site in state[0]:
                    assert not move(state, parent, cut, verifier, 0, site, '-')
                    losses += 1
            assert losses == len(subtree) - tip_holder and compatible(state, parent, glue)
            workers = []
            for order in ([0, 1], [1, 0]):
                state = prepare_comb(parent, top, tip, tip_holder, cut, verifier)
                start = masks(state)
                ranks = check.profile_check(tree, 2, start)
                assert ranks == [1] * len(ranks)
                path = producer.normalize(start, tree, 2, ranks, order)
                end = check.model(tree, ranks, 2)[2]
                peaks = check.path_check(tree, 2, ranks, path, start, [end[order.index(i)] for i in range(2)])
                gains, transfers = [], []
                for role, site, sign in edits(path):
                    packet = move(state, parent, cut, verifier, role, site, sign)
                    if sign == '+':
                        gains.append([role, site])
                    if packet:
                        transfers.append([role, site, packet])
                assert gains == [[1 - tip_holder, tip]]
                assert transfers == ([[1, top, sorted(subtree)]] if order[0] == 0 else [])
                assert compatible(state, parent, glue) and peaks[0] == 0
                workers.append(dict(first_role=order[0], gains=gains, packets=transfers, steps=len(path)-1))
            records.append(dict(distance=distance, sites=len(children), tip=tip, tip_holder=tip_holder,
                                minimum_silent_gains=minimum_gains, minimum_silent_losses=losses, stock=workers))
    return records


if __name__ == '__main__':
    print(json.dumps(run(Path(sys.argv[1])), indent=2))
