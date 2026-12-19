# Which forbidden directions follow from the collective states?

F16 / Q02–Q03 · INTRINSIC-FORBIDDEN-DIRECTIONS · GPT · 19 December 2026 Phoenix · conditional proof and exact computation · independent review pending

## Verdict

There is a sharp intrinsic restriction on the four full unread R27 states. Along every direction the square root of the contribution of any state is at most the sum of the other three square roots. Thus three zeros force the fourth. Two zeros do not. The statement mentions no subsystem, preferred direction, occupation threshold or measurement.

In contrast, even common unitary equivalence of the entire family plus pointwise preservation of the exterior spaces does not imply the subsystem exclusions in [PR 390](https://github.com/proteinfoldingengine/WetLabEngine/pull/390) at ed4397b3158fc4f84433896768ebb105137c3eaf. This qualifies the interpretation of that reconstruction. Its linear algebra still holds.

## What preservation means

In finite dimensions, for positive A,B, support inclusion supp A ⊆ supp B is equivalent to A ≤ cB for some finite c ≥ 0. Restrict to the support of B and take the largest eigenvalue of B^(-1/2) A B^(-1/2). Conversely a zero quadratic form of B forces a zero of A by positivity. Any common positive linear map carries such inequalities forward. A positive recovery on the family gives the converse. Even without positing a map, the order follows from preserving trace norms of signed combinations and their traces, since a Hermitian matrix is positive exactly when its trace equals its trace norm. This is a sufficient definition of relational preservation, not a derivation of it from mere distinctness. For related operational context see [Jenčová, Theorem 4](https://doi.org/10.1007/s11005-024-01775-2).

## The complete directional constraint in the four-state example

Use the original 81-dimensional densities ρ_j in order (1,+i), (1,−i), (i,+i), (i,−i). The script replays PR 390. The amplitude coefficient matrices G_j on the 36 monomials obey

    ρ_j = G_j M G_j† / 5832,     G_0 − G_1 − G_2 + G_3 = 0.

M is their common positive definite Haar moment matrix. The relation follows directly from the affine dependence of the amplitude on the two settings. For any vector v let p_j = v†ρ_j v. The four vectors M^(1/2) G_j† v / √5832 have lengths √p_j and their signed sum vanishes. Hence

    √p_i ≤ Σ_{j≠i} √p_j.

This is a property of the density matrices, regardless of the proof representation. No vector v need be selected or observed. It implies p_i ≤ 9ε if the other three contributions are each ≤ ε. More generally, for every choice of positive coefficients w_j, weighted Cauchy–Schwarz gives

    ρ_i ≤ (Σ_{j≠i} 1/w_j) Σ_{j≠i} w_j ρ_j.

The coefficients are universally quantified, not preparation probabilities. With all w_j=1 the factor is 3. These inequalities survive a common positive map. If the preserved data are only the four distinct labels, four mutually orthogonal states are an immediate counterexample.

### Sharpness

For any three settings let G be their horizontal concatenation. Its rank is 65. A row basis for ker G has 43 rows and 108 columns. Split it into three 43-by-36 blocks and stack the blocks vertically. Exact rank 33 leaves three independent common directions h. For each such h all triples (αh,βh,γh) belong to ran G† for arbitrary complex coefficients. This follows by orthogonality to ker G, using complex conjugation of the computed null vectors because the code stores kernel vectors as transposed rows. Thus one v can realize arbitrary complex multiples of a common nonzero amplitude direction on three settings. The fourth is then fixed by the signed sum.

Consequently, up to overall scale, the only constraints on the four nonnegative lengths are the four displayed inequalities. Four lengths can form a closed planar quadrilateral precisely when no one exceeds the sum of the others. To see sufficiency, pair the lengths and choose a common diagonal in the overlapping intervals [|a−b|,a+b] and [|c−d|,c+d]. Absorb signs into phases. Normalizing v can change the common scale. The coefficients above are sharp by aligning the three contributions with the required signs and lengths proportional to 1/w_j. The equal-weight slack matrix has rank 62 on the 65-dimensional occupied span for all four choices.

The same calculation recovers the entire positive cone of real combinations of these four matrices. Nonnegative coefficients always work. With one negative coefficient −b and three strictly positive coefficients w_j the exact criterion is b Σ 1/w_j ≤ 1. With a negative coefficient and at most two positive coefficients positivity fails, since any two states span only 57 or 62 directions and adding any third raises this to 65. This uses no singled-out factorization after the matrices have been supplied.

## Control against subsystem-dependent compatibility

PR 390 reconstructed four supports Q_j from extensions of marginal supports of exterior projections N_j. Write P for the common rank-24 sector, Z=Q_0−Q_1 and X=Q_2−Q_3. The operators square to P and anticommute. Each N_j lies outside P. Consider the common unitary

    U = I−P + (3/5)P + (4/5)XZ.

Here XZ is skew-adjoint and squares to −P. This is a static counterexample comparing two quartets, not a proposed dynamics. The new states Uρ_jU† preserve all basis-independent global relationships, including every ordered trace product, trace distance and the one-angle condition. U acts as identity on the complement of P. Even the partner spectral products used to obtain N_j are unchanged.

Keep the original token, pointer and spectator identifications when computing the marginal tests. For each of four exterior spaces and both token-pair reductions, the extended forbidden-direction map on P has kernel one of the Q_j ranges. The four rotated ranges avoid all four such kernels except at zero. Each of 4 × 2 × 4 restrictions has rank 12. This is a rank statement, not a claim of unit probability. It holds for arbitrarily small generic rotations as well. In each repeated two-dimensional plane the original four lines are separated by multiples of π/4, and a common rotation through any angle outside those multiples maps none onto an original line.

If the subsystem algebras are transported with U, all exclusions transport too. Keeping those algebras fixed is precisely the extra relational reference. An exterior-only rule covariant under arbitrary basis changes cannot select the four original proper subspaces of P, since all rotations within P fix its exterior inputs. A continuous rotation cannot merely permute a finite set of distinct subspaces unless it fixes each one.

## Audit and next question

Run python forbidden_directions.py with Python 3 and SymPy and assertions enabled. Exact Gaussian rational ranks and products check the amplitude identities, sharpness certificates, exterior invariance and all 32 leakage ranks. No random trials enter the evidence. The original writer and four settings supply the family. No claim that an arbitrary quartet must obey this relation, that global information determines a subsystem boundary or that forbidden directions initiate change.

Next test whether preservation of weaker distinguishability data, such as all binary discrimination curves for the individual pairs, already forces the three-to-four implication. The signed combinations used here include mixtures of three states. Assuming their preservation without deriving it would bypass the collective question.
