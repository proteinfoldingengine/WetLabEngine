"""Exploratory joint-reversal check, after the core runs."""
from collections import Counter
from itertools import product

from sympy import I, Rational, conjugate, pi, prod, simplify, sin, sqrt

from verify import L, cycle


def main():
    phases = [cycle(L,b) for b in (0,1)]
    keys = {1:0, I:2, -I:2, -1:4}
    angles = {}
    for signs in product((1,-1), repeat=3):
        def rotated(seq):
            return simplify(prod(z if sign == 1 else conjugate(z)
                                 for sign,z in zip(signs,seq)))
        angles[signs] = tuple(keys[rotated(seq)] for seq in phases)
        print('signs',signs,'principal angles in pi/4 units',angles[signs])
    assert len(angles) == 8
    assert Counter(angles.values()) == {(4,4):2,(2,2):2,(0,2):2,(2,0):2}
    assert min(map(max,angles.values())) == 2
    assert sum(a[0] == b[1] == 0 for a,b in product(angles.values(),repeat=2)) == 4
    bound = sin(pi/12)/sqrt(5)
    assert 0 < bound < Rational(1,6)
    print('Independent signs with two unit products: 4 of 64')
    print('Joint lower bound',simplify(bound))
    print('Exploratory checks passed')


if __name__ == '__main__':
    main()
