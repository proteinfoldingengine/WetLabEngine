"""Coordinator cross-check for Batch 43.

Build trees by merging disjoint blocks. Count possible answer tables from
nested paths using inclusion-exclusion. Compare with the raw answer tables
of records43.py. This separate check assumes the classification in section 2.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations
import json
from math import comb
from pathlib import Path


@lru_cache(None)
def hierarchies(blocks):
    """Enumerate distinct vertex sets, ignoring the order of unrelated splits."""
    if len(blocks) == 1:
        return {blocks}
    results = set()
    for size in range(2, len(blocks) + 1):
        for group in combinations(blocks, size):
            combined = frozenset().union(*group)
            coarser = (blocks - set(group)) | {combined}
            for remaining in hierarchies(coarser):
                results.add(blocks | remaining)
    return results


def words(length, alphabet_size, required):
    """Count ordered words containing every one of the required symbols."""
    return sum((-1)**i * comb(required, i) * (alphabet_size-i)**length
               for i in range(required + 1))


def count_classes(n):
    trees = hierarchies(frozenset(frozenset([j]) for j in range(n)))
    root = frozenset(range(n))
    sizes = Counter()
    for tree in trees:
        for bottom in tree:
            if len(bottom) < 2:
                continue
            # Fix the smallest internal record. Only ancestors and the
            # record itself are eligible internal symbols.
            k = sum(bottom <= x for x in tree)
            required = 1 if bottom == root else 2
            for length in range(1, 5):
                # Both the universal record and bottom must occur.
                sizes[1] += words(length, k, required)
                # If present, all leaf positions share one leaf. Mark these
                # slots with a single new symbol. Each word admits exactly
                # len(bottom) assignments, one for each descendant leaf.
                sizes[len(bottom)] += words(length, k + 1, required + 1)
    return len(trees), sizes


if __name__ == '__main__':
    ref = json.loads(Path(__file__).with_name('records43.json').read_text())
    total = Counter()
    for n in (2, 3, 4):
        trees, sizes = count_classes(n)
        expected = ref['survey_by_leaf_count'][str(n)]
        if trees != expected['trees']:
            raise ValueError('tree count')
        if {str(i): v for i, v in sizes.items()} != expected['answer_classes_by_size']:
            raise ValueError('answer table count')
        if sum(i * v for i, v in sizes.items()) != expected['common_covers']:
            raise ValueError('compatible cover count')
        total.update(sizes)
    print('Classes by number of compatible assignments:', dict(sorted(total.items())))
    print('Classes:', sum(total.values()))
    print('Ambiguous classes:', sum(total.values()) - total[1])
    print('Compatible assignments:', sum(i * v for i, v in total.items()))
