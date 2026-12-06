"""Probe histories with a common membership endpoint using the original binary worker."""
from itertools import product
from math import comb
import json

from descendant_delivery import EXACT, producer, verifier
from forced_pruning import ATOM


def prepare(bits, incidences):
    ancestry = (-1, 0, 0)
    views = [(0, 1, 2)] * 4
    owners = [[1, 2, 4] for _ in views]
    for index, (site, role) in enumerate(incidences):
        if not bits >> index & 1:
            continue
        cut = ATOM.atomic(ancestry, views, role, site)
        coarse = cut["after"][role]
        exact = EXACT.push_between(ancestry, views[role], coarse, owners[role])
        restored = [0, 0, 0]
        for i, value in zip(coarse, exact):
            restored[i] = int(value)
        owners[role] = restored
        assert tuple(cut["before"][role]) == views[role] and set(coarse) | {site} == set(views[role])
        # Restoration takes the inverse membership edit and extends the lost
        # coordinate by zero. The next operation sees the original full table.
    return owners


def probe(owners, site, role):
    tree = ((), ())
    order = (3, role, *(z for z in range(3) if z != role))
    sites = (0, site, 3-site)
    start = [7] * 4
    q = verifier.profile_check(tree, 4, start)
    _, _, end = verifier.model(tree, q, 4)
    path = producer.normalize(start, tree, 4, q)
    verifier.path_check(tree, 4, q, path, start, end)
    first = path[1]
    local_role, = [j for j in range(4) if start[j] != first[j]]
    delta = start[local_role] ^ first[local_role]
    assert order[local_role] == role and delta == 2 and sites[1] == site
    fine = (0, 1, 2)
    coarse = [i for i in fine if first[local_role] >> i & 1]
    actual = EXACT.push_between((-1, 0, 0), fine, coarse, [owners[role][i] for i in sites])
    increase = int(actual[0]).bit_count() - owners[role][0].bit_count()
    return increase, tuple(tuple(s) for s in path)


def run():
    incidences = tuple(product((1, 2), range(3)))
    buckets = {}
    stock_paths = {}
    records = []
    for bits in range(1 << len(incidences)):
        owners = prepare(bits, incidences)
        prior = tuple(row[0].bit_count() for row in owners)
        assert sum(prior) == 4 + bits.bit_count()
        signature = []
        for i, coordinate in enumerate(incidences):
            extra, path = probe(owners, *coordinate)
            assert stock_paths.setdefault(coordinate, path) == path
            assert extra == 1 - ((bits >> i) & 1)
            signature.append(extra)
        signature = tuple(signature)
        buckets.setdefault(sum(prior), set()).add(signature)
        records.append((prior, signature))
    for total, signatures in buckets.items():
        assert len(signatures) == comb(len(incidences), total-4)
    l, r = records[1], records[1 << 3]
    assert l[0] == r[0] and (l[1][0], r[1][0]) == (0,1)
    return dict(probes=incidences, histories=len(records), verified_calls=len(records)*len(incidences),
                distinct_signatures=len({s for _,s in records}),
                signatures_at_each_root_total={k:len(v) for k,v in buckets.items()},
                equal_role_total_control=dict(priors=[l[0],r[0]], next_cut=incidences[0],
                                              next_receipts=[l[1][0],r[1][0]]))


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
