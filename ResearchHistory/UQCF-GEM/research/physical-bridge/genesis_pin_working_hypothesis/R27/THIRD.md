# Does the commutator contrast have an intrinsic consequence?

Revision 27 · 17 December 2026 · Conditional mathematics pending independent review

**A compatibility constraint is unavoidable. A change in either original response is not.** In the restricted encoding a third preparation removes a sign ambiguity that survives two. The inference does not establish a physical event, record use or a law selecting an encoding.

## Static meaning of a consequence

Keep the [two projectors and sector frame](RATIO.md). Let v = 1/24, h = 2√(v(1−v)), C = i[P,A]/h and z = Tr(C(ρ₊−ρ₋)). Distinguish the operator C from its signed contrast z. The known overlap PAP = vP gives a nonzero C but does not by itself require z to be nonzero. All quantities below are functions of states and operators. No interaction, time, measurement procedure or actual outcome enters the premises. Changing a representation consistently, or just swapping the names of the alternatives, is not the comparison being made.

## An unavoidable restriction even outside the restricted frame

For E equal to P or A, the reflection 2E−I anticommutes with 2C. Also (2C)² ≤ I. The latter follows by decomposing into three identical two-dimensional overlap planes, on which 2C is Pauli Y, and the remaining space where C vanishes. Any real linear combination of these two operators with unit coefficient norm therefore squares to at most identity. Its expectation has magnitude at most one. Consequently for either state, writing e = Tr(Eρ) and j = Tr(Cρ),

    (2e−1)² + 4j² ≤ 1,   or   e(1−e) ≥ j².

At least one of the two states has |j| ≥ |z|/2. **For that same state both projector variances are at least z²/4.** Thus nonzero z rules out simultaneous certainty of both original questions on that state, and in fact rules out certainty of either one separately. It implies neither a nonzero difference in the original probabilities nor a time derivative. The original α = 0 pair itself has z = d = 5/(36√23) while both original contrasts vanish.

In the [restricted frame](BOUNDARY.md), the three coordinates satisfy ((x−cy)/h)²+y²+z²=d², c = −11/12. At fixed x,y the magnitude of z is fixed. The sign need not be. The full-space variance inequality above does not assume this restricted equality.

## A sign flip invisible to both original relationships

Use the same α = 0 pair, active L,F plane and fixed N as before. Let V be the two-dimensional matrix with diagonal 3/√10 and off-diagonal −i/√10. Let M be the Pauli matrix along the mean active Bloch vector of the starting pair (a normalized linear combination of X and Z). Compare the common encodings V and complex-conjugate(V) M, extended by identity on N. These are different states with the same fixed projectors. Both preserve the entire Gram matrix of the four preparations.

The starting active vectors are complex conjugates. Conjugation reflects the Y coordinate. M rotates by π about their real mean, interchanging their Bloch vectors. The second encoding therefore reflects each output across the real plane. P and A are real on this plane. Even the separate probabilities for each sign agree across the encodings. Both have y = 3d/5 and x = −11y/12. Yet z takes the opposite values ±4d/5. Thus even nonzero x and y do not identify the third sign.

## Exactly what a third preparation adds

Assume the same unknown two-dimensional unitary on L,F for all inputs, identity on N. The input active Bloch vectors for (0,+), (0,−), (π/2,+) are

    (mₓ,d,m_z), (mₓ,−d,m_z), (d,−mₓ,m_z),
    mₓ = 2√v u/r,   m_z = v−(u²+w²)/r²,

where u = 8/9, w = 5/72 and r = √(1−v). Their determinant has magnitude |2d m_z(mₓ−d)| > 0. For each projector E and preparation j, twice its probability minus the known active weight equals the dot product of the input Bloch vector with the pulled-back axis of E. The three preparations uniquely fix both axes a and p. Their cross product a × p divided by h is the pulled-back axis of 2C. Thus all signed C expectations are determined. The fourth preparation is a consistency check.

This is a two-way compatibility implication: with the first pair's P and A probabilities held fixed, reversing a nonzero z must change at least one P or A probability on this third preparation. The third preparation is already in the four-arm model. No chronological order is intended. This uses separate P and A probabilities, not the original binary detector probability alone.

## Limits of the inference

If the direction N may move, two common isometries can instead place the normalized original S,A,B directions respectively along L,N,±F. In either case every one of the four preparations has A probability u and P probability uv+(1−v)w. Yet the original pair's z is ±2√(uw). All Gram data are preserved. This separate example tests the larger class, without claiming the same numerical probabilities as the restricted example.

Even the presence of a third contrast can be hidden from the two probabilities on the initial pair outside the restricted model. With p₀ = (u+v)²+w², take common real active coordinates √v and (√p₀−v)/r and use the remaining N amplitude to match overlap 31/36 by relative phase, up to global rephasing. Each individual C expectation vanishes. The two states have the same individual P and A probabilities as the original pair. Their matching Gram matrix allows a common isometry extended to the remaining inputs. This does not preserve the original N components.

## Verification

[Exact checks](third.py) · [Direct full-space replay](third_numeric.py). Run with SymPy and NumPy from the hypothesis folder.

    python -B R27/third.py
    OPENBLAS_NUM_THREADS=1 python -B R27/third_numeric.py

The symbolic determinant check caught a provisional formula that omitted the first coordinate of the third vector. The corrected expression and reconstruction passed. The full 27-dimensional replay checked 256 matched encoding pairs and the movable-N control, with maximum residual below 4.1 × 10⁻¹⁴. This is mathematical evidence within the stated premises.
