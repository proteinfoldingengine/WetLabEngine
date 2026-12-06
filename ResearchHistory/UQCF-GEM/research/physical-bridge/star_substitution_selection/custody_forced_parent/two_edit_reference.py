"""Replay both order-independent anchor responses and track their original deliveries."""
from copy import deepcopy
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path
import sys

from live_reference import owners, prepare, run_worker, tree_layout
from silent_handoff import compatible, engines, masks, move


def run(root):
    producer, check, cut, verifier, gluing = engines(root)
    roles = 'xyzw'
    rows = dict(R=roles, A='xyz', U='xy', V='xy', Z='z', B='xy', C='w')
    pairs = 0
    witness = {}
    digest = sha256()
    for outer in permutations('ABC'):
        for inner in permutations('UVZ'):
            names, tree, parent = tree_layout(producer, outer, ''.join(inner))
            source = names.index('B')
            x_state = prepare(rows, names, roles, parent, cut, verifier)
            # Keep B covered while removing both original donor units.
            for z, sign in [(0, '-'), (0, '+'), (1, '-')]:
                move(x_state, parent, cut, verifier, z, source, sign)
            y_state = deepcopy(x_state)
            assert not move(y_state, parent, cut, verifier, 1, source, '+')
            midpoint = masks(y_state)
            assert check.profile_check(tree, 4, midpoint) == [2, 2]
            # Supplementary controls: all three tables already admit a common source,
            # and the original oriented substitution realizes precisely these two edits.
            assert compatible(x_state, parent, gluing) and compatible(y_state, parent, gluing)
            assert not move(y_state, parent, cut, verifier, 0, source, '-')
            assert compatible(y_state, parent, gluing)
            for old, new, old_role, new_role in [(x_state, y_state, 0, 1), (y_state, x_state, 1, 0)]:
                actual = []
                producer.replace_role(masks(old), producer.layout(tree), source, old_role, new_role, actual)
                assert actual == [midpoint, masks(new)]
            assert owners(x_state) == owners(y_state)
            assert len(owners(x_state)) == len(names) * len(roles)
            for palette in permutations(range(4)):
                pair = {}
                for retained, state, lost in [('x', x_state, 'y'), ('y', y_state, 'x')]:
                    receipt = run_worker(producer, check, cut, verifier, tree, parent, names,
                                         roles, list(palette), deepcopy(state))
                    outer_pair, outer_role = receipt['reads']['outer']
                    inner_pair, inner_role = receipt['reads']['inner']
                    assert set(outer_pair) == set('AB') and outer_role == retained
                    assert set(inner_pair) == set('UV') and inner_role == retained
                    assert all(receipt['first'][site]['role'] == lost for site in 'UV')
                    pair[retained] = receipt
                digest.update(json.dumps([names, palette, pair], sort_keys=True).encode() + b'\n')
                if names == 'RAUVZBC' and palette == tuple(range(4)):
                    witness = pair
                pairs += 1
    assert pairs == 864 and witness
    return dict(paired_presentations=pairs, complete_stock_paths=2*pairs, roles=roles,
                outer_orders=6, inner_orders=6, role_orders=24,
                changed_tip_losses_at_both_tips=pairs,
                three_compatible_source_tables=True, both_oriented_substitutions_verified=True,
                digest=digest.hexdigest(),
                example=witness)


if __name__ == '__main__':
    print(json.dumps(run(Path(sys.argv[1])), indent=2))
