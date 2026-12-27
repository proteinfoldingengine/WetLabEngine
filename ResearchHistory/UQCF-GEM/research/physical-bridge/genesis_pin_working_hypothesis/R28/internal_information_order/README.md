# Can one quantum structure require an internal order?

F16/Q02-R28-INTERNAL-INFORMATION-ORDER · 27 December 2026 Phoenix · RAOP 1.2 · working R28 §5.10.7 · companion to [195]

[Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/1b02229e7c0630a52532c0f2ddd44b45338c5504/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/internal_information_order/SCOPE.md) · [Previous model](https://github.com/proteinfoldingengine/WetLabEngine/blob/03b4776f172057e0e50c0392608ae087f6326929/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#5106-can-a-signal-on-c-resolve-the-phase-ambiguity) · [Prior proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/3092d99c3cdcc90bc1c542baf0873433d6869141/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/polarized_third_qubit/README.md)

**A single stationary structure can force a strict order of information.** Every rank-two distinction on three qubits has at least three strictly ordered levels among its seven nonempty restrictions, with one exception up to local basis changes and permutations. A maximally entangled pair with a maximally mixed third qubit has exactly two. The fixed-AB family of §5.10.6 always gives a total order after grouping ties. General examples can contain incomparable pairs.

These are simultaneous descriptions of one object. The proof neither generates multiple global states in succession nor identifies an earlier or later state.

## 1. What is supplied and what counts as an order

Retain the three qubit factors of §5.10.6 and a rank-two orthogonal projector R. Use the same two mathematical alternatives σ=R/2, ρ=(I₈−R)/6. Both are fixed functions of R. Drop the AB condition except in §4 below. For S among A, B, C, AB, AC, BC, ABC, use the ordinary reductions σ_S, ρ_S. The whole pair is included. No new preparation or stored copy is posited.

For this test, S dominates T if

    ‖σ_S − tρ_S‖₁ ≥ ‖σ_T − tρ_T‖₁     for every t ≥ 0.

Here ‖·‖₁ is the sum of singular values. This tests every relative weighting, without choosing any one prior. Strict dominance means dominance with no dominance in reverse. A tie means mutual dominance, which need not mean identical matrices. Incomparable means neither direction holds. This is one well-defined comparison, not a claim that logic selects a unique ordering concept. An information level is an equivalence class under ties. A strict chain need not include every level.

The definition uses only spectra in this model. Its direction also has an independent meaning. One common quantum channel can exactly reproduce both target reductions from the corresponding source reductions if and only if the source dominates the target. This simulation test concerns existence of a mathematical map. It supplies no device, physical interaction or requirement to apply that map.

## 2. Exact equivalence of the three tests

For d=2^(3−|S|) put X_S=σ_S⊗I_d/d on the original space, restoring the original factor order. Define Y_S similarly from ρ_S. This is normalized trace bookkeeping. The sorted list x_S for X_S just repeats each eigenvalue of σ_S d times after division by d. Trace norms of embedded differences are unchanged. Moreover

    2 X_S + 6 Y_S = I₈,      0 ≤ X_S ≤ I₈/2,      Tr X_S = 1.
    ‖X_S − tY_S‖₁ = (1+t/3) Σ_i |x_S,i − z|,     z=t/(6+2t).

As t ranges over nonnegative numbers, z covers [0,1/2) and the endpoint follows by continuity. Equal sums give the same comparisons for H_x(z)=Σ_i max(x_i−z,0). For decreasing lists, let L_x(m) be the sum of the first m entries, including L_x(0)=0. Then

    H_x(z)=max_m [L_x(m)−mz],      L_x(m)=min_z [H_x(z)+mz].

The first equality keeps exactly the entries above z. The second holds by taking z between the m-th and next entries, with the endpoints for m=0,8. Thus the order is precisely majorization, x_S ≽ x_T, all sorted prefix sums at least as large. Unequal lists under dominance have strictly different purities, since Σ x_i² = 2∫ H_x(z) dz on [0,1/2]. The converse from purity alone fails.

If a trace-preserving completely positive map sends both source reductions to their targets, the inequalities follow by trace-norm contraction on Hermitian matrices. Indeed the positive and negative parts of the input have their traces preserved, and the triangle inequality bounds the output. Conversely, by the Hardy–Littlewood–Pólya theorem, majorization gives a doubly stochastic matrix D with D x_S=x_T. It also sends (1−2x_S)/6 to (1−2x_T)/6 entrywise. Taking diagonal entries in a common source eigenbasis, applying D and forming a diagonal matrix in a common target eigenbasis is a channel for both embedded alternatives. Composition with the normalized trace embedding and target partial trace gives the desired map on the native spaces. No noncommuting converse is assumed. Each local pair commutes by the displayed affine identity.

In particular, a larger subset dominates any subset it contains by partial trace. Equality in this comparison forces X_large=X_small. Indeed the smaller conditional expectation is the Hilbert–Schmidt orthogonal projection onto operators supported there with identity elsewhere. In a Pauli expansion this deletes all terms touching an omitted factor. The loss of purity is the squared norm of exactly the deleted terms.

## 3. The forced chain and its unique exception

Expand σ in tensor products P of I,X,Y,Z as σ=Σ_P s_P P/8, with s_P=Tr(σP), s_I=1. Write A_j for the sum of s_P² over strings with j nonidentity factors. Since σ has purity 1/2, A₁+A₂+A₃=3. Conjugation in the computational basis followed by the three Pauli Y factors produces a positive operator σ̃ and negates each single-qubit Pauli factor. Therefore

    0 ≤ Tr(σσ̃) = (1−A₁+A₂−A₃)/8 = (A₂−1)/4.

At least one pair ij carries weight β_ij ≥ 1/3, where β_ij sums the squares for support exactly ij. If α_j is the analogous one-qubit weight, then

    Tr(X_ij²) − Tr(X_i²) = (α_j + β_ij)/8 ≥ 1/24.

The same pair gains at least 1/24 over j as well. This is a bound on the embedded purity difference. It is not a trace distance or a bound on every step. It is sharp. Take ω=exp(2πi/3), u=(|001⟩+ω|010⟩+ω²|100⟩)/√3, v=X⊗X⊗X u, and R the projector on their span. Each single is uniform. On every pair σ has diagonal (1,2,2,1)/6 and only the two middle off-diagonal entries −1/6. The spectrum (1/2,1/6,1/6,1/6) gives equality for all six comparisons.

If ABC strictly dominates ij we have a three-level chain ABC ≻ ij ≻ i. Otherwise equality forces σ=σ_ij⊗I_k/2 by §2, so rank forces σ_ij pure. If this pure pair is not maximally entangled, σ_i is nonuniform and σ_k uniform. Hence ABC ≻ i ≻ k. This last comparison need not follow subset containment. If the pair is maximally entangled, all views other than ABC and ij have uniform spectra after embedding. Exactly two levels remain. Conversely any such Bell pair with mixed spectator realizes that exception.

The lower bound of three outside the exception is attained by the projector on |000⟩, |111⟩. The embedded spectra are uniform on ranks 2, 4 and 8. No uniform positive gap between all three levels follows. For a pure pair with Schmidt probabilities (1±ε)/2 and a mixed spectator, the middle-to-bottom embedded purity difference is ε²/8.

## 4. The whole earlier fixed-AB family

Use §5.10.6 with Tr_C R=(1+r)|Φ+⟩⟨Φ+|+(1−r)|Φ−⟩⟨Φ−|, 0<r<1 and Φ±=(|00⟩±|11⟩)/√2. Put k=|c|, h=|u|² and a=√(k²+h) in that section's vector notation. Earlier identities give c perpendicular to u, a² ≤ 1−r² and u×v=rc. In particular a<1 and k>0 requires h>0. The embedded eigenvalues of X are as follows.

| S | Sorted values and multiplicities |
| --- | --- |
| ABC | 1/2 twice and six zeros |
| AB | (1+r)/4 twice, (1−r)/4 twice and four zeros |
| AC, BC | (1+a)/8 four times and (1−a)/8 four times |
| C | (1+k)/8 four times and (1−k)/8 four times |
| A, B | 1/8 eight times |

For example, σ_AC=[I⊗(I+c·τ)+Z⊗(u·τ)]/4 in the physical bases. Each block has Bloch length a. This gives the table directly. The rank-two uniform list strictly dominates AB because r<1. AB strictly dominates the uniform rank-four list since r>0. This list in turn strictly dominates AC and BC because their largest entries are below 1/4. In particular the AB versus AC comparison is forced even though neither subsystem contains the other.

    ABC ≻ AB ≻ AC ∼ BC ≽ C ≽ A ∼ B.

AC ≻ C exactly for h>0. C ≻ A exactly for k>0. Thus at k=h=0 there are three levels, at k=0<h four, and at k>0 five. The original silent Q already has three. At r=3/5 the prior quarter turn gives four, and the prior polarized example with k=1/5 and h=3/25 gives five. Their ordinary trace distances in the five-level example are 1, 11/15, 4/15, 2/15 and 0 in descending order. Zero describes a view unable to distinguish the alternatives. It is still a distinct information level. These counts do not count moments or distinct global states.

## 5. Attempts to break the interpretation

**Different distances can hide incomparability.** Drop only the fixed AB input. Put u=(3|000⟩+2|011⟩+|101⟩)/√14, v=(X⊗X⊗X)u and let R project onto their span. The supports of the vectors have opposite parity. Tracing out one qubit gives

| Pair | Sorted eigenvalues of σ on the pair, times 28 | D(σ,ρ) there |
| --- | --- | ---: |
| AB | 9, 9, 9, 1 | 2/7 |
| AC | 16, 4, 4, 4 | 3/7 |
| BC | 25, 1, 1, 1 | 6/7 |

BC dominates both. AC leads AB in the first partial sum, 16>9, and loses in the first three, 24<27. The equal replication and rescaling preserve these inequalities. No single channel in either direction works for both alternatives. This rules out inferring a total order just from three different distances.

**Equal distances can hide strict order.** Take the orthogonal vectors (3|000⟩+|111⟩)/√10 and (√7|010⟩+√3|101⟩)/√10. The diagonal of σ_AB is (9,7,3,1)/20, and σ_A has diagonal (4,1)/5. Both distances equal 2/5. AB strictly dominates A by containment and the unequal embedded spectra.

**Which assumptions matter?** With rank four, the complementary normalized states (I±Z⊗Z⊗Z)/8 agree on every proper subset. With no distinguished factors, every rank-two projector on an eight-dimensional space is unitarily equivalent to every other. The Bell and repetition examples then cannot be told apart intrinsically as bare projectors. The supplied qubit structure matters. The comparison commutes with relabeling the factors and with independent changes of basis. The proof selects no particular receiver.

**History test.** Hold R fixed. This realizes every inequality and every tie at once. Even the complete five-level order is compatible with identity. A chain is directional as an exact information comparison, but supplies no physical execution, clock, observer, transition, or multiple realized configurations of the whole. An assertion that these levels are traversed would need independent justification.

## 6. Background and reproduction

The comparison of state pairs is established background. See [Buscemi, Sutter and Tomamichel](https://arxiv.org/abs/1907.08539). We use the [Hardy–Littlewood–Pólya equivalence, Theorem 3.1 in this exposition](https://www-cs.stanford.edu/people/rajatb/robustranking.pdf#page=5) and the three-qubit [state inversion bound in Wyderka and Gühne](https://arxiv.org/pdf/1905.06928). The chain classification and checks are given explicitly here. No priority claim.

[Exact arithmetic](exact.py) · [Random subspaces](stress.py) · [Initial failures](FIRST_RUN.txt) · [Replay](REPLAY.txt) · [Scope](SCOPE.md)

Python 3.12.16, SymPy 1.14.0, NumPy 2.3.5, assertions on. Run `python exact.py && python stress.py`. Programs frozen at 4c0374d44527a77009c02feea321cd1cd4c527c9. The first exact run failed formatting a symbolic integer as binary. Converting the index to a Python integer at a46c01d65b0f93146e5236c03587f549203d203d exposed structural inequality between algebraically identical complex entries. At 3a7c6bb3839fa48df27ddb82cb96cb91a3ee50f6 the verifier simplifies the exact Hermitian residual to zero. Both failures are recorded. No change to the sample, inequalities or tolerance.

Both corrected runs and a fresh retrieval from the corrected commit matched 526 bytes with SHA-256 `61ddab10af06e81ebf12e33a6165f4d8ea5e43a9e5f80c2e54eb6d2d9f649107`. The 240 general and 120 fixed-AB samples check all 49 ordered comparisons per sample at every spectral breakpoint. The fixed-AB random samples are generic polarized instances, with boundary cases covered separately in exact arithmetic. These computations check the derivation.

**Next question.** Can the same relationships determine the needed factorization, or an equivalent family of comparisons, without supplying three qubits? The bare-projector control is an obstruction.
