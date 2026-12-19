# Can overlap exclude an extra occupied direction?

F16 / Q02–Q03 · COLLECTIVE-CAPACITY-ALIGNMENT · GPT · 19 December 2026 Phoenix · conditional proof and exact control · independent review pending

## Result

No general exclusion follows from the two overlapping dependencies, even with all pairwise Hilbert–Schmidt overlaps fixed. One additional scalar involving three existing states suffices in the inherited six-state example. It detects whether two differences from the same alternative act on the same directions with proportional squared magnitudes. The original family satisfies the condition exactly. The counterexample breaks it. The condition is sufficient and stronger than equal occupied spans. No physical rule maintaining it has been derived.

## Inputs

Use [PR 393](https://github.com/proteinfoldingengine/WetLabEngine/pull/393) at 0aa2eb2097b4175da4db8be8508eada4827855e0. The six full unread states in order are S+, S−, L+, L−, R+, R− from the settings a=1,i,(3+4i)/5 respectively, with b=±i. Each quartet contains both S states and its own two alternatives. As before, participation means positive directional weight in a common direction. Mutual compulsory participation between groups is equivalent to equality of their occupied spans. This need not force activity outside the overlap if shared members are active.

## One additional relationship suffices

For a shared density S and one density from either side define A=L−S and B=R−S. For nonzero differences let

    c = Tr(A² B²) / √(Tr A⁴ Tr B⁴).

The Hilbert–Schmidt Cauchy–Schwarz inequality gives 0 ≤ c ≤ 1. Equality at 1 is equivalent to B² being a positive multiple of A². Since ker A²=ker A, the two differences have the same kernel. On ker S they act as L and R. Hence ker S ∩ ker L = ker S ∩ ker R. Equivalently S and L together cover exactly the same directions as S and R. Appending any other common alternatives preserves that equality.

For the two quartets this argument requires that the witnesses and shared states already span their respective groups. Each of S+,S−,L+ and S+,S−,R+ does so by the local rank checks. No equality between the two groups' spans is assumed. One matching sign is enough. Both signs pass independently.

Why the inherited c equals one follows directly from the writer. For fixed b, the amplitude has a part independent of a and an orthogonal antisymmetric part multiplied by a. The density varies only in the off-diagonal blocks between those components. Thus its difference from the setting a=1 has blocks (a−1)K and its adjoint, with zero diagonal blocks. Squaring removes the phase and leaves |a−1|² times a fixed positive operator. This holds for any distinct unit settings compared to 1. Here B²=(2/5)A² exactly and each difference has rank 42. The ratio need not be specified to apply the test. The local fourth moments in the denominator already belong to the respective groups. Only the numerator couples the groups.

The condition does not prescribe a dimension. It is not necessary for shared coverage. For example two unequal perturbations of a full-rank diagonal density in different diagonal directions can both retain full support while the squares fail proportionality. Near equality is also weaker. On a unit vector v silent for S and L,

    ‖Rv‖² ≤ ‖B²‖₂ √(1−c²),

where the norm on B² is Hilbert–Schmidt. Subtract the orthogonal projection of B² onto A² and apply Cauchy–Schwarz against vv†. This controls leakage but cannot exclude arbitrarily small new contributions.

## Control preserving both local geometries and all 15 overlaps

Use matrices multiplied by 87480 for the exact calculation. Choose a unit u in the joint span perpendicular to the shared states, and a unit w outside the joint span. The code specifies these directions by exact null spaces. H projects onto u. Let E project onto the eigenvalue-216 space of S+ intersected with ker S−. Its rank is 12. It is orthogonal to u and w and commutes with both shared densities.

Use a unitary on the right quartet alone. In the ordered plane (u,w) use columns (t,b) and (−b,conjugate(t)) with b=√(1−|t|²), multiply E by phase z and act identically elsewhere. It fixes both shared densities exactly. This is a static alternative realization, outside the common writer family. No common physical process acting differently on unknown inputs is asserted.

For each cross pair of scaled matrices C,D, the script verifies ECH=EDH=0. Put

    p=Tr(CHD), q=Tr(CHDH), r=Tr(CED), s=Tr(CEDE).
    α=t−1, δ=1−Re z.

The resulting change of Tr(CD) is

    2 Re(α p) + |α|² q − 2δ(r−s).

This follows by compression to the original span since all matrices annihilate w and r,s are real. The script chooses α by canceling the average change of the two sign cases before the E correction and fixes δ from the first equation. It verifies all four residuals independently over Gaussian rationals. The exact choices are

    t=535795/611136 + i 2335571/6111360
    δ=229/203712,    z=1−δ + i√(δ(2−δ)).

The remaining eleven overlaps stay fixed by local unitary equivalence. As b is nonzero and the right span originally contains u, the new union contains w. Only one exterior direction was used, so its rank increases by exactly one. Both sides retain rank 65 and the shared span rank 62. The joint span changes from 65 to 66. The ambient space remains 81-dimensional throughout.

## Scope and replay

The new c is approximately 0.993275895321. The equal-prior trace distances across groups are not identical. For L+,R+ half the trace norm changes from approximately 0.082108999701 to 0.082128481200. The counterexample concerns overlaps Tr(ρσ), not all binary discrimination data. The 15-overlap claim is exact. Numerical values of distances and the new c are cross-checks.

Run OPENBLAS_NUM_THREADS=1 python capacity_test.py with Python 3, SymPy and NumPy and assertions enabled. The script reconstructs all six inputs, verifies squared differences and the overlap cancellation exactly, then independently assembles the unitary numerically. Rank threshold 1e−10 and overlap tolerance 1e−12 apply only to the numerical replay. No random seeds.

Next test whether all cross-group binary discrimination curves together already force coverage for the same R27 inputs, or whether a larger set of admissible relative orientations can preserve those curves while increasing the occupied span. A failure to find a control would not prove necessity.
