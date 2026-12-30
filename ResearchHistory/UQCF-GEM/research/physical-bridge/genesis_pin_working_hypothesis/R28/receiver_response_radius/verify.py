from fractions import Fraction as F
from itertools import combinations


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def difference(left, right):
    return tuple(a - b for a, b in zip(left, right))


def check_device(responses, input_vectors, weights):
    assert sum(weights) == 1
    assert tuple(sum(weight * vector[i] for weight, vector in zip(weights, input_vectors))
                 for i in range(2)) == (0, 0)
    assert all(dot(vector, vector) <= 1 for vector in input_vectors)
    scores = []
    for axis in range(2):
        for sign in (1, -1):
            chances = [weight * (1 + sign * vector[axis])
                       for weight, vector in zip(weights, input_vectors)]
            assert all(chance >= 0 for chance in chances)
            assert sum(chances) == 1
            matching = [(1 + sign * response[axis]) / 2 for response in responses]
            assert all(0 <= value <= 1 for value in matching)
            scores.append(dot(chances, matching))
    return scores, sum(scores) / 4


points = [(F(-3, 5), F(0)), (F(3, 5), F(0)), (F(0), F(4, 5))]
center = (F(0), F(7, 40))
radius = F(5, 8)
offsets = [difference(point, center) for point in points]
assert all(dot(offset, offset) == radius ** 2 for offset in offsets)
directions = [tuple(value / radius for value in offset) for offset in offsets]
scores, best = check_device(points, directions, [F(25, 64), F(25, 64), F(7, 32)])
edges_squared = [dot(difference(a, b), difference(a, b)) for a, b in combinations(points, 2)]
assert max(edges_squared) == F(36, 25) and best == F(21, 32)
_, binary = check_device(points[:2], [(F(-1), F(0)), (F(1), F(0))], [F(1, 2)] * 2)
assert binary == F(13, 20) and best - binary == F(1, 160)
shift = (F(1, 10), F(-1, 10))
shifted = [tuple(a + b for a, b in zip(point, shift)) for point in points]
assert check_device(shifted, directions, [F(25, 64), F(25, 64), F(7, 32)])[1] == best
_, constant = check_device([(F(1, 4), F(1, 3))], [(F(0), F(0))], [F(1)])
assert constant == F(1, 2)
_, qubit = check_device([(F(-1), F(0)), (F(1), F(0))],
                        [(F(-1), F(0)), (F(1), F(0))], [F(1, 2)] * 2)
assert qubit == F(3, 4)
print("triangle four probabilities", *(str(score) for score in scores))
print("radius", radius, "triangle optimum", best, "two-state optimum", binary, "gap", best - binary)
print("offset invariance, constant response, complementary qubit controls pass")
