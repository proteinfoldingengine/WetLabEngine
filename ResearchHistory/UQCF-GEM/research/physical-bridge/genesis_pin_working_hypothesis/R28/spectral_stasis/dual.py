"""Independent integer check of the two-class obstruction. Python standard library."""
from itertools import combinations, product
from math import gcd
from pathlib import Path

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled")

names = "haybz"
cuts = {"0" + "".join(bits) for bits in product("01", repeat=4)} - {"00000"}
assert len(cuts) == 15

# In each column k list the four incident edge weights, in 90ths.
# No diagonal is used. Construct the label-pair graph one witness at a time.
stars = {
    "h": dict(a=72, y=45, b=30, z=30),
    "a": dict(h=72, y=36, b=30, z=30),
    "y": dict(h=45, a=36, b=30, z=30),
    "b": dict(h=30, a=30, y=30, z=10),
    "z": dict(h=30, a=30, y=30, b=10),
}


def angular_sign(p, q):
    """Compare sin^2 of the angle difference with 2/27, exactly."""
    # 8100 sin^2 = (sqrt(u) - sqrt(v))^2. Check sign before squaring.
    u, v = p * (90 - q), q * (90 - p)
    s = u + v - 600  # 8100 * 2/27 = 600
    if s < 0:
        return -1
    d = s * s - 4 * u * v
    return (d > 0) - (d < 0)


assert angular_sign(30, 10) == 0
assert angular_sign(10, 10) < 0 and angular_sign(72, 45) > 0
gaps, angles, expected = {}, {}, {}
for k, neighbors in stars.items():
    assert set(neighbors) == set(names) - {k}
    for i, j in combinations(sorted(neighbors, key=names.index), 2):
        p, q = neighbors[i], neighbors[j]
        assert (p, q) == (stars[i][k], stars[j][k])
        cost = abs(p - q)
        edge = i + j
        gaps.setdefault(edge, {})[k] = cost
        angles.setdefault(edge, {})[k] = angular_sign(p, q)
        g = gcd(cost, 90)
        for mask in cuts:
            if mask[names.index(i)] == mask[names.index(j)]:
                expected[mask, i, j, k] = (str(cost // g), str(90 // g))

assert len(gaps) == 10 and all(len(row) == 3 for row in gaps.values())
assert len(expected) == 10 * 3 * 7 == 210


def validate(raw):
    if not raw.endswith(b"\n") or b"\r" in raw:
        raise ValueError("Expected LF-terminated records")
    seen = set()
    for line in raw[:-1].decode("ascii").split("\n"):
        mask, i, j, k, n, d = line.split("|")
        key = mask, i, j, k
        if key in seen or expected.get(key) != (n, d):
            raise ValueError("Duplicate or incorrect record: " + line)
        seen.add(key)
    if seen != set(expected):
        raise ValueError("Incomplete record set")


raw = Path(__file__).with_name("records.psv").read_bytes()
validate(raw)
lines = raw[:-1].split(b"\n")
validate(b"\n".join(reversed(lines)) + b"\n")
first = b"00111|h|a|y|1|10\n"
assert first in raw
for bad in (raw.replace(first, b""), raw + first,
            raw.replace(first, b"00111|y|b|z|2|9\n"),   # substitute another valid row
            raw.replace(first, b"00111|h|a|y|1|9\n"),   # wrong value
            raw.replace(first, b"00111|h|a|y|2|20\n"),  # noncanonical fraction
            raw.replace(first, b"00111|h|y|a|2|5\n"),   # cross-class comparison
            raw.replace(first, b"11000|h|a|y|1|10\n"),  # noncanonical cut
            raw.replace(first, b"00111|h|a|a|1|10\n")): # invalid witness
    try:
        validate(bad)
    except ValueError:
        continue
    raise AssertionError("Accepted a bad record set")
print("PASS 210 exact records, order reversal, eight rejecting controls.")


def proper(edges):
    # Every edge above the proposed maximum must cross the cut.
    return {m for m in cuts if all(m[names.index(i)] != m[names.index(j)]
                                   for i, j in edges)}


peak = {ij: max(row.values()) for ij, row in gaps.items()}
assert peak == dict(ha=9, hy=36, hb=42, hz=42, ay=27, ab=42, az=42,
                    yb=20, yz=20, bz=0)
for table, target in ((gaps, 20), (angles, 0)):
    strict = {ij for ij, row in table.items() if max(row.values()) > target}
    weak = {ij for ij, row in table.items() if max(row.values()) >= target}
    assert strict == {i + j for i in "ha" for j in "ybz"}
    assert weak == strict | {"yb", "yz"}
    assert {"hy", "hb", "yb"} <= weak  # odd cycle prevents a smaller maximum
    assert not proper(weak)
    assert proper(strict) == {"00111"}
    assert {(ij, k) for ij, row in table.items() for k, val in row.items()
            if ij not in strict and val == target} == {("yb", "z"), ("yz", "b")}
print("PASS odd cycle h,y,b. Unique optimal cut 00111 for both bounds.")
print("PASS largest tied-pair witness gap at optimum = 20/90 = 2/9.")
print("PASS largest tied-pair angular lower bound at optimum has square 2/27.")
