# Noncommuting successor continuation: sharp concurrence bound and phase-reference boundary

Exploratory author continuation of PR349 (bbb9182c527fec7b2dbb207311c47d77253b11bf), building on PR348's transferred loss support. Frozen scope 693269a1c25b7096838b07bf29834a623a48a276; executed numerical evidence commit f32444d91f4aba33238aefb5692e555d05c0bb58. The pre-execution analytical results are disclosed in that scope. UQCF AGENTS.md at the parent was read. This is an unnumbered bounded investigation, not a certified stage, native physical derivation, complete foundational-stack replay, independent external review or merge. **Native bridge NOT_DERIVED.**

## 1. Declared conditional interface

Grant the earlier coherent loss record with normalized logical encoding R into the three loss coordinates, RR†=I−chi chi†, chi=(sqrt(3),sqrt(2),sqrt(6))/sqrt(11) in PR348's loss order. To isolate the continuation question, choose a real orthonormal basis for this same two-dimensional support. Replacing the basis of the logical input by a unitary does not change the singular values, Bell-input weights or universal exact-recovery measures used below. This audit starts with the derived support and does not execute a new full stopped-writer/transport chain.

Use the original coordinate-plane instrument K_i=P_i/sqrt(2), P_i=I−|i><i|, as in PR349. We grant arbitrary carrier-only unitary rotations U_w before a subsequent instrument, possibly depending on the full previous resolved word w, without new quantum memory, additional unknown-state copies, coherent access to discarded outcome registers, or intermediate nonunitary feedback. This is a strictly conditional resource model that grants more control than has been derived physically. Each next event is still the same coordinate-plane measurement; all its outcomes are included. For a given word let A_w be the cumulative 3-by-2 logical-to-carrier Kraus matrix. The initial unrotated projection is kept identical to PR349 in the three main comparisons.

## 2. Universal averaged entanglement bound under any such rotations

Define g(A)=sqrt(det(A†A)), with g=0 at rank less than two. This is the product of the two singular values. For a rank-two A, write A=J L with J an isometry onto its support and L an invertible 2-by-2 matrix; let h be a unit normal to that support. Then g(A)=|det L|. The two columns of UJ and their orthogonal normal Uh form a unitary frame. The complementary minor identity gives |det of the two rows of UJ other than i|=|(Uh)_i|. Consequently
    g(K_i U A)= g(A) |(Uh)_i|/2.
For rank-deficient A the same zero identity holds because multiplication cannot increase its rank. Summing all three outcomes and applying Cauchy-Schwarz:
    sum_i g(K_i U A) <= (sqrt(3)/2) g(A).

This is an algebraic theorem for every U and every A in the stated interface; it does not rely on the finite grid. On a normalized logical Bell input (logical qubit and an inert reference qubit), word probability is p_w=Tr(A_w†A_w)/2. Conditional pure-branch concurrence, defined as 2 sqrt(det(reduced normalized reference state)), satisfies p_w C_w=g(A_w). Thus G_n=sum_w g(A_w) is the average concurrence across all resolved outcomes. Iterating the inequality on the actual branches, even with adaptive history-dependent U_w, gives
    G_n <= (sqrt(3)/2)^n  if first-step rotation allowed;
    G_n <= G_1 (sqrt(3)/2)^(n−1)  if first step unrotated,
    G_1=(sqrt(3)+sqrt(2)+sqrt(6))/(2 sqrt(11))=0.8435916732271553.
No physical time is implied by n.

For arbitrary outcome-conditioned final CP recovery to the original entire unknown logical qubit, the exact universal success coefficient per word is at most the smaller eigenvalue of A_w†A_w (the rank-one target Choi and trace-nonincreasing inverse-filter argument of PR349). This value is achievable by a supplied inverse filter on rank-two words and zero on rank-one words. The total optimal recovery probability for each given policy is therefore sum_w lambda_min(A_w†A_w), which is <=G_n. The theorem supplies an upper bound for all allowed unitary policies, not a tight optimization of final recovery probability.

In particular, an unknown entangled logical state cannot retain a nonvanishing average concurrence or a nonvanishing probability of exact universal recovery indefinitely under this resolved-carrier interface, even granting optimal adaptive unitary rotations. This is not an obstruction to all quantum recurrence: coherent outcome custody, new degrees of freedom, new physical instruments, nonunitary dynamics between steps and response-specific distinctions are outside the theorem.

## 3. A noncommuting constructive continuation and its limits

The original record_dilation.py fourier_matrix(3) returns the normalized discrete Fourier matrix. Using that matrix as a carrier gate before each projection after the first is a new supplied composition, not the original function's autonomous use. Every coordinate normal is mapped to a flat vector of component magnitudes 1/sqrt(3). All finite words are rank two, since every conditional minor is nonzero, and equality is attained in the average-concurrence inequality at every step after the first. Thus avoiding rank collapse is possible while information becomes increasingly difficult to recover. The commuting control has G_n=G_1(1/2)^(n−1) and exact recovery 2^(−n), as in PR349.

The executed depth-eight comparison:
| policy | rank-two words out of 6561 | average concurrence | exact heralded recovery |
|---|---:|---:|---:|
| No rotation | 3 | 0.006590559947087 | 0.00390625 |
| Fourier after first step | 6561 | 0.308209986324478 | 0.074328930151033 |
| Prior-support-derived flat mixer after first step | 6561 | 0.308209986324478 | 0.074328930151032 |

The Fourier and candidate mixer recovery values agree at all enumerated depths 0..8; no theorem of equality of recovery probabilities at every depth or over every possible flat mixer is asserted. All three maintain total probability one. The old settled carrier marginal, if one grants the PR348 loss-side product, cannot be altered by a trace-preserving operation confined to the pointer; we have not derived an operation acting only on that block of the actual complete joint writer, nor a native invocation, survival/loss-coherence contract or true physical idle test.

## 4. Why the next rotation needs more than the current support

Original subspace_holonomy.direct_rotation requires I−(P−Q)^2 to be positive definite. For two different coordinate planes the metric has two zero eigenvalues. Original event_geometry.canonical_transport likewise requires distinct *nonorthogonal* rank-one rays; different coordinate-plane normals have zero overlap. The original helpers cannot directly transport between those orthogonal normal rays under their declared domains. Source was inspected at its pinned revision; this is a mathematical domain test and not a stock Python invocation or a repo-wide absence audit.

More generally, consider a deterministic unitary-valued rule covariant under unitary changes of frame, whose only operands are the coordinate projector family and the current selected coordinate plane. Independent diagonal phase transformations D leave those operands fixed. Hence U must satisfy DUD†=U, or at most equality up to a physically irrelevant overall phase. In the latter case determinant equality forces the phase into the discrete third roots of unity, and continuity on the connected phase torus (the proportionality phase is uniquely determined by the matrices) makes it identically one. Thus U commutes with all diagonal phases and must be diagonal in the coordinate basis. Such a unitary cannot mix the omitted coordinates, and the rank-collapse problem persists. This no-go is scoped to deterministic covariant unitary selection from those projector operands; it does not exclude a covariant random distribution over rotations or additional physically accessible relational operators. The Fourier matrix's relative phases and label ordering are supplied in the above benchmark.

A conditional alternative uses the earlier actual support, if its projector is still physically available as an operator:
    Q=chi chi†,   S_ij=Q_ij / (3 sqrt(Q_ii Q_jj)),
    U_Q=I+(omega−1) S,    omega=exp(2 pi i/3).
S is the rank-one projector onto the equal-modulus ray with the component phases of chi, and U_Q is unitary with every entry of magnitude 1/sqrt(3). The construction is covariant under independent diagonal rephasings and label permutations of Q. It has exactly the same optimal concurrence factor. It uses the prior relative phases rather than selecting an unrelated Fourier basis. But it is a new constructed diagnostic, not an unchanged inherited caller. In particular the prior support operator must be available after the previous event changes the actual state support to a coordinate plane. It cannot in general be reconstructed from that new support alone, or measured exactly from one unknown state. The choice of omega rather than its conjugate, the rule selecting this operation, and physical access/invocation remain supplied. This identifies a sharper missing premise: custody of the relational reference itself, not merely existence of an abstract matrix.

## 5. Executed numerical evidence and readback

This packet intentionally uses clean-room JavaScript calculations based on the inspected pinned source formulas, not an execution of the original Python modules. Original archive pin 33710b92f7d89e6bdc73c31d49f0fe50c6010c38. Source identities inspected: record_dilation.py 2b722dc944b0c36361265fcdc6e37bc2d841067b; closed_process_selection.py f2228278b43e7d174322e82135d899fe49fdd315; event_geometry.py c1dd465dcf8e7cb9f4dacc4c3e7a798ae870185f; subspace_holonomy.py b98ed71c7faa01a501c6de62b269d4b5ff2645c5. No original file modified. Numerical audit seed 349350:
- all 9,841 word records at depths 0..8 for each of three policies, 29,523 records total, complete base-3 indexing;
- 61,548 numerical equality checks (max residual 2.6478819137309983e-14) and 29,932 inequality checks;
- 256 random complex unitary frames and rank-deficient controls; one adaptive tree through depth five; 24 gauge/permutation controls; six orthogonal transport-domain pairs;
- seven rejected corrupted-certificate cases (missing row, extra duplicate row, wrong probability, determinant, recovery, rank, substitution). The second component-wise full-universe reconstruction compared probability, rank and smaller Gram eigenvalue, and used 1e-8 tolerance for the square root of a near-zero Gram determinant to avoid cancellation; primary residual checks on the determinant itself and other equality tests used 1e-10. This secondary-verifier tolerance differs from the scope's nominal 1e-10 and is explicitly disclosed. No external independent verifier or stock runtime pass is claimed.

Exact source [audit.js](audit.js) blob fd3962af43baccb7053c7b740bb5101bae4359e9 and [actual result.json](result.json) blob 08338c4f229888b795e076e6d68b5b701acc05ab, run using the Code Mode JS host; Node-compatible replay source prints the JSON. Complete executed certificates, fetched back and checked by exact Git blob identifiers and decoded content:
- certificate_commuting.json, blob 787e0f7f66fb178f389483dc2fcc95067b275966, 9841 rows, 19709 supplementary readback scalar checks, max 8.66e-15;
- certificate_fourier.json, blob cf852c89994d308f0c8f8c53eab9408049ce20e7, 9841 rows, 19700 supplementary readback scalar checks, max 2.65e-14;
- certificate_support_mixer.json, blob 2a24114438a86c625678a23cfd947185b893838a, 9841 rows, 19700 supplementary readback scalar checks, max 2.64e-14.

The supplementary readback recomputed closed word determinant/rank and level probability/concurrence sums, and checked recovery bounds and the commuting exact-recovery identity. It is not an independent replay of the entire matrix calculation. The original executed result and the separate readback counts are not combined into a new headline test count. No GitHub Actions or Gemini call; cap blocker unchanged.

## 6. Next distinguishing test

Find whether the original occurrence produces a physically retained phase-bearing relation that remains available to an existing consumer after the selected coordinate-plane event. The current coordinate planes cannot determine the needed unitary alone. Even granting the strongest allowed rotations, whole-state recovery in the resolved carrier decays, so test coherent outcome custody or a precisely specified smaller consequential response rather than demand indefinite complete-history retention. Do not add a phase reference, scheduler, stochastic selection postulate, or new gate and call it derived. Native bridge NOT_DERIVED.