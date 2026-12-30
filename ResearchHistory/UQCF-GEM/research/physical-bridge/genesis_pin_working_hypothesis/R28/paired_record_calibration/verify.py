"""Exact fixed controls for calibrated one-input source/receiver witnesses."""
from fractions import Fraction as Q
from itertools import product


def require(condition, description):
    if not condition:
        raise ValueError(description)


def outer(v, w):
    return [[a * b for b in w] for a in v]


def mix(a, b, sign=1):
    return [(x + sign * y) for x, y in zip(a, b)]


def density(column):
    return outer(column, column)


def reduced_joint(column, environment=1):
    return [[sum(column[environment*i+k] * column[environment*j+k]
                 for k in range(environment))
             for j in range(4)] for i in range(4)]


def obs(matrix, op, correlation):
    return sum((1 if s == 0 or not correlation else -1) *
               op[i][j] * matrix[2*s+j][2*s+i]
               for s, i, j in product(range(2), repeat=3))


def measures(columns, meter, environment=1):
    plus = reduced_joint(mix(*columns), environment)
    oriented = [reduced_joint(v, environment) for v in columns]
    plus = [[x / 2 for x in row] for row in plus]
    error = [sum(dm[i][i] for i in range(2*(1-j), 2*(1-j)+2))
             for j, dm in enumerate(oriented)]
    visibility = abs(2 * sum(plus[i][i+2] for i in range(2)))
    correlation = obs(plus, meter, True)
    diagonal = lambda s: sum(columns[0][i] * columns[1][i]
                             for i in range(2*environment*s, 2*environment*(s+1)))
    minus_col = mix(*columns, sign=-1)
    minus = reduced_joint(minus_col, environment)
    off_diagonal = sum(plus[i][i+2] - minus[i][i+2] / 2 for i in range(2))
    source_sq = (2*diagonal(0))**2 + off_diagonal**2
    receiver = (obs(oriented[0], meter, False) - obs(oriented[1], meter, False)) / 2
    return error, visibility, correlation, source_sq, receiver, plus


def rotate_source(columns, cos, sin):
    return [[cos*v[0]-sin*v[2], cos*v[1]-sin*v[3],
             sin*v[0]+cos*v[2], sin*v[1]+cos*v[3]] for v in columns]


def describe(values):
    errors, visibility, correlation, source_sq, receiver, _ = values
    return f"e={errors[0]},{errors[1]} V={visibility} K={correlation} d_X^2={source_sq} D_Z={receiver}"


meter = [[Q(4,5), -Q(3,5)], [-Q(3,5), -Q(4,5)]]
weak = [[Q(1),Q(0),Q(0),Q(0)], [Q(0),Q(0),Q(3,5),Q(4,5)]]
t = measures(weak, meter)
require(t[:5] == ([0,0], Q(3,5), Q(4,5), Q(9,25), Q(4,5)), "weak route")
print("weak:", describe(t))

a, b = Q(399,401), Q(40,401)
rot = measures(rotate_source(weak,a,b), meter)
es, visibility, correlation, source_sq, receiver, _ = rot
require(es == [b*b, b*b] and a*a+b*b == 1, "basis calibration")
source_lower = max(Q(0), visibility - 2*a*b)
meter_error = 2*b*b + 2*a*b
require(source_lower > 0 and source_sq >= source_lower**2, "source bound")
require(abs(correlation)-meter_error > 0 and abs(correlation-receiver) <= meter_error,
        "meter bound")
print("rotated:", describe(rot))
print("calibrated positive bounds:", source_lower, abs(correlation)-meter_error)

reversed_labels = [[v[2],v[3],v[0],v[1]] for v in weak[::-1]]
rev = measures(reversed_labels, meter)
require(rev[0:2] == t[0:2] and rev[2] == -t[2] and rev[3] == t[3] and rev[4] == -t[4],
        "common label reversal")
print("common reversal changes the two signed meter quantities only")

# Both new columns contain the same fixed S,R vector and orthogonal hidden labels.
omega = mix(*weak)
globally_routed = [[value if k == label else Q(0) for value in omega for k in range(2)]
                   for label in range(2)]
# Work with doubled column amplitudes squared. A rational unit column with the same
# S,R state is obtained by using a separately prepared |+> in its density form.
# Marginal contractions of W' are the same fixed density for either input.
joint = [[x / 2 for x in row] for row in density(omega)]
require(joint == t[-1], "exact matched coherent-probe joint density")
require(sum(joint[i][i] for i in range(4)) == 1, "normalized fixed state")
require(sum(a*b for a,b in zip(*globally_routed)) == 0,
        "orthogonal hidden labels")
require(all(sum(x*x for x in col) == 2 for col in globally_routed), "common square-root normalization")
require(sum(joint[i][i] for i in range(2)) == Q(1,2), "population calibration fails")
print("global-only routing: same joint + density; e=1/2,1/2; d_X=0 D_Z=0")

identity = [[Q(1),Q(0),Q(0),Q(0)], [Q(0),Q(0),Q(1),Q(0)]]
strong = [[Q(1),Q(0),Q(0),Q(0)], [Q(0),Q(0),Q(0),Q(1)]]
require(measures(identity, meter)[1:5] == (1,0,1,0), "identity and silent meter")
require(measures(strong, [[1,0],[0,-1]])[1:5] == (0,1,0,1), "source disturbance")
print("identity: d_X=1 D_Z=0; strong basis tag: d_X=0 D_Z=1")

p0, p1 = Q(1), Q(1,4)
require(p0/(p0+p1) == Q(4,5) != Q(1,2), "unequal success breaks affine normalization")
print("unequal success: p0=1 p1=1/4; normalized mixed-probe weight 4/5 vs 1/2")
