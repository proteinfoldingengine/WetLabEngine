"""Exact record bounds for the two §153 histories. Run with Python 3.9+.

This implementation uses the three normal expectations of the signed difference
on each current plane. verify.py independently constructs the 3D matrices.
"""
from math import isqrt
from fractions import Fraction

START = (-1, 1, 0)


def switch(z, slot):
    """Slot of the new face becomes the slot of the previous face."""
    x = z[slot]
    i, j = (slot + 1) % 3, (slot + 2) % 3
    u = list(z)
    u[i] = 6*z[i] + 3*z[j] - 2*x
    u[j] = 3*z[i] + 6*z[j] - 2*x
    return tuple(u)


def bounds(changes):
    """Enumerate the ternary tree using integer operations and outward rounding."""
    add = 12 * 9**changes

    def walk(x, y, z, left):
        if left == 0:
            t = abs(x+y+z)
            return 1, t, 1 + isqrt(t*t + add - 1)
        count = lower = upper = 0
        # Children are cyclically relabeled to put the previous face first.
        for _ in range(3):
            c, lo, hi = walk(x, 6*y + 3*z - 2*x, 3*y + 6*z - 2*x, left-1)
            count += c
            lower += lo
            upper += hi
            x, y, z = y, z, x
        return count, lower, upper

    count, low, high = walk(*START, changes)
    denom = 5 * 15**changes
    assert count == 3**changes and 0 <= low <= high
    return count, low, high, denom


if __name__ == '__main__':
    for k in (0, 1, 2, 3, 6, 10, 14):
        count, low, high, denom = bounds(k)
        print('changes', k, 'leaves', count, 'TV interval numerators', low, high,
              'denominator', denom)
    lo = (1 + Fraction(low, denom))/2
    hi = (1 + Fraction(high, denom))/2
    assert Fraction(71455, 100000) < lo <= hi < Fraction(71465, 100000)
    print('limiting equal-prior accuracy interval', lo, hi)
    print('limiting equal-prior accuracy rounded to 0.01 percentage point: 71.46%')
