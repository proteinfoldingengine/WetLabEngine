"""Check the earlier 21-site paired histories with the archived v16.53 normalizer."""
from collections import Counter
from functools import lru_cache
from itertools import groupby, permutations, product
import json

from holdings_only_parent import normalize_on
from packet_remote_readout import HEADS, PARENT, replacement


@lru_cache(None)
def history(incoming, old, reverse):
    return normalize_on(replacement(incoming, old), PARENT, reverse=reverse, frames=True)


def local(path, group):
    head = HEADS[group]
    return [row for row, _ in groupby(frame[head:head+5] for frame in path)]


def main():
    totals = Counter()
    for (a,b,c,d), bits, reverse in product(permutations(range(4)), product(range(2), repeat=3),
                                            (False, True)):
        incoming, old_b, old_c = [2*g + bit for g, bit in zip((a,b,c),bits)]
        left = local(history(incoming, old_b, reverse), d)
        right = local(history(incoming, old_c, reverse), d)
        assert left[0] == right[0] and len(left)>1 and len(right)>1
        # Complement compression keeps the earliest child missing each label.
        # Every later missing child gains it in palette order. Check its first gain.
        order = list(range(4))[::(-1 if reverse else 1)]
        palette = list(range(8))[::(-1 if reverse else 1)]
        for old, seq in ((old_b,left),(old_c,right)):
            rows = replacement(incoming,old)
            predicted = [x for x in palette if x not in rows[HEADS[d]]
                         and any(x not in rows[HEADS[g]] for g in order[:order.index(d)])]
            if predicted:
                head = seq[0][0]
                changed = next(frame[0] for frame in seq if frame[0] != head)
                assert changed == head | {predicted[0]}
                totals['first_head_gains_predicted'] += 1
        if (a,b,c,d,bits,reverse) == (0,1,3,2,(0,0,0),False):
            divergence = next(i for i,(x,y) in enumerate(zip(left,right)) if x != y)
            assert divergence == 9 and left[9][0]-left[8][0] == {1} and right[9][0]-right[8][0] == {0}
        totals['paired_runs'] += 1
        totals['same_first_receiver_edit'] += left[1] == right[1]
        totals['same_full_local_sequence'] += left == right
        totals['same_local_endpoint'] += left[-1] == right[-1]
    print(json.dumps(totals, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
