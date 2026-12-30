# Can three existing local distances be pairwise retainable but jointly impossible?

F16/Q02-R28-NATIVE-PRESERVATION-CONFLICT · Genesis Pin · AI research · 30 December 2026 UTC

**Yes for separate access. Global information preservation alone still permits every original distance.** In a specific four-state model every two of three requirements can be met by a reversible identification of the original four-dimensional space with two qubits. All three together fail even if the two factors may have arbitrary finite dimensions and the entire original state is recoverable. At least one distance must fall by 1−√(80/89), about 5.19% of its native value. This is a sharp guarantee when dimensions are unrestricted. Nothing requires the two overlapping records to become separate.

## Existing data and the comparison

Work at [R28 #395](https://github.com/proteinfoldingengine/WetLabEngine/blob/1284c54311bfa4fcd32574878ae8baf82ab633da/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md), §§4.11, 5.10.14.30, .33 and .36. In proof coordinates let σ be the Pauli vector, x,y,z the coordinate unit vectors, h=−(2,3,6)/7 and

    ρᵥ = (I₄ + diag(p σ·v, −q σ·v))/4,   v ∈ {x,y,z,h},   0 < q ≤ p < 1.
    s = (p+q)/2,   d = (p−q)/2,   t = d/s,   r = √((1+t²)/2).

Use trace distance, half the trace norm of a difference. The global distance on an edge vw is (p+q)|v−w|/4. The original qubit frames are T=(Tₓ,Tᵧ,T_z) and F=(Sₓ,Sᵧ,T_z), with Tᵢ=diag(σᵢ,σᵢ) and Sᵢ=diag(σᵢ,−σᵢ). Their Bloch vectors are d v and (s vₓ,s vᵧ,d v_z). T is ordinary restriction to the spin factor. F is the corresponding restriction in coordinates conjugated by diag(I₂,σ_z). Both are defined on exactly the same states. They share T_z and do not commute across frames.

Choose three distances as the diagnostic. Each lower bound comes from an existing restriction. The selection and allocation of the edges are explicit. No common tolerance is supplied.

| Original distance | Required separate location | Minimum as a fraction of global |
| --- | --- | ---: |
| T on xy | A | t |
| F on xz | B | r |
| F on yz | B | r |

A single isometry V from the entire original space to A ⊗ B must serve all four states. V† recovers the state on its image. This is an exact global preservation requirement including all coherences. Distances may increase. Each pairwise feasibility test can use its own V. Write X,Y,Z for the three resulting fractions of global distance in table order. The capitals denote distance ratios.

## Universal bound and exact boundary

Let k=(x−y)/√2, n=(x−z)/√2, m=(y−z)/√2. Thus k=n−m and n·m=1/2. By §5.10.14.36 with the factors exchanged, there is a vector a with

    |a| ≤ 1,   X = |k·a|,   Y² + |n×a|² ≤ 1,   Z² + |m×a|² ≤ 1.

Here is the necessary step directly. Use one optimal binary sign for the A difference and each of the two optimal signs on B in turn. Pull back their joint projections through V. For each outcome (i,j) ∈ {±1}² the positive effect has diagonal blocks c±I + g±·σ. Put gᵢⱼ=(p g₊−q g₋)/(p+q). Then Σ|gᵢⱼ|≤1 by positivity and normalization. The vector a=Σ i gᵢⱼ is the same for both B tests because the A marginal is common. For B direction l, set b=Σ j gᵢⱼ. The trace formula yields its fraction l·b. With P=llᵀ and Q=I−P,

    |P b + Q a| ≤ Σ |j P gᵢⱼ + i Q gᵢⱼ| = Σ |gᵢⱼ| ≤ 1.

This argument only needs positive joint effects for each cross-record pair with a common A test. It does not need the B signs to be jointly measurable with one another. No actual measurement is invoked.

In the orthonormal basis k, (n+m)/√3 and their cross product, write a=(α,β,γ). Then

    (|n×a|² + |m×a|²)/2 = 3α²/4 + β²/4 + γ².
    3X²/4 + (Y²+Z²)/2 ≤ 1.                                      (1)

The three floors therefore require 3t²/4 + r² ≤ 1, equivalently t² ≤ 2/5. More generally, the maximum common multiplier L for floors (Lt,Lr,Lr) is

    L = 2/√(2+5t²).

To see attainment, let a=L t k and define P± as the spectral projections of diag(σ·k,−σ·k). Let f₊ and f₋ be unit qubit vectors of real overlap √(1−|a|²). Take

    Vψ = f₊ ⊗ P₊ψ + f₋ ⊗ P₋ψ.

Orthogonal projections give V†V=I. A has ratio |a| on k. On B the component along k survives and the perpendicular component is multiplied by the flag overlap. Both n and m make squared projection 1/4 onto k, so each B fraction is √(1−3|a|²/4)=Lr. This proves necessity and sufficiency when finite output dimensions may be chosen, with an explicit 2 by 4 witness. For retention capped at one, use min(1,L). At t=0 the first floor is zero, so the multiplier applies to the two nonzero distances only.

## Why all three requirements matter

With just one B direction l, orient k so that l·k=1/2. Maximizing |k·a| over |a|≤1 and |l×a|≤√(1−r²) gives

    X_max = r/2 + √3 √(1−r²)/2.

Indeed the unconstrained direction k is outside the permitted cap since r>1/2. Resolve a into parallel and perpendicular components and maximize on the unit circle at the allowed tilt closest to k. The same flag construction along a realizes this value. Writing u=t² gives the criterion 5u−2 ≤ √(3(1−u²)). The left side is nonpositive for u≤2/5. For larger u squaring gives 28u²−20u+1≤0. Both B floors alone always fit. Thus in unrestricted dimensions every proper subset fits but the triple fails precisely when

    2/5 < t² ≤ (5+3√2)/14.

**No larger space is needed for the deletion controls at p=17/20, q=3/20.** Here t=7/10, r=√(149/200), and the three demands exceed (1) by 9/80. The two B demands together fit by taking the sector as A and the F spin as B. For the other two deletions, choose the required B direction l and orient k′=±k so l·k′=1/2. Define u=(2l+k′)/√7 and w=l−k′. These are unit vectors.

Map the strong-sector eigenvectors of σ·u, positive then negative, to |00⟩ and |11⟩. Map the weak-sector eigenvectors of σ·w, positive then negative, to |01⟩ and |10⟩. This is a unitary identification. The original matrices have no cross-sector blocks and within each sector the two strings differ in both bits. The local reductions are diagonal. Their assigned fractions are

    X = (17/20)(2/√7) + 3/40 > 7/10,
    B on l = (17/20)(5/(2√7)) + 3/40 > √(149/200).

These witnesses cover every proper subset. In contrast, for any joint candidate the worst fraction of its three native distances is at most √(80/89). Some local distance must be reduced. Complete erasure is unnecessary.

## Can the original two qubits attain that bound?

There is a strict dimension effect. Suppose equality in the unrestricted common multiplier occurred on a 2 by 2 split with t>0. Then all three ratios must meet their scaled floors exactly, a is nonzero and parallel to k, and both projection bounds are saturated. All local optimal sign projections have rank one as the three local differences are nonzero and traceless. Their pulled joint projections also have rank one since V is unitary. For each outcome c₊+c₋=1/2.

For B direction l let R=Lr, Q=I−llᵀ. Saturation of both triangle inequalities and the positivity bound forces

    g₊ = c₊ vᵢⱼ,    g₋ = −c₋ vᵢⱼ,    vᵢⱼ = j R l + i Q a.

Indeed jP+iQ is an orthogonal sign change, the transformed weighted vectors must all point along the same unit vector R l + Q a, and both p and q are positive. Now the unweighted difference of the two diagonal block vectors of the pulled A sign, divided by two, is

    Σ i (g₊−g₋)/2 = Σ i vᵢⱼ/4 = Q a.

Its left side is independent of the B test. The two right sides differ because a is a nonzero multiple of k and (nnᵀ−mmᵀ)k=(n+m)/2. Contradiction. Compactness of U(4) makes the two-qubit optimum strictly smaller for t>0. This last argument is analytical. Its exact two-qubit optimum is open here.

## Physical interpretation

Indispensability here means that deleting any one of the three demands restores feasibility. It does not imply that an edge was removed, or that a state changed. The native overlapping frames already attain every stated native value in the original unchanged quartet. If every initially accessible distance is simply required to stay available where it already was, the identity suffices. A common separate allocation, or the corresponding compatibility requirement on the tests, is extra content. The loss compares descriptions and supplies no physical trigger, transfer, ordering or ongoing process.

**Next decisive question.** Can the existing informational data force compatible access to these particular distinctions in every admissible interpretation? The unchanged overlapping example defeats any argument based solely on the three native distances.

[Prospective checks](SCOPE.md) · [Controls](CONTROLS.md) · [Exact code](verify.py) · [Replay](REPLAY.txt)
