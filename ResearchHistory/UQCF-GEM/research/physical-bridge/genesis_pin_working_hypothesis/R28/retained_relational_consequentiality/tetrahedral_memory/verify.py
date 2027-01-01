"""Direct qutrit check, conditioning only after computing word probabilities.

No floating point numbers enter the assertions. Run with Python 3.9+.
"""
from fractions import Fraction as F
from itertools import product
from math import comb
from weighted import START, bounds, switch

V = ((1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1))
R = range(3)
faces = range(4)
I = tuple(int(i == j) for i in R for j in R)


def project(a, k):
    # Left and right multiplication by 3I - vv^T via a symmetric rank-one update.
    v = V[k]
    u = [sum(a[3*i+j]*v[j] for j in R) for i in R]
    h = sum(x*y for x, y in zip(u, v))
    return tuple(9*a[3*i+j] - 3*(u[i]*v[j] + v[i]*u[j]) + h*v[i]*v[j]
                 for i in R for j in R)


def tr(a):
    return a[0] + a[4] + a[8]


def length_sq(a):
    return sum(z*z for z in a)


def next_weights(a):
    return [tr(project(a, j)) for j in faces]


def unobserved(a):
    return tuple(map(sum, zip(*(project(a, j) for j in faces))))


def check():
    A, B = (project(project(I, x), 0) for x in (1, 2))
    assert tr(A) == tr(B) == 90
    lo_by_change = [F(0)]*7
    prev = F(-1)
    unread_a, unread_b = A, B
    for n in range(7):
        norm = 90 * 24**n
        mean_a = mean_b = F(0)
        tot_a = tot_b = total_variation_num = 0
        for w in product(faces, repeat=n):
            a, b, last, slots, z, k = A, B, 0, [1,2,3], START, 0
            for j in w:
                a, b = project(a, j), project(b, j)
                if j != last:
                    slot = slots.index(j)
                    z = switch(z, slot)
                    slots[slot], last = last, j
                    k += 1
            ta, tb = tr(a), tr(b)
            assert min(ta, tb) > 0
            tot_a += ta
            tot_b += tb
            total_variation_num += abs(ta - tb)
            # Direct state after n calls vs switch-only signed-frame recursion.
            assert ta - tb == 36 * sum(z) * 9**(n-k)
            for j, value in zip(slots, z):
                v = V[j]
                expectation = sum(v[i]*v[l]*(a[3*i+l]-b[3*i+l]) for i in R for l in R)
                assert expectation == 144 * value * 9**(n-k)
            s, t = next_weights(a), next_weights(b)
            assert sum(s) == 24*ta and sum(t) == 24*tb
            assert s[last] == 9*ta and t[last] == 9*tb
            gap = F(sum(abs(x*tb-y*ta) for x,y in zip(s,t)), 48*ta*tb)
            assert gap > 0
            mean_a += gap*ta/norm
            mean_b += gap*tb/norm
            # Squared trace distance of two real states supported on the same plane.
            diff = tuple(x*tb-y*ta for x,y in zip(a,b))
            d2 = F(length_sq(diff), 2*ta**2*tb**2)
            assert d2/12 <= gap**2 <= d2/9
            x = F((ta-tb)**2, 4*ta*tb)
            m = F(3,8)**n / 3**k
            h = F(ta+tb, 2*norm)
            assert h*h*d2 == m*m*(1+x)*(12-9*x)/25
            assert h*h*d2 <= F(49,100)*m*m
        assert tot_a == tot_b == norm
        assert mean_a == mean_b
        assert F(1,15)*F(3,4)**n <= mean_a <= F(7,30)*F(3,4)**n
        tv = F(total_variation_num, 2*norm)
        assert tv > prev
        prev = tv
        _, lo, _, den = bounds(n)
        lo_by_change[n] = F(lo, den)
        assert tv == sum(comb(n,k)*F(5,8)**k*F(3,8)**(n-k)*lo_by_change[k]
                         for k in range(n+1))
        unseen = F(sum(abs(x-y) for x,y in zip(next_weights(unread_a),
                                                next_weights(unread_b))), 48*norm)
        assert unseen == F(1,5)*F(5,6)**n
        unread_a, unread_b = unobserved(unread_a), unobserved(unread_b)
        print('n', n, 'words', 4**n, 'mean conditional TV %.9f' % float(mean_a),
              'unread TV', unseen, 'record TV', tv, 'accuracy', (1+tv)/2)
    print('All 5,461 direct comparisons passed.')


if __name__ == '__main__':
    check()
