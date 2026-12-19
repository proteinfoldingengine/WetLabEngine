# Simultaneous protection and the phase content of a distinction

F16 · proposed Q01-R27-PHASE-PROTECTION · 19 December 2026 MST · [coordination](https://github.com/proteinfoldingengine/WetLabEngine/pull/284) · conditional mathematics · independent scientific review pending

**Protection alone does not force an inaccessible phase to become consequential. A nonzero distinction in any common output of the archived quartet already requires phase sensitivity across at least two of its three intrinsic intersection lines.** This implication requires no minimum-loss premise. It does require a distinction. It gives no onset or direction in time.

## Which directions are protected?

Use the [archived four rays](ALIGNMENT.md) q₀,…,q₃. The three ways of pairing them give three geometric lines. Each line is the intersection of the planes of its two pairs. Write P for the orthogonal projector on the line and R = I−P on the occupied span.

For a common output E call a line protected against phase sensitivity when E(P X R) = 0 for every operator X. Equivalently E is insensitive to relative phases across the line and its orthogonal complement. For complementary descriptions N and E this means N perfectly separates the line from its orthogonal complement, by the [shared-direction result](SHARED_DIRECTION.md). This is a diagnostic definition with no instruction to perform an operation. Protection is tested separately for each line on the same E.

## A phase test using only the original alternatives

The normalized originals have the unique dependence q₀−q₁−q₂+q₃ = 0 in the archived coordinates. For any minimally dependent quartet write Σ cᵢ qᵢ = 0. In pairing ij|kl the vector cᵢ qᵢ + cⱼ qⱼ lies on the common line. Hence

    cᵢ R qᵢ = −cⱼ R qⱼ.

Neither perpendicular component is zero. Their norms agree precisely when |cᵢ| = |cⱼ|. For unit rays this also gives equal norms along the line. After removing an overall phase, the two vectors then differ only by a relative phase between the line and a common perpendicular direction. This is a property of the actual rays. It does not assume a phase rotation takes place.

The archived coefficients all have equal magnitude. Each of the six differences Δᵢⱼ = |qᵢ⟩⟨qᵢ| − |qⱼ⟩⟨qⱼ| therefore satisfies PΔᵢⱼP = RΔᵢⱼR = 0 for its own pairing line. No symmetry law was imposed. Equal participation follows from these particular columns and is not guaranteed by arbitrary distances or dependencies.

| Intersection | Original pairs testing relative phase | Number of 14-loss patterns protecting this line |
|---|---|---:|
| 4 | 01 and 23 | 12 |
| 5 | 02 and 13 | 2 |
| 6 | 03 and 12 | 2 |

## Two required phase contrasts

Let dᵢⱼ be the trace distance between the E outputs of i and j. For each pairing define Sᵣ as the larger of its two d values. For example S₄ = max(d₀₁,d₂₃). For any permutation r,s,t of 4,5,6,

    Sᵣ ≤ Sₛ + Sₜ.

Indeed each edge in pairing r closes a triangle with one edge from each other pairing. The result uses only the triangle inequality, so the metric step applies to any common output description with a distance. Consequently:

* If two intersection lines are protected, all four E outputs coincide. The reverse need not hold for inputs outside this quartet.
* For maximum output distance S > 0, at least two lines have a phase contrast of at least S/2. If one line is protected, both other maxima equal S.
* The factor 1/2 is sharp outside the minimum-loss restriction. The verifier constructs a Hermitian T with expectations −1,1,0,0 and positive binary effects (I ± T/100)/2. Their diagonal probability outputs give maxima 1/100,1/200,1/200. This example certifies sharpness, without requiring a physical readout.

For a quantitative link to N, write m for the line vector and x for the normalized perpendicular component of pair ij. Its input distance Dᵢⱼ is the absolute off-diagonal coefficient of Δᵢⱼ in this basis. Then

    dᵢⱼ ≤ Dᵢⱼ ‖E(|m⟩⟨x|)‖₁ ≤ Dᵢⱼ √(1−D_N(m,x)²).

The first bound is the trace norm triangle inequality. The second follows by maximizing the joint overlap over a unitary on E using trace norm duality, then contracting trace distance to N as in the [contrast proof](ADJACENT_COST.md). Thus each positive original phase contrast certifies an actual failure of perfect separation in N. No new probe state is required to witness the E contrast.

## What coexists in one minimum-loss configuration

At exactly 14 reductions among the original 21 comparisons with nonconstant E, the [previous result](HIDDEN_PAIRS.md) gives E(X) = tr(X)σ + tr(HX)(τ−σ). The Hermitian H is derived up to affine rescaling from the seven surviving comparisons. A line is protected exactly when it is an eigenline of H. For all 16 patterns the eigenvalues are distinct. Hence there are three mutually orthogonal protected eigenlines in the occupied three-dimensional space. Exactly one is among the three geometric intersection lines. The other two intersection lines each have two nonzero original phase contrasts, all equal to D(σ,τ).

These statements are compatible. The geometric lines are fixed by the input. The protected eigenlines depend on the surviving comparisons. Taking protected lines from different realizations and demanding all their protections in one realization would add a constraint. Even in one realization, the relative phase across one decomposition can be encoded in populations in a different basis.

## Does anything have to become accessible?

No. The original geometry admits constant E and fully preserving N. The 14-loss configurations also admit a static description keeping the actual protected eigenlines and all existing contrasts unchanged. Moreover, if E kills a cross term, every further map of E alone still kills it by linearity. An enlarged description may reveal that phase, subject to the [three-surviving-edge threshold](SHARED_DIRECTION.md). The existence of the enlargement does not follow here. No receiver, interaction, activation or temporal law is derived.

Run [phase_protection.py](phase_protection.py) with overlap_cost.py in the same directory and Python with SymPy, assertions enabled. The [exact output](PHASE_PROTECTION_REPLAY.txt) checks all six cross terms, all equality patterns, the sharpness example, and the 16 simultaneous protection classifications. No experimental verification is claimed.
