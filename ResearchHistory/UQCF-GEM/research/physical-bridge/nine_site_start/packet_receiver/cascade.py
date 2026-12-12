"""Compare the archived frozen double packet with two live single-packet calls."""
from collections import Counter
from itertools import permutations
import json

from packet_test import K, MARKER, PAYLOAD, checker, mirror, packet, profile, rows_from_frame, writes


def run():
    common = mirror.preparations()[0]
    mirrored = mirror.old.prior.remap_sites(common, mirror.TRAVERSALS[1])
    starts = [rows_from_frame(frame) for frame in (common, mirrored)]
    counts = Counter()
    examples = {}
    for names in permutations(range(K)):
        decode = {new: old for old, new in enumerate(names)}
        producer_pair = [names[MARKER], names[1]]
        consumer_pair = [names[PAYLOAD], names[MARKER]]
        for index, start in enumerate(starts):
            expected_site = mirror.LEAVES[index]
            assert 1 in start[expected_site]
            for physical in mirror.TRAVERSALS:
                rows = tuple(frozenset(names[x] for x in start[i]) for i in physical)
                q = checker.covering_number(rows)
                frozen = packet(rows, [producer_pair, consumer_pair], q, kind="double_packet")
                first = packet(rows, producer_pair, q)
                second = packet(first[-1], consumer_pair, checker.covering_number(first[-1]))
                live = first + second[1:]
                assert frozen == first
                for name, path in (("one_call", frozen), ("two_calls", live)):
                    trace = [(physical[i], decode[x]) for i, x in writes(path)]
                    expected = [(expected_site, MARKER)]
                    if name == "two_calls":
                        expected.append((expected_site, PAYLOAD))
                    assert trace == expected
                    for vertex in path:
                        canonical = tuple(frozenset(decode[x] for x in vertex[physical.index(i)])
                                          for i in range(9))
                        profile(canonical)
                    key = f"{name}_prepared_label_1_at_{expected_site}"
                    counts[key] += 1
                    examples.setdefault(key, trace)
    return dict(preparations=[common, mirrored], ordered_pairs=[[MARKER, 1], [PAYLOAD, MARKER]],
                scheduling_comparisons=sum(counts.values())//2, cases=dict(counts), physical_examples=examples)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
