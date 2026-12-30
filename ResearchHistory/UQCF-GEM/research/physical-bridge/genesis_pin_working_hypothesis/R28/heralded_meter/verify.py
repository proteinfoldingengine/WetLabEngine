"""Fixed exact controls, SymPy 1.14.0. python3 -B verify.py."""
from sympy import Matrix, Rational as R, eye, simplify, sqrt, zeros


def effect(p, q, w=0):
    return Matrix([[p, w], [w, q]])


def factor(e):
    p, q, z = e[0, 0], e[1, 1], e[0, 1]
    assert p >= 0 and q >= 0 and p*q >= z*z
    if p == 0:
        return Matrix([[0, 0], [0, sqrt(q)]])
    return Matrix([[sqrt(p), z/sqrt(p)], [0, sqrt(q-z*z/p)]])


def observe(es):
    fail = eye(2)-sum(es, zeros(2))
    w = Matrix.vstack(*(factor(e) for e in [*es, fail]))
    assert (w.T*w).applyfunc(simplify) == eye(2)

    def counts(vec):
        out = w*vec
        return [simplify(sum(out[j]**2 for j in range(i, i+2)))
                for i in range(0, 10, 2)]
    h, v = eye(2).columnspace()
    p, q, plus, minus = [counts(x) for x in [h, v, (h+v)/sqrt(2), (h-v)/sqrt(2)]]
    success = lambda a: sum(a[:4])
    parity = lambda a: (a[0]-a[1]-a[2]+a[3])/success(a)
    meter = lambda a: (a[0]-a[1]+a[2]-a[3])/success(a)
    d = (meter(p)-meter(q))/2
    return (success(p),success(q),success(plus),success(minus),
            sum(p[2:4])/success(p),sum(q[:2])/success(q),
            parity(plus),parity(minus),d)


z = zeros(2)
r = R(1,2)
quiet = [effect(R(3,4),0),z,effect(0,R(1,4)),z]
assert observe(quiet) == (R(3,4),R(1,4),r,r,0,0,r,r,0)
matched = [effect(r,0),z,effect(0,R(1,4)),effect(0,R(1,4))]
assert observe(matched) == (r,r,r,r,0,0,r,r,r)
assert observe([effect(R(3,4),0),z,z,effect(0,R(1,4))]) == (
    R(3,4),R(1,4),r,r,0,0,1,1,1)
assert observe([effect(1,0),z,effect(0,1),z]) == (1,1,1,1,0,0,0,0,0)

odd = [effect(r,r,R(1,4)),z,z,z]
assert observe(odd) == (r,r,R(3,4),R(1,4),0,1,1,1,0)
assert observe([effect(r,r,-R(1,4)),z,z,z]) == (
    r,r,R(1,4),R(3,4),0,1,1,1,0)
# Success alone is positive and all four success observations lie in [0,1],
# but its complementary failure effect is not positive.
bad = effect(1,r,R(1,8))
assert bad.det() > 0 and (eye(2)-bad).det() == -R(1,64)
assert all(0 <= s <= 1 for s in [1,r,R(7,8),R(5,8)])
# The real plane does not see an imaginary success term.
from sympy import I
imag = Matrix([[r,I/4],[-I/4,r]])
assert imag.det() == (eye(2)-imag).det() == R(3,16)
assert imag != r*eye(2)
assert (Matrix([[1,-I]])*imag*Matrix([[1],[I]]))[0]/2 == R(1,4)
print("Same conditional readings: unequal-success D=0; equal-success floor=1/2")
print("Unequal success can also force D=1; identity quiet")
print("Phase reversal with nonzero success contrast; failure determinant -1/64")
print("Four equal reported success rates leave imaginary success dependence possible")
