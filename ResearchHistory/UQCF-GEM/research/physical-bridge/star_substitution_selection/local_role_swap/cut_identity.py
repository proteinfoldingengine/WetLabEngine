"""Check which original units can cross a legal one-site cut on a fixed tree."""
import json
from collections import Counter

from archive_test import cases, verifier
from reader import token_replay
from symmetry import originals


def subtree_masks(children):
    masks = {}

    def visit(site):
        mask = 1 << site
        for child in children[site]:
            mask |= visit(child)
        masks[site] = mask
        return mask

    visit(0)
    return masks


def inspect(path, children, parents, counts):
    # Each bit identifies the initial site of one original of this label.
    owned = [[(1 << v) & support for v in children] for support in path[0]]
    below = subtree_masks(children)
    for before, after in zip(path, path[1:]):
        label, = (j for j, (a, b) in enumerate(zip(before, after)) if a != b)
        changed = before[label] ^ after[label]
        assert changed.bit_count() == 1
        if after[label] > before[label]:
            continue
        u = changed.bit_length() - 1
        p = parents[u]
        counts['legal_losses'] += 1
        assert before[label] & below[u] == changed
        at_source = owned[label][u]
        at_parent = owned[label][p]
        if at_parent:
            counts['positive_parent_prior'] += 1
            assert at_parent & (1 << p)
            assert at_source == (path[0][label] & below[u]) & ~at_parent
        else:
            counts['zero_parent_prior'] += 1
            assert at_source == 0
        owned[label][p] |= at_source
        owned[label][u] = 0


def control():
    tree = verifier.B
    children, parents, _ = verifier.topology(tree)
    start = [7, 7]
    end = [5, 7]
    arms = {}
    for previous_loss in (1, 2):
        path = [start, [7 ^ (1 << previous_loss), 7], start, end]
        assert verifier.path_check(tree, 2, [1], path, start, end) == [0, 0, 0]
        origin, trajectory = token_replay(path, parents)
        before = trajectory[-2]
        parent_prior = [[v for (j, v), owner in zip(origin, before) if owner == 0 and j == label]
                        for label in range(2)]
        amounts = originals(path, 2, 0, 1, children, parents)
        assert amounts[1] == len(parent_prior[0])
        arms[previous_loss] = dict(parent_original_site_ids_by_label=parent_prior,
                                   all_parent_grades=list(map(len, parent_prior)),
                                   sent_prior_posterior=amounts)
    assert arms[1]['all_parent_grades'] == arms[2]['all_parent_grades'] == [2, 1]
    assert arms[1]['sent_prior_posterior'] == [0, 2, 2]
    assert arms[2]['sent_prior_posterior'] == [1, 2, 3]
    return arms


if __name__ == '__main__':
    counts = Counter()
    for case in cases():
        children, parents, _ = verifier.cached_topology(verifier.SHAPES[case['spec']['tree']])
        inspect(case['path'], children, parents, counts)
        counts['stock_runs'] += 1
    print(json.dumps(dict(stock=counts, supplied_two_leaf_control=control()), indent=2, sort_keys=True))
