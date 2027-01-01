"""Integer recurrence for the three unscaled foreign-normal expectations.

After prefix 10, A = Q_0 Q_1 I Q_1 Q_0, Q_i=3P_i. Use z_j=v_j^T A v_j
with v_j=sqrt(3)n_j. The entry at the current face vanishes. Each new
letter multiplies the integer matrix on both sides by Q_j.
"""
from fractions import Fraction as F
from math import isqrt

FACES = (0, 1, 2, 3)
DEPTH = 8


def states(depth=DEPTH):
    # In A=90 X, z_j = 3 tr(A) - 8 tr(A) q_j for j=1,2,3.
    def visit(word, z, d):
        tr = sum(z)//4
        assert sum(z) == 4*tr and z[word[-1]] == 0 and isqrt(d)**2 == d
        yield word[2:], (tr, d, 16*d >= 3*tr*tr)
        if len(word) == depth+2:
            return
        i = word[-1]
        for j in FACES:
            if j == i:
                yield from visit(word+(j,), tuple(9*x for x in z), 81*d)
                continue
            b, c = [r for r in FACES if r not in (i,j)]
            zz = [0]*4
            zz[i] = z[j]
            zz[b] = 6*z[b] + 3*z[c] - 2*z[j]
            zz[c] = 3*z[b] + 6*z[c] - 2*z[j]
            yield from visit(word+(j,), tuple(zz), 9*d)
    yield from visit((1,0), (0,24,168,168), 729)


def report():
    levels = [[0]*4 for _ in range(DEPTH+1)]
    for w, (tr,d,ok) in states():
        a = levels[len(w)]
        a[0] += 1
        a[1] += tr
        a[2] += tr*ok
        a[3] += isqrt(d)
    for n, (count, mass, good, root) in enumerate(levels):
        assert count == 4**n and mass == 90*24**n
        assert F(root,mass) == F(3,10)*F(3,4)**n
        assert 3*good**2 <= 16*root**2
        if n == 2:
            assert F(good,mass) == F(29,1440)
        print('length', n, 'words', count, 'compatible probability', F(good,mass),
              'mean sqrt(det)', F(root,mass))


if __name__ == '__main__':
    report()
