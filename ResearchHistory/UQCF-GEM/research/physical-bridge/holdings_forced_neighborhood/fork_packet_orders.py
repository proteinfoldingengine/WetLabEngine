"""Independent brute-force check of every relevant ranking, using NumPy batches."""
from itertools import islice, permutations
from math import factorial
import json
from pathlib import Path

import numpy as np

from fork_record import with_extra


def minimal_masks(rows):
    covers = [tuple(i for i in range(12) if bits & (1 << i)) for bits in range(1,4096)
              if all(any(bits & (1 << i) for i in row) for row in rows)]
    minimum = min(map(len,covers))
    return [cover for cover in covers if len(cover) == minimum]


def enumerate_all(marker):
    families = [minimal_masks(with_extra((marker, tag))) for tag in (10,11)]
    labels = sorted(set().union(*families[0], *families[1]))
    indexed = [np.array([[labels.index(x) for x in c] for c in cs]) for cs in families]
    labels = np.array(labels)
    k = len(labels)
    priorities = permutations(range(k))
    different, only_one, tested = 0, 0, 0
    while batch := list(islice(priorities,16384)):
        ranks = np.array(batch, dtype=np.int16)
        weights = 1 << (k-1-ranks)
        answers = []
        for candidates in indexed:
            # Each distinct set has a different binary score under a total order.
            scores = weights[:,candidates].sum(axis=2)
            best = candidates[scores.argmax(axis=1)]
            positions = np.take_along_axis(ranks,best,axis=1)
            ordered = np.take_along_axis(best,positions.argsort(axis=1),axis=1)
            source, target = labels[ordered[:,-2]], labels[ordered[:,-1]]
            answers.append(np.where((source<=1)&(target>1),target,-1))
        a,b = answers
        different += np.count_nonzero(a!=b)
        only_one += np.count_nonzero((a==-1)!=(b==-1))
        tested += len(batch)
    assert tested == factorial(k)
    scale = factorial(12) // tested
    return dict(active_labels=k, equal_X=(tested-different)*scale, gain_vs_no_gain=only_one*scale,
                total=tested*scale, two_different_gains=(different-only_one)*scale)


if __name__ == '__main__':
    expected = json.loads(Path(__file__).with_name('fork_packet_expected.json').read_text())
    for marker in (2,5):
        counts = enumerate_all(marker)
        assert counts == expected[str(marker)]['all_orders']
        print(marker, counts)
