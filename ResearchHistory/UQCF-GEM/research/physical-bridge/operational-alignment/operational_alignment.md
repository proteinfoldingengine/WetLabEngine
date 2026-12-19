# Which distinguishability data protect alignment?

F16 / Q02–Q03 · OPERATIONAL-ALIGNMENT · GPT · 19 December 2026 Phoenix · conditional proofs and exact controls · independent review pending

## Answer

Preservation cannot create a universal requirement that unaligned data become aligned. Identity preserves even the most complete tests. Existing alignment in [PR 394](https://github.com/proteinfoldingengine/WetLabEngine/pull/394) at ac7de666a8f3431004b4de1b4107c7622a93c9c6 survives a common quantum channel preserving two binary trace distances. Without assuming a map, all binary comparisons of ordinary mixtures protect the shared coverage needed by [PR 393](https://github.com/proteinfoldingengine/WetLabEngine/pull/393), but need not protect exact alignment. One additional quantum reference test suffices to detect it.

Let A=L−S and B=R−S be nonzero Hermitian differences of normalized densities. Alignment means |B|=k|A| for some k>0, equivalently B²=k²A². It does not require parallel signed differences. Trace distance is half the trace norm. Binary discrimination at every prior is determined by trace norms of weighted differences. For context see [Jenčová, Recoverability of quantum channels via hypothesis testing](https://doi.org/10.1007/s11005-024-01775-2). No recovery theorem is needed below.

## One common process needs only two preserved distances

Let Φ be any positive trace-preserving linear map on the family’s ambient matrix algebra, including any quantum channel. If ‖Φ(A)‖₁=‖A‖₁, then

    |Φ(A)| = Φ(|A|).

Indeed the positive and negative parts of A have positive images. Equality of the trace norm to the sum of their traces forces these images to have orthogonal supports. To see this, the positive spectral projector of the output difference must capture all of the first image and none of the second. They are therefore its positive and negative parts. Apply this argument separately to A and B. Linearity carries the input proportionality to the output with the same ratio k. No phase, dimension or particular channel is selected. The common map and initial alignment are substantive premises.

The inherited same-sign triples satisfy B²=(2/5)A² for both signs, verified on the 81-dimensional inputs. Thus preserving the two equal-prior distances to the shared state suffices per triple. A channel cannot be inferred merely from matching lists of success probabilities.

## Ordinary binary comparisons, without a common map

**Individual pairs.** Consider the two pure triples with first states |0⟩ and (|0⟩+|1⟩)/√2. Their third states are respectively (|0⟩+ω|1⟩)/√2 for ω=exp(2πi/3) and (|0⟩+|2⟩)/√2. Pairwise squared overlaps are 1/2,1/2,1/4 in both, fixing every two-state discrimination curve by the rank-two eigenvalue formula √(1−4p(1−p)|⟨u|v⟩|²) for the weighted trace norm. The first triple spans two dimensions, the second three. Squared differences from the shared state are proportional only in the first. This general counterexample does not settle the narrower question for the six specific R27 inputs with their two local quartet geometries fixed.

**All mixtures.** Matching every binary comparison of convex mixtures at every prior is equivalent to preserving ‖Σ t_i ρ_i‖₁ for real coefficients, by separating positive and negative coefficients. This preserves positivity of each such combination because a Hermitian matrix is positive exactly when its trace equals its trace norm. In finite dimensions equality of the supports of two positive sums is equivalent to mutual domination by finite multiples. Thus coverage is preserved without specifying a dimension or numerical rank. Absolute ranks may change, e.g. by appending an independent mixed state.

For PR 393 take the uniform quartet averages μ_L and μ_R, each including the two shared alternatives. The amplitude in a column a is affine in a at fixed sign. Interpolating the right column from the shared and left columns gives squared coefficient norm 3/5. Interpolating left from shared and right gives 3. Cauchy–Schwarz applied along each direction yields

    μ_R ≤ (8/5) μ_L,     μ_L ≤ 4 μ_R.

Accordingly two tests suffice. Compare μ_R against μ_L with prior 5/13 on μ_R, then μ_L against μ_R with prior 1/5 on μ_L. Optimal success equals the larger prior in both cases. Matching these two values implies both order inequalities, excluding an extra direction occupied by only one group. The tests are sufficient, not claimed optimal. The averages are mathematical diagnostics. Physical availability is not derived. A common positive linear map already carries these inequalities forward without any separate preservation premise.

## All ordinary mixtures can conceal lost alignment

Take S=I/3, L=S+tX, R=S+tW, 0<t<1/3. Let X exchange basis vectors 0 and 1 and vanish on 2. In family one W is the Pauli Y on the same plane, zero on 2. In family two W exchanges 0 and 2, zero on 1. These are full-rank densities. For every real a,b,c the eigenvalues of aS+bL+cR are

    m, m+t√(b²+c²), m−t√(b²+c²),    m=(a+b+c)/3.

Even the complete spectra of all real linear combinations agree. The normalized Hilbert–Schmidt overlap of A² and B² is 1 in family one and 1/2 in family two. Hence equality of the scalar binary data alone cannot certify alignment. The counterexample compares different realizations. The channel theorem rules out a common channel taking family one to family two.

## A single reference-assisted comparison closes the gap

Define Q=Tr √(A²+B²), a=‖A‖₁, b=‖B‖₁ and d=√(a²+b²). Then Q≥d, with equality exactly at alignment. To prove this, stack A above B as a column C. Its trace norm is Q. Stack the unitary spectral signs of A and B weighted respectively by a/d and b/d into an isometry V, taking sign +1 on zero eigenvalues. Then Tr(V†C)=d. Equality in trace-norm duality forces C=V|C|. Indeed for each eigenvector of |C| with positive eigenvalue, the associated left singular vector must coincide with its image under V to attain real inner product one. Taking the two blocks gives |A|=(a/d)|C| and |B|=(b/d)|C|. The converse follows by substitution.

On a three-level reference let X and Z exchange respectively 0 with 1 and 0 with 2, vanishing on the unused level. The Hermitian matrix

    H = X ⊗ L + Z ⊗ R − (X+Z) ⊗ S

has off-diagonal blocks C and C† after grouping reference levels. Its trace norm is 2Q. Split each reference coefficient X,Z,−X−Z into positive and negative parts. The two positive sums obtained by grouping parts according to sign each have trace 2+√2. Normalizing gives two separable mixtures of the original states paired with reference states. Their trace distance is Q/(2+√2). This is an extra comparison resource, not a derived physical participant. At t=1/6 the two counterexamples give (√2−1)/3 and 1/6. Preservation of this single comparison and the two original distances preserves alignment in either direction without a specified map. Three reference levels suffice. No minimality claim is made.

## Audit

Run python operational_alignment.py with Python 3 and SymPy, assertions enabled. The standalone script checks the inherited operator identities, interpolation constants, pure-state ranks, symbolic pencil identity and exact reference distances. No sampling. The channel and reference results are analytical.

Next test whether the full cross-pair curves for the specific six-state family force coverage when the two local quartet geometries are held fixed but no common map or access to mixtures is postulated. The general pure triple is not a substitute for that restricted test.
