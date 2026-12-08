"""Post-registration check of the protected subset cone, including tied menus."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement, product
import json

from check import RECEIVER, SOURCE, bits, inputs, losses, toggle


@cache
def descendants(rows):
    states = {rows}
    for event in losses(rows):
        states.update(descendants(toggle(rows, *event)))
    return frozenset(states)


def check_size(k, n):
    palette = (1 << k) - 1
    proper = range(1, palette)
    counts = Counter()
    for source, receiver in product(proper, repeat=2):
        for others in combinations_with_replacement(proper, n-2):
            left = (source, receiver, *others)
            for bit in bits(palette ^ source):
                right = toggle(left, SOURCE, bit)
                if right[SOURCE] == palette or inputs(left, RECEIVER) != inputs(right, RECEIVER):
                    continue
                lm, rm = losses(left), losses(right)
                if bool(lm) == bool(rm):
                    continue
                quiet, moving = (right, left) if lm else (left, right)
                cone = [i for i, r in enumerate(quiet) if r & receiver == r]
                assert all(quiet[i] == moving[i] for i in cone)
                for i in cone:
                    if quiet[i].bit_count() > 1:
                        for b in bits(quiet[i]):
                            assert any(j != i and quiet[j] & quiet[i] == quiet[j] and quiet[j] & b for j in cone)
                counts["eligible_pairs"] += 1
                counts["initial_ties"] += len(losses(moving)) > 1
                for state in descendants(moving):
                    assert all(state[i] == quiet[i] for i in cone)
                    assert all(i not in cone for i, _ in losses(state))
                    counts["pair_reachable_state_checks_including_start"] += 1
    return {"labels": k, "nonroot_sites": n, **counts}


if __name__ == "__main__":
    print(json.dumps([check_size(k,n) for k,n in product((3,4), repeat=2)], sort_keys=True, indent=2))
