"""Exact finite controls for F16/Q02-R28-PHOTON-HERALD-CONTRAST."""
from fractions import Fraction as Q

H, REPORT_Q, MU, G2 = map(Q, ("0.150", "0.771", "0.561", "0.086"))
NU = G2 * MU**2
K = H * (1 - REPORT_Q) / ((1 - H) * REPORT_Q)
heralded = (1 - MU + NU/2, MU - NU, NU/2)


def expect(masses, values):
    assert sum(masses) == 1 and min(masses) >= 0
    return sum(mass * value for mass, value in zip(masses, values, strict=True))


def report_q(c_given_herald, c_given_other):
    return H * c_given_herald / (H * c_given_herald + (1 - H) * c_given_other)


assert expect(heralded, (0, 1, 2)) == MU
assert expect(heralded, (0, 0, 2)) == NU
assert expect(heralded, (0, 1, 0)) == MU - NU
for label, scale, r2 in (
    ("ideal nonvacuum", Q(1), Q(1)),
    ("uniform loss eta=1/5", Q(1, 5), Q(9, 5)),
    ("class-wide extremum", Q(1, 2), Q(2)),
):
    click_given_herald = expect(heralded, (0, scale, scale*r2))
    other_one = K * click_given_herald / scale
    other = (1 - other_one, other_one, Q(0))
    assert report_q(click_given_herald, expect(other, (0, scale, scale*r2))) == REPORT_Q
    delta = heralded[1] - other[1]
    assert delta == MU - NU - K * (MU - (2 - r2)*NU/2) > 0
    print(label, f"{float(delta):.12f}", delta)

# Same number distributions, different observed outgoing-event response.
same_click = expect(heralded, (0, 1, 1))
assert report_q(same_click, expect(heralded, (0, K, K))) == REPORT_Q
print("unequal detection response: same four summaries, zero true contrast")

# Same mean without the factorial constraint, while q still agrees.
unmeasured_factorial = (1 - MU/2, Q(0), MU/2)
c = expect(unmeasured_factorial, (0, 1, 1))
assert expect(unmeasured_factorial, (0, 1, 2)) == MU
assert report_q(c, K*c) == REPORT_Q
assert unmeasured_factorial[1] - K*c < 0
assert report_q(same_click, same_click) == H
print("remove factorial moment: reversed contrast; remove q: silence")
