"""Enumerate all site-type and label-type preserving incidence automorphisms."""
from itertools import permutations, product
from math import factorial, prod


def automorphisms(rows):
    labels = sorted(set().union(*rows.values()))
    assert len(set(rows.values())) == len(rows)
    inverse = {row: site for site, row in rows.items()}
    # Every automorphism preserves the multiset of row sizes incident to each label.
    classes = {}
    for label in labels:
        key = tuple(sorted(len(row) for row in rows.values() if label in row))
        classes.setdefault(key, []).append(label)
    blocks = list(classes.values())
    pairs = []
    for images in product(*(permutations(block) for block in blocks)):
        label_map = {j: k for block, other in zip(blocks, images) for j, k in zip(block, other)}
        transformed = {s: frozenset(label_map[j] for j in row) for s, row in rows.items()}
        if all(row in inverse for row in transformed.values()):
            pairs.append((label_map, {s: inverse[row] for s, row in transformed.items()}))

    def nontrivial_orbits(domain, maps):
        all_orbits = {tuple(sorted({mapping[s] for mapping in maps})) for s in domain}
        return sorted(orbit for orbit in all_orbits if len(orbit) > 1)

    return dict(label_permutations_tested=prod(factorial(len(block)) for block in blocks),
                group_order=len(pairs), moved_label_orbits=nontrivial_orbits(labels, [p[0] for p in pairs]),
                moved_site_orbits=nontrivial_orbits(rows, [p[1] for p in pairs]))
