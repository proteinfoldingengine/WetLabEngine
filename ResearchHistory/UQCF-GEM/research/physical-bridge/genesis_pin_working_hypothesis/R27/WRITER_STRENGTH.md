# Which sector populations does the qutrit writer require?

F16 · R27 · 18 December 2026 · Conditional algebraic supplement · Independent scientific review pending

## Value supplied by the writer

[The archived instrument](https://github.com/proteinfoldingengine/WetLabEngine/blob/4d83e1ac5113e0869873733a5ed47fac323c151a/ResearchHistory/UQCF-GEM/research/physical-bridge/phase_exchange_response/stock/weak_ray.py#L30-L50) accepts 0 ≤ η ≤ 1. The [paired writer](https://github.com/proteinfoldingengine/WetLabEngine/blob/4d83e1ac5113e0869873733a5ed47fac323c151a/ResearchHistory/UQCF-GEM/research/physical-bridge/phase_exchange_response/stock/paired.py#L37-L39) sets κ = (√(1+2η) − √(1−η))²/12. It uses η = 1/2 on line 62 and tests three strengths on lines 142–143. [Four-arm reconstruction](https://github.com/proteinfoldingengine/WetLabEngine/blob/f91c89ca577344589a8bd4fb90799697faa56a20/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R25/four_arm.py#L31-L70) specializes to 1/2. These definitions supply the strength.

The scalar, antisymmetric and symmetric traceless slots S,A,B have sizes n = 1,3,5. In each sector the Hermitian basis matrices satisfy Σ Fⱼ†Fⱼ = n I/3. The squared scalar coefficient of the writer is 3−8κ, and each other coefficient squared is κ. Hence the three probabilities, for every logical input, are

    (1−8κ/3, κ, 5κ/3) = (72−8k, 3k, 5k)/72,     k = 24κ.

The map η ↦ k increases continuously from 0 to 6. At η = 1/2 we have k = 1 and dk/dη = 4. Phase-only sector changes preserve these probabilities by construction. The common traceless coefficient, the decomposition and the allowed phase changes are hypotheses.

Normalize each sector stack to an isometry Jᵢ by multiplying its basis slots by √(3/nᵢ) and padding other slots with zeros. Then Jᵢ†Jⱼ = δᵢⱼ I. For every scaled column q of squared norm 72, W(q) = Σ qᵢJᵢ/√72 obeys W(q)†W(r) = (q†r/72) I. Thus the coefficient examples lift to isometries for every logical input. A general normalized q need not come from one common strength.

## Stronger control with all complex overlaps supplied

Assume one shared stock strength, free sector phases on each of the four preparations, and the entire original complex Gram matrix, up to individual ray phases. The latter is stronger than the five retained magnitudes in [GAPS](GAPS.md). **Exactly three strengths** are compatible.

| k = 24κ | 72 times the sector probabilities (S,A,B) |
|---|---|
| 1 | (64, 3, 5) |
| 5/3 | (176/3, 5, 25/3) |
| 847/1048 | (8585/131, 2541/1048, 4235/1048) |

To prove exhaustion, rephase the original A coordinate by −π/4. The four scaled columns are x ± y ± z with independent signs and

    a = √(3/2),    x = (8,a,0),    y = (0,ia,0),    z = (0,0,√5).

Every realization of their Gram in three complex dimensions has this form after a common unitary on x,y,z. Indeed equality of Gram matrices gives a well-defined isometry on the span, which here is the whole space. Consequently their squared norms are 131/2, 3/2, 5, with x†y = 3i/2 and z orthogonal to both.

In each row the four squared magnitudes agree. The three sign-dependent coefficients in their expansion vanish. Thus the three complex entries in that row are pairwise orthogonal over the reals. At most two are nonzero. Since x†y ≠ 0, at least one row has both x and y nonzero and z zero.

- If z occupies just one row, its orthogonality to x and y forces that row's weight to be 5.
- If z occupies two rows, x must occupy both of those rows or neither, since a single nonzero summand in x†z cannot cancel. The same holds for y. They cannot both occupy them, by real orthogonality, and cannot both avoid them, by independence. If y is confined to the remaining row, that row's weight is ‖y‖² + |x†y|²/‖y‖² = 3. If x is confined there the corresponding weight is 8585/131.

Equating each of those three possible weights to each of 72−8k, 3k and 5k in 0 ≤ k ≤ 6 leaves the table and k = 3/5. The latter would confine y to the B row. On the other two rows the residual x and z are orthogonal with squared norms 64 and 5. Every row weight there is a convex combination of those two values, excluding 3k = 9/5.

For existence, k = 1 is the original. For k = 5/3 replace the old rows S,A,B by (S−tA)/√(1+t²), B, (tS+A)/√(1+t²), with t = (4√221−24a)/167. This is a unitary change of coefficient columns relative to the fixed physical sectors. For the third case use p = 131/2, d = 192/131, b = √(1005/3704) and c = √(1−b²). Take

    x = (√p,0,0),    y = i (3/(2√p), √d c, √d b),    z = √5 (0,−b,c).

The same four sign choices give the full original Gram and the claimed weights. All three examples can be rephased commonly by row to make the first column positive, so each uses one stock writer and sector phases. The [exact checker](writer_strength.py) verifies the slot sums, candidate arithmetic, full Gram matrices and all twelve weights in each realization. Run `python writer_strength.py` with SymPy and assertions enabled.

This discrete list concerns the complete original complex Gram and the restricted family of common writers. The six original magnitudes alone have regular phase solutions by [NEARBY](NEARBY.md). On any of these solutions the six-angle Jacobian is invertible, so nearby variations in the shared k can be absorbed by continuous phase changes with all six magnitudes fixed. Neither result asserts a physically implemented change between strengths. Holding the full Gram fixed also holds the collective spectrum fixed, so the three witnesses establish population ambiguity, not motion across the collective gap.
