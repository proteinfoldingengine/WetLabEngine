"""Exact bounded fixtures for audited nonuniform receiver inference."""
from fractions import Fraction as F
from itertools import product

LABELS = range(4)
UNIFORM = (F(1, 4),) * 4
BIASED = (F(1, 2), F(1, 4), F(1, 8), F(1, 8))
SPARSE = (F(1, 2), F(1, 2), F(0), F(0))
SILENT = (F(1), F(1), F(1, 2), F(1, 2))
HALF = (F(7, 8),) * 4

def weight(upper, clip):
    return min(clip, 1 / (4 * upper)) if upper else F(0)

def round_data(case, history):
    if case == "uniform":
        return UNIFORM, UNIFORM, SILENT, 1
    if case == "biased":
        return BIASED, BIASED, HALF, 4
    if case == "sparse":
        return SPARSE, SPARSE, SILENT, 4
    current = BIASED if history and history[-1][1] else UNIFORM
    upper = tuple(max(x, y) for x, y in zip(BIASED, UNIFORM))
    score = HALF if history and history[-1][0] == 0 else SILENT
    return current, upper, score, 1

def verify_tree(case):
    states = [((), F(1), F(1), F(1), F(0), False, False)]
    for n in range(1, 5):
        children = []
        for history, mass, fair, observed, total, false, crossing in states:
            q, u, g, clip = round_data(case, history)
            w = tuple(weight(upper, clip) for upper in u)
            assert all(0 <= q[j] <= u[j] <= 1 for j in LABELS)
            mu = sum(q[j] * w[j] * g[j] for j in LABELS)
            target = sum(g) / 4
            assert mu <= target
            for j, y in product(LABELS, (0, 1)):
                prob = q[j] * (g[j] if y else 1 - g[j])
                if not prob:
                    continue
                factor = 1 + y * w[j]
                obs = observed * factor
                m = fair * factor / (1 + mu)
                tot = total + target
                is_false = obs > 2 * F(7, 4)**n and tot <= F(3, 4) * n
                if is_false:
                    assert m > 2
                children.append((history + ((j, y),), mass * prob, m, obs,
                                 tot, false or is_false, crossing or m > 2))
        states = children
        assert sum(s[1] for s in states) == 1
        assert sum(s[1] * s[2] for s in states) == 1
        assert sum(s[1] for s in states if s[5]) <= sum(
            s[1] for s in states if s[6]) <= F(1, 2)
    print(f"{case}: depth 4, {len(states)} positive paths; normalization and joint crossing bound")

for name in ("uniform", "biased", "sparse", "adaptive clipped"):
    verify_tree(name)

assert sum(q * y for q, y in zip(SPARSE, SILENT)) == 1
assert sum(q * weight(q, 4) * y for q, y in zip(SPARSE, SILENT)) == F(1, 2)
assert sum(q * y for q, y in zip(BIASED, SILENT)) == F(7, 8)
assert sum(q * weight(q, 4) * y for q, y in zip(BIASED, SILENT)) == F(3, 4)
# A fabricated uniform upper vector fails componentwise in the biased fixture.
assert BIASED[0] > UNIFORM[0]
assert sum(q * weight(u, 4) * y for q, u, y in zip(BIASED, UNIFORM, SILENT)) > F(3, 4)
print("raw silent wins: sparse 1, biased 7/8; valid weighted means 1/2, 3/4")
print("incorrect uniform upper bounds fail; sparse zero weights defined")

# This is a predeclared sequence of eight successful attempts, not trial data.
block = (1 + weight(BIASED[0], 4))**4 * (1 + weight(BIASED[1], 4))**2
block *= (1 + weight(BIASED[2], 4)) * (1 + weight(BIASED[3], 4))
assert block == F(729, 4)
ratio = block / F(15, 8)**8
assert ratio > 1
crossing = next(k for k in range(1, 1000) if ratio**k > 20)
assert ratio**(crossing - 1) <= 20 < ratio**crossing
print(f"biased matched blocks: first strict crossing {crossing} blocks, {8 * crossing} attempts")
