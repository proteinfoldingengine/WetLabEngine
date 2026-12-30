"""Exact checks of a single final phase slip, on the occupied quiet-x sector.

No files or third-party packages are needed. Check carrier and record columns
directly, then sum the full symmetric projection in occupation-number bins.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import factorial
import json

checks = 0


def check(got, target):
    global checks
    if got != target:
        raise AssertionError((got, target))
    checks += 1


def pattern(word):
    names = {}
    return tuple(names.setdefault(i, len(names)) for i in word)


def enumerate_columns(n):
    # Write rows in (z,x) coordinates, with factor 1/2 suppressed per use.
    # K0 leaves z as z, K2 is zero on this plane. Both are outside occupancy.
    paths = [((), 0, 1)]
    for _ in range(n):
        paths = [(w + (j,), a, b) for w, z, x in paths if x
                 for j, a, b in ((1, x, x), (3, -x, 0), (4, 0, x))]
    return paths


def symmetric_mass(n, terms, cosine):
    # Phases on 1,3 are zero and 4 carries exp(i delta). In either carrier
    # column, phase on tag 3 cannot affect a bin containing a tag 3, since
    # only the last position can carry 3, and only in the z column.
    bins = defaultdict(lambda: [0, 0])
    for w, v in terms:
        counts = tuple(w.count(j) for j in (1, 3, 4))
        bins[counts][int(w[-1] == 4)] += v
    mass = F()
    for ns, (a, b) in bins.items():
        size = factorial(n)
        for k in ns:
            size //= factorial(k)
        mass += (a*a + b*b + 2*a*b*cosine) / F(size * 2**n)
    return mass


def compare(n):
    paths = enumerate_columns(n)
    settled = [(w, z) for w, z, x in paths if z]
    continued = [(w, x) for w, z, x in paths if x]
    for terms in (settled, continued):
        check(sum(F(v*v, 4**n) for w, v in terms), F(1, 2**n))
    a = Counter(pattern(w) for w, v in settled)
    b = Counter(pattern(w) for w, v in continued)
    keys = set(a) | set(b)
    # The optimal monotone rule is checked directly against every pattern.
    check({k for k in keys if a[k] > b[k]},
          {k for k in keys if k[-1] not in k[:-1]})
    tv = F(sum(abs(a[k] - b[k]) for k in keys), 2**(n+1))
    check(tv, F(1, 2) - F(1, 2**n))
    cert = {k for k in keys if a[k] and not b[k]}
    check(cert, {k for k in keys if len(set(k)) == 3})
    yield_labels = F(sum(a[k] for k in cert), 4**n)
    check(yield_labels, (1-F(4, 2**n)) / (2**(n+1)))
    c = F(n-1, n)
    for cos in map(F, (1, '1/2', 0, '-1/2', -1)):
        zs = 1 - symmetric_mass(n, settled, cos)
        xs = 1 - symmetric_mass(n, continued, cos)
        check(zs, c*F(3, 4))
        check(xs, c*(1-cos)/2)
        # Uniform average over a common frame. The averaged projector of a
        # repeated ray on k qutrits has support of dimension (k+1)(k+2)/2.
        ds = (n+1)*(n+2)//2
        total = 3*n*(n+1)//2
        for overlap2, outside in ((F(1, 4), zs), ((1+cos)/2, xs)):
            remain = (1-overlap2)/2
            check(remain * F(total-ds, total//3), outside)
            check((overlap2-remain) + remain * F(ds, total//3), 1-outside)
        if cos == F(-1, 2):
            check(zs, xs)
        if cos != 1:
            check(0 < xs < 1, True)
    return dict(writes=n, occupied_mass=str(F(2, 2**n)),
                aligned_accuracy=str((1 + c*F(3, 4))/2),
                aligned_absolute_certificate=str(c*F(3, 4)/2**n),
                last_slip_bound_120_degrees_accuracy='1/2',
                label_equality_accuracy=str((1+tv)/2),
                label_equality_occupied_absolute_certificate=str(yield_labels))


rows = [compare(n) for n in range(2, 11)]
check(rows[1]['label_equality_accuracy'], '11/16')
check(rows[1]['label_equality_occupied_absolute_certificate'], '1/32')
check(rows[0]['aligned_absolute_certificate'], '3/32')
check(rows[1]['aligned_absolute_certificate'], '1/16')
print(json.dumps(dict(checks=checks, arithmetic='integer and rational',
                      conditioned_on='all records occupied except absolute yields',
                      rows=rows), indent=2))
