"""Post-discovery order audit, keeping the two preparations matched within each pair."""
from collections import Counter
from itertools import permutations
import json
from v1653_stock_arrival_pair import base, perturbed, tree, producer, verifier, edit_stream


def run_pair(child_order, role_order):
    perm_tree = tuple(tree[i] for i in child_order)
    old_nodes, _, _ = verifier.topology(tree)
    new_nodes, _, _ = verifier.topology(perm_tree)
    forward = {0: 0}
    for position, index in enumerate(child_order):
        old = old_nodes[0][index]
        new = new_nodes[0][position]
        forward[old] = new
        forward.update(zip(old_nodes[old], new_nodes[new]))
    backward = {v: u for u, v in forward.items()}
    q = [3, 2, 2]
    k = len(role_order)
    case_end = verifier.model(perm_tree, q, k)[2]
    signatures = []
    for raw in (base, perturbed):
        state = [sum(1 << new for old, new in forward.items() if raw[j] >> old & 1) for j in role_order]
        trace = []
        path = producer.normalize(state, perm_tree, k, q, trace=trace)
        verifier.path_check(perm_tree, k, q, path, state, case_end)
        clear = next((t for t in trace if t['kind'] == 'fixed_root_clearance' and t['child'] == forward[1]), None)
        if clear is None:
            signatures.append(None)
            continue
        x, y = (role_order[clear[a]] for a in ('x', 'y'))
        edits = [(backward[v], role_order[j], gain) for v, j, gain in edit_stream(path)]
        # Earlier withdrawals of an unused x can occur; match the complete three-edit clearance.
        pos = next(i for i in range(len(edits) - 2)
                   if edits[i][0] in (2, 3) and edits[i][1:] == (y, True)
                   and edits[i + 1] == (edits[i][0], x, False) and edits[i + 2] == (1, x, False))
        held = frozenset(role_order[j] for j, m in enumerate(path[pos]) if m >> forward[1] & 1)
        leaf_support = tuple(frozenset(role_order[j] for j, m in enumerate(path[pos]) if m >> forward[v] & 1)
                             for v in (2, 3))
        receipts = [i + 1 for i, (u,v) in enumerate(zip(edits, edits[1:]))
                    if (u,v) == ((7, 1, False),(1, 1, True))]
        signatures.append((x, y, edits[pos][0], held, leaf_support, pos, receipts))
    return signatures


def main():
    counts = Counter()
    for children in permutations(range(4)):
        for roles in permutations(range(5)):
            a, b = run_pair(children, roles)
            counts['order_pairs'] += 1
            if a is None or b is None:
                continue
            counts['both_have_receiver_clearance'] += 1
            if a[0] != b[0] or a[2] != b[2] or a[4] != b[4]:
                continue
            counts['matched_first_clearance'] += 1
            if a[1] == b[1]:
                continue
            counts['different_replacement'] += 1
            if (a[:3], b[:3]) != ((2, 1, 3), (2, 3, 3)) or a[3] ^ b[3] != {1}:
                continue
            if (a[5] - 1) in a[6] and any(i > b[5] for i in b[6]):
                counts['specific_early_late_witness'] += 1
    assert counts['order_pairs'] == 2880 and counts['specific_early_late_witness'] >= 1
    print(json.dumps(dict(sorted(counts.items())), indent=2))


if __name__ == '__main__':
    main()
