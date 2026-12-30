from fractions import Fraction as Q


def feasible(rates):
    m = sum(rates[:2]) / 2
    if not 0 < m or sum(rates[2:]) != 2 * m:
        return False
    bias = [(rates[j] - rates[j + 1]) / (2 * m) for j in (0, 2)]
    norm_sq = sum(x*x for x in bias)
    return m <= 1 and norm_sq <= 1 and norm_sq <= (1 / m - 1) ** 2


def gram(x, y, z):
    b = (x, y)
    w = 1 - x*x - y*y - z*z
    return tuple(tuple(w * ((i == j) - b[i]*b[j])
                       / ((1-b[i]**2) * (1-b[j]**2)) for j in range(2))
                 for i in range(2))


rates = [Q(4, 5), Q(1, 5), Q(1, 2), Q(1, 2)]
assert feasible(rates)
assert feasible(rates[2:] + rates[:2])
assert feasible([rates[1], rates[0], *rates[2:]])
assert not feasible(list(map(Q, ("0.98", "0.42", "0.98", "0.42"))))
assert not feasible([Q(1, 2)] * 3 + [Q(1, 3)])

zero = Q(0)
bias = Q(3, 5)
G0 = gram(bias, zero, zero)
assert G0 == ((1, 0), (0, Q(16, 25)))
assert gram(zero, bias, zero) == ((Q(16, 25), 0), (0, 1))
assert gram(-bias, zero, zero) == G0
assert gram(zero, zero, zero) == ((1, 0), (0, 1))
assert gram(bias, Q(4, 5), zero) == ((0, 0), (0, 0))
assert feasible([Q(4, 5), Q(1, 5), Q(9, 10), Q(1, 10)])
assert gram(bias, zero, Q(1, 5)) == tuple(tuple(Q(15, 16)*x for x in row) for row in G0)

outputs = [(-Q(3, 5), zero), (Q(3, 5), zero), (zero, Q(4, 5))]
weights = [Q(481, 1024), Q(481, 1024), Q(31, 512)]
scaled = [(x, Q(4, 5)*y) for x,y in outputs]
center = (zero, Q(31, 800))
radius = Q(481, 800)
contacts = [tuple((x-c)/radius for x,c in zip(h,center)) for h in scaled]
assert all(sum(x*x for x in u) == 1 for u in contacts)
assert sum(weights) == 1
assert all(sum(p*u[i] for p,u in zip(weights,contacts)) == 0 for i in range(2))
conditional_inputs = [(1, 0), (-1, 0), (bias,Q(4, 5)), (bias,-Q(4, 5))]
scores = []
for k, view in enumerate(conditional_inputs):
    sign = 1 if k % 2 == 0 else -1
    axis = k // 2
    probs = [p*(1+sum(x*y for x,y in zip(u,view))) for p,u in zip(weights,contacts)]
    assert all(x >= 0 for x in probs) and sum(probs) == 1
    scores.append(sum(p*(1+sign*h[axis])/2 for p,h in zip(probs,outputs)))
value = sum(scores)/4
assert value == Q(1, 2)+radius/4 == Q(2081, 3200)
assert Q(21, 32)-value == Q(19, 3200)
print("fixed rates", *rates)
print("conditional scores", *scores)
print("metric radius", radius, "sharp benchmark", value, "gap", Q(21, 32)-value)
print("feasibility, unseen-axis contraction, relabeling and rank-one controls pass")
