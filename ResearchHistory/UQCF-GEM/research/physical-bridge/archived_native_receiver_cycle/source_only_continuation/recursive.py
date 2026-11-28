"""Observe the actual receiver call boundaries in a pair of enclosing stock runs."""
import json
import sys
from itertools import permutations
from unittest.mock import patch

from replay import fixture, layout, physical_edits, producer, verifier
from width_selected_destination import leaf, run


def preparation(order, marker, reverse):
    local, base = fixture('A', order)
    supports = {}

    def rename(tree, prefix):
        name, children = tree
        supports[prefix + name] = base[name]
        return prefix + name, tuple(rename(child, prefix) for child in children)

    tree = 'C', tuple(rename(local, prefix) for prefix in ('0', '1'))
    supports['C'] = tuple(range(8))
    for spare, anchor in enumerate((0, 1, 2, marker, 4), 8):
        parent, selector, extra = (str(spare) + suffix for suffix in ('P', 'M', 'U'))
        children = (leaf(selector), tree, leaf(extra))
        tree = parent, children[::-1] if reverse else children
        supports.update({parent: tuple(range(spare + 1)), selector: (anchor,), extra: (spare,)})
    return tree, supports


def project(mask, indices):
    return sum(((mask >> index) & 1) << bit for bit, index in enumerate(indices))


def trace(order, marker, reverse):
    tree, supports = preparation(order, marker, reverse)
    _, names = layout(tree)
    physical = list(reversed(range(13))) if reverse else list(range(13))
    stack, events = [], []
    original = producer.normalize

    def record(state, shape, width, ranks, *args, **kwargs):
        if stack:
            parent_start, parent_labels, parent_places = stack[-1]
            caller = sys._getframe(1).f_locals
            start = parent_start + len(caller['path']) - 1
            labels = [parent_labels[j] for j in caller['labels']]
            places = [parent_places[j] for j in caller['vs']]
        else:
            start, labels, places = 0, physical, list(range(len(names)))
        stack.append((start, labels, places))
        try:
            path = original(state, shape, width, ranks, *args, **kwargs)
        finally:
            stack.pop()
        root = names[places[0]]
        if root in ('0A', '1A'):
            events.append((root, start, labels, places, tuple(ranks), path))
        return path

    with patch.object(producer, 'normalize', record):
        _, whole = run(producer, verifier, tree, supports, physical)
    if ''.join(order) == 'SABU':
        _, uninstrumented = run(producer, verifier, tree, supports, physical)
        assert whole == uninstrumented

    calls = {}
    for root, start, labels, places, ranks, path in events:
        for offset, frame in enumerate(path):
            for j, label in enumerate(labels):
                mask = whole[start + offset][physical.index(label)]
                assert frame[j] == project(mask, places)
        interior = sum(1 << p for p in places[1:])
        state = tuple(whole[start])
        exterior = tuple(mask & ~interior for mask in state)
        word = physical_edits(path, [names[j] for j in places], labels)
        visit = 1 + sum(name == root for name, _ in calls)
        calls[root, visit] = ((tuple(labels), ranks), exterior, state, word, start)
    assert set(calls) == {(root, visit) for root in ('0A', '1A') for visit in (1, 2)}
    return names, physical, whole[0], calls


def crossed_calls(order, root, names, physical, states, commands, observed):
    """Apply both observed priorities to both saved receiver states."""
    local_tree, _ = fixture('A', order)
    receiver = next(child for child in local_tree[1] if child[0] == 'A')
    shape, short_names = layout(receiver)
    local_names = [root[:-1] + name for name in short_names]
    indices = [names.index(name) for name in local_names]
    words = []
    for state in states:
        row = []
        for labels, ranks in commands:
            local = [project(state[physical.index(label)], indices) for label in labels]
            profile = list(ranks)
            path = producer.normalize(local, shape, len(labels), profile)
            verifier.path_check(shape, len(labels), profile, path, local,
                                verifier.model(shape, profile, len(labels))[2])
            row.append(physical_edits(path, local_names, labels))
        words.append(row)
    assert words[0][0] == observed[0] and words[1][1] == observed[1]
    return dict(lengths=[[len(word) for word in row] for row in words],
                same_word_with_command_fixed=[words[0][j] == words[1][j] for j in (0, 1)])


def differences(names, first, second):
    return [name for i, name in enumerate(names)
            if any((a ^ b) & (1 << i) for a, b in zip(first, second))]


def compare(order, reverse, left=3, right=6):
    names, physical, initial, first = trace(order, left, reverse)
    _, _, other_initial, second = trace(order, right, reverse)
    assert differences(names, initial, other_initial) == ['11M']
    out = []
    swap = {left: right, right: left}
    for key in first:
        root, visit = key
        cmd, exterior, state, word, frame = first[key]
        cmd2, exterior2, state2, word2, frame2 = second[key]
        receiver_mask = sum(1 << i for i, name in enumerate(names) if name.startswith(root))
        same_receiver = all(((a ^ b) & receiver_mask) == 0 for a, b in zip(state, state2))
        cross = None
        if visit == 2 and set(cmd[0]) == set(cmd2[0]) and cmd[1] == cmd2[1]:
            cross = crossed_calls(order, root, names, physical, [state, state2],
                                  [cmd, cmd2], [word, word2])
        swapped = [(n, swap.get(label, label), gain) for n, label, gain in word]
        reference = key == ('0A', 2) and ''.join(order) == 'SABU'
        out.append(dict(
            crossed=cross, receiver=root, call=visit, frames=[frame, frame2],
            same_command=cmd == cmd2, same_receiver=same_receiver, commands=[cmd, cmd2],
            same_exterior=exterior == exterior2,
            exterior_differences=differences(names, exterior, exterior2),
            word_lengths=[len(word), len(word2)], same_word=word == word2,
            same_after_label_swap=swapped == word2,
            reference_words=[word, word2] if reference else None,
        ))
    return dict(order=''.join(order), reverse=reverse, markers=[left, right], calls=out)


if __name__ == '__main__':
    for order in permutations('SABU'):
        for reverse in (False, True):
            print(json.dumps(compare(order, reverse, *map(int, sys.argv[1:]))), flush=True)
