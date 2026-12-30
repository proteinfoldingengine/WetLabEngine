"""Exact checks of permutation moments, witness and inverse Gram at d=4."""
from itertools import permutations, product
from sympy import I, Matrix, Rational, conjugate, eye, simplify

labels = tuple(range(4))
perms = list(permutations(labels))
identity = labels
cycle = (1, 2, 3, 0)
inverse_cycle = (3, 0, 1, 2)

def inverse(perm):
    return tuple(perm.index(i) for i in range(len(perm)))

def compose(left, right):
    return tuple(left[i] for i in right)

def cycle_count(perm):
    unseen = set(range(len(perm)))
    count = 0
    while unseen:
        count += 1
        i = min(unseen)
        while i in unseen:
            unseen.remove(i)
            i = perm[i]
    return count

def gram(phase):
    r = Rational(1, 3)
    return Matrix([[1, r, 0, r], [r, 1, r, 0],
                   [0, r, 1, r * phase], [r, 0, r * conjugate(phase), 1]])

def moment(g, word, perm):
    value = 1
    for i in range(len(word)):
        value *= g[word[i], word[perm[i]]]
    return value

plus, minus, imaginary = [gram(z) for z in (1, -1, I)]
for g in (plus, minus, imaginary):
    assert all(g[:k, :k].det() > 0 for k in range(1, 5))

short_checks = 0
for m in (1, 2, 3):
    for word in product(labels, repeat=m):
        for perm in permutations(range(m)):
            assert moment(plus, word, perm) == moment(minus, word, perm)
            assert moment(plus, word, perm) == moment(imaginary, word, perm)
            short_checks += 1
assert short_checks == 420

for g in (minus, imaginary):
    changed = [perm for perm in perms if moment(plus, labels, perm) != moment(g, labels, perm)]
    assert set(changed) == {cycle, inverse_cycle}

gram4 = Matrix([[4 ** cycle_count(compose(inverse(s), t)) for t in perms] for s in perms])
inverse_gram = gram4.inv()
w = inverse_gram[:, perms.index(identity)]
assert all(inverse_gram[i, j] == w[perms.index(compose(inverse(t), s))]
           for i, s in enumerate(perms) for j, t in enumerate(perms))

def probabilities(g):
    powers = (identity, cycle, compose(cycle, cycle), inverse_cycle)
    return [simplify(sum(I**(-j*k) * moment(g, labels, p)
                         for k, p in enumerate(powers)) / 4) for j in labels]

assert probabilities(plus) == [Rational(83,324), Rational(1,4), Rational(79,324), Rational(1,4)]
assert probabilities(minus) == [Rational(79,324), Rational(1,4), Rational(83,324), Rational(1,4)]
assert probabilities(imaginary) == [Rational(1,4), Rational(83,324), Rational(1,4), Rational(79,324)]
for g in (minus, imaginary, plus):
    delta = moment(plus, labels, cycle) - moment(g, labels, cycle)
    positive_gap = sum(max(0, a-b) for a, b in zip(probabilities(plus), probabilities(g)))
    assert positive_gap == (abs(delta.as_real_imag()[0]) + abs(delta.as_real_imag()[1])) / 2
print("420 label/permutation checks through order three per comparison")
print("Two changed permutation moments at order four for both phase controls")
print("Central inverse Gram and four spectral probabilities exact at d=4")
print("Sharp probability contrasts: real endpoints 1/81; real/imaginary 1/81; identical 0")
