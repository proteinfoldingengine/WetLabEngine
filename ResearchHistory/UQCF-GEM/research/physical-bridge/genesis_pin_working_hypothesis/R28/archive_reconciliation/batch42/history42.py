"""Retrospective Batch 42 controls. Run with Python 3 and the standard library.

All arithmetic is exact. The finite diagnostics illustrate separate assumptions.
They do not establish the infinite-history arguments or increase October counts.
For diagonal qubit effects, the two probability laws are the two diagonal entries
for the input pair |0> and |1>. A common POVM assigns both entries to each event.
"""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
import json


def check(condition, diagnostic):
    if not condition:
        raise ValueError(diagnostic)


def tv(p, q):
    for law in (p, q):
        check(sum(law.values()) == 1 and min(law.values()) >= 0, "invalid law")
    return sum((abs(p.get(k, 0) - q.get(k, 0)) for k in p.keys() | q.keys()), F(0)) / 2


def project(law, reader):
    out = defaultdict(F)
    for word, mass in law.items():
        out[reader(word)] += mass
    return dict(out)


def prefix(law, n):
    return project(law, lambda word: word[:n])


def effect_rank(p, q):
    # Real span dimension of the two-entry diagonal atom effects.
    vectors = [(p.get(k, 0), q.get(k, 0)) for k in p.keys() | q.keys()]
    a, b = next(v for v in vectors if any(v))
    return 2 if any(a*d != b*c for c, d in vectors) else 1


def blind_controls():
    # Scalar effects on every cylinder, as for an infinite fair binary history.
    n = 5
    law = {w: F(1, 2**n) for w in product((0, 1), repeat=n)}
    for j in range(n + 1):
        a = prefix(law, j)
        check(set(a.values()) == {F(1, 2**j)}, "wrong scalar effects")
        check(effect_rank(a, a) == 1 and tv(a, a) == 0, "prefix contrast")
    # Stop at the first 1 through depth five. Retain the no-stop outcome.
    stop = project(law, lambda w: 1+w.index(1) if 1 in w else 0)
    check(stop[0] == F(1, 32) and tv(stop, stop) == 0, "stopping")
    def condition(table, allowed):
        keep = {k:v for k,v in table.items() if allowed(k)}
        z = sum(keep.values())
        check(z > 0, "conditioning on a null event")
        return {k:v/z for k,v in keep.items()}
    selected = condition(stop, lambda k: 1 <= k <= 3)
    check(selected == {1:F(4,7), 2:F(2,7), 3:F(1,7)}, "selection law")
    check(tv(selected, selected) == 0, "common selection")
    # Deliberately break the common-reader premise using the external label.
    fake = tv(project(law, lambda w: 0), project(law, lambda w: 1))
    # Separate control on C direct sum C. Pure sources occupy different blocks.
    visible = tv({0:F(1)}, {1:F(1)})
    check(fake == visible == 1, "control failed")
    return dict(scalar_prefix_TV="0", no_stop_mass=str(stop[0]),
                common_selected_TV="0", external_label_TV=str(fake),
                different_central_weights_TV=str(visible))


def delayed_parity(k):
    # Source b chooses uniformly from strings of length k with parity b.
    # Independent fair bits may continue. This POVM breaks full prefix covariance.
    laws = [{}, {}]
    for w in product((0, 1), repeat=k):
        laws[sum(w) % 2][w] = F(1, 2**(k-1))
    p, q = laws
    for n in range(k):
        a, b = prefix(p, n), prefix(q, n)
        check(len(a) == 2**n and set(a.values()) == {F(1, 2**n)}, "proper prefix")
        check(tv(a, b) == 0 and effect_rank(a, b) == 1, "early detection")
        # Even every projection dropping a single coordinate agrees.
        drop = lambda w: w[:n] + w[n+1:]
        check(tv(project(p, drop), project(q, drop)) == 0, "proper subset")
        single = lambda w: w[n]
        check(project(p, single) == project(q, single) == {0:F(1,2), 1:F(1,2)},
              "one-symbol law")
    check(tv(p, q) == 1 and effect_rank(p, q) == 2, "missing parity")
    return dict(first_detection=k, TV_before="0", TV_at_detection="1",
                individual_symbol_TV="0")


def first_one(n):
    # For j >= 1, source 0 puts mass 2^-j at first 1 in slot 2j-1,
    # source 1 in slot 2j. Use all zeros after that 1.
    p, q = {}, {}
    for pos in range(1, n+1):
        w = (0,)*(pos-1) + (1,) + (0,)*(n-pos)
        (p if pos % 2 else q)[w] = F(1, 2**((pos+1)//2))
    for law in (p, q):
        law[(0,)*n] = 1 - sum(law.values())
    return p, q


def asymptotic_reading():
    # Noncovariant example. Odd/even position gives perfect full discrimination.
    # The unfinished prefix is the only overlap at any finite depth.
    chart = {}
    last = first_one(0)
    for n in range(1, 17):
        p, q = first_one(n)
        check((prefix(p,n-1), prefix(q,n-1)) == last, "inconsistent restriction")
        check(effect_rank(p,q) == 2, "fixed source detection")
        value = tv(p, q)
        check(value == 1-F(1,2**((n+1)//2)) and value < 1, "wrong finite TV")
        last = p, q
        if n in (1,2,3,5,9,15):
            chart[n] = str(value)
    return dict(first_detection=1, finite_TV=chart, full_TV="1")


def ray_control():
    # Haar ray readout for an orthogonal qubit pair. With t=|<0|u>|^2,
    # t is uniform before weighting by 2t and 2(1-t). The first binary digit
    # of t detects the whole TV difference. Endpoints have zero measure.
    p, q = {}, {}
    for j in range(2):
        lo, hi = F(j,2), F(j+1,2)
        p[j] = hi*hi - lo*lo
        q[j] = 2*(hi-lo) - p[j]
    check(p[1] == F(3,4) and q[1] == F(1,4) and tv(p,q) == F(1,2), "ray law")
    # Finite instances from the orbit of the upper hemisphere effect.
    # Rotation entries c=(1-r^2)/(1+r^2), s=2r/(1+r^2).
    orbit = set()
    for r in (F(0),F(1,3),F(1,2),F(1)):
        c, s = (1-r*r)/(1+r*r), 2*r/(1+r*r)
        a, b, d = c*c*p[1]+s*s*q[1], c*s*(p[1]-q[1]), s*s*p[1]+c*c*q[1]
        check(a+d == 1 and a*d-b*b == F(3,16), "orbit invariants")
        orbit.add((a,b,d))
    check(len(orbit) == 4, "lost orientation")
    return dict(upper_hemisphere_probabilities=[str(p[1]),str(q[1])],
                first_bit_TV=str(tv(p,q)), distinct_test_rotations=len(orbit))


if __name__ == "__main__":
    print(json.dumps(dict(blind_controls=blind_controls(),
                          parity=[delayed_parity(k) for k in (2, 4, 8)],
                          first_one=asymptotic_reading(),
                          ray=ray_control()), indent=2))
