# When must a loss extend to another dependency?

F16 · proposed Q01-R27-OVERLAP-COST · 19 December 2026 MST · [coordination](https://github.com/proteinfoldingengine/WetLabEngine/pull/284) · conditional mathematics · author replay · independent scientific review pending

**A loss cannot be the only lost pair in a minimal dependence.** Thus when two minimal dependencies share exactly two rays and their shared pair loses distinguishability, each dependency must have a further loss outside the overlap. Sharing only one ray gives no such guarantee. For the archived R27 quartet its three intrinsic intersection rays strengthen the result to a sharp count of 14 losses among 21 comparisons when an original distinction is present in the complement.

## What is being tested

Use a finite family of distinct pure rays and the [previous trace-distance definition](DEPENDENCE_COST.md). For any common isometry with complementary descriptions N and E, a pair is lost if its half trace distance strictly decreases under N. A signal means two E outputs differ. The joint encoding preserves all global overlaps. No particular isometry, receiver, interaction, order or propagation rule is selected for the necessity results. A shared description of the comparisons is required. If no second part is specified even abstractly, the signal question is undefined. Extension of losses means simultaneous logical implication, not a chain of physical events.

## From one lost pair to another, even without a local signal

On a circuit (a minimally linearly dependent set), use the [balance identity](DEPENDENCE_COST.md). Write vᵢ = cᵢqᵢ with Σ vᵢ = 0, Aᵢⱼ = ⟨vᵢ,vⱼ⟩. For H = E*(B) with B any Hermitian matrix put hᵢ = ⟨qᵢ,Hqᵢ⟩ and

    Rᵢⱼ = ⟨vᵢ,Hvⱼ⟩ − Aᵢⱼ(hᵢ+hⱼ)/2.

Then R1 = −Ah/2, the sum of the real parts above the diagonal is zero, and hᵀAh = −2 Σ_{i<j} (hᵢ+hⱼ) Re Rᵢⱼ. By the [exact distance test](DIRECTION_RECOVERY.md), preservation of ij is equivalent to Rᵢⱼ vanishing for every B. This uses that all cᵢ are nonzero and that Hermitian matrices separate the real and imaginary parts of E(Fᵢⱼ).

Suppose only one edge could lose distance. Its residual must have zero real part by the sum rule. Thus hᵀAh = 0, so Ah = 0 and R1 = 0. A Hermitian matrix with zero diagonal supported on one edge cannot have zero row sums unless it vanishes. This holds for every B. Even that pair must be preserved. The proof includes cases with no difference between E outputs on the circuit rays.

Therefore no circuit can contain exactly one lost edge. Apply this to every circuit containing a given lost pair. If the overlap includes more than two rays another loss could already lie inside the overlap. If only one ray is shared there is no common edge. Even for a shared pair the first dependency's losses need not include that pair.

## An exact stopping example

Normalize the vectors a, a+b, a+2b, a+c, a+2c with a,b,c orthonormal. The first three and the last two together with a form two circuits. Use the [two-branch witness](ADJACENT_COST.md) with H = |b⟩⟨b| and strength 1/2. Each branch is the square root of (I ± H/2)/2 with matching orthogonal labels on both sides. All three internal distances of the first triple decrease. Every trace distance on the second span is preserved. Only these two triples are being compared, with no assertion that all cross comparisons are preserved. The witness tests whether overlap alone suffices.

## R27 application without additional independent states

The four archived rays 0,1,2,3 have the [intrinsic intersections](ALIGNMENT.md) 4,5,6 from the partitions 01|23, 02|13, 03|12. They lie in the same occupied span. Each original edge and its corresponding intersection form a three-ray circuit. A loss on any original edge therefore forces a loss touching its intersection. This already extends the previous two-pair bound.

For a stronger test take all 21 distances on these seven rays. They are defined for the same isometry on the occupied span. No assumption that the three derived inputs can actually be prepared is used. Only six comparisons refer solely to the original four inputs.

| Condition | Forced result |
|---|---|
| Any loss among the 21 | At least 12 of 21 decrease |
| Any E distinction among the original four | At least 14 of 21 decrease |
| Same original signal | At least 9 of the 15 comparisons involving an intersection decrease |

The last two bounds are attained simultaneously. The count says nothing about the size of each decrease. This calculation uses the full archived complex configuration. It is not a result for arbitrary phases consistent with six distances.

## Finite certificate

Write the seven columns before normalization as D V with D = diag(8,√3,√5) and

    V = [[1, 1, 1, 1, 0, 0, 2],
         [1, 1, i, i, 0, 1, 1+i],
         [1,−1, 1,−1, 1, 0, 0]].

Let G = V†D²V. For each preserved edge ij the two Hermitian parts of

    M = 2 Vᵢ Vⱼ† − Gⱼᵢ (Vᵢ Vᵢ†/Gᵢᵢ + Vⱼ Vⱼ†/Gⱼⱼ)

give two real homogeneous constraints on Y = D H D via the trace pairing. Indeed M is the earlier Fᵢⱼ up to invertible congruence and nonzero scaling. Y = D² always solves the constraints. Rank eight on nine real coordinates forces H scalar for every B. Then E is constant on states and all distances survive.

The [verifier](overlap_cost.py) enumerates all proper row spaces generated by adding whole edge pairs modulo the prime 1009. All denominators are invertible there. At each node it records the set of edges whose two rows already belong to that space. This set determines the space because the generating edges are among them. Adding each remaining edge in turn therefore exhausts every generated space of rank below eight. Modular rank eight certifies rational rank eight by a nonzero minor. A lower modular rank is only a candidate.

The 2017 proper closures contain at most nine edges. Thus any ten preserved edges imply all 21. Among their subsets only 49 candidates of size eight remain. Restricting to intersection comparisons only one candidate of size seven remains. For each candidate the verifier solves the rational nullspace exactly. Every solution has equal values Vᵢ†YVᵢ/Gᵢᵢ for i = 0,1,2,3. Hence every B sees equal expectations, excluding an original signal. This second test is stronger than the rank test alone.

## Attainment

Choose Y = [[23,12,0],[12,−23,0],[0,0,0]]/24, H = D⁻¹YD⁻¹. The matrices D² ± Y are positive definite. Use the two-branch witness with effects (I ± H)/2. The four H expectations are (1/72,1/72,0,0), so the complementary trace distance between 0 and 2 is 1/144. By the exact contrast test the preserved pairs are precisely 05,15,23,24,34,45,46. Five original comparisons and nine intersection comparisons decrease. The retained branch maps are invertible, so the original identities remain distinct. No branch is posited to occur spontaneously.

Run overlap_cost.py with Python and SymPy and assertions enabled. Compare the [exact replay](OVERLAP_COST_REPLAY.txt). Formal independent scientific review and experimental verification are pending.
