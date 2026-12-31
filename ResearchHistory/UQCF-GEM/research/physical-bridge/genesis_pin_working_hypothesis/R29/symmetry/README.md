# R29 Supplement D · What symmetry and memory can determine

31 December 2026 · Aaron Spradlin directed the research. GPT conducted the mathematical study. [Adopted R29](../../REVISION_29_ADOPTED.md) and [Supplement C](../selection/README.md) remain unchanged. This is a retrospective analysis. It makes no experimental, priority or numbered-stage claim.

**Answer.** A rule returning a single channel from the unordered data alone must respect their symmetries if changing coordinates cannot change the answer. Neither a single realized channel nor minimum memory follows from the data and global information preservation alone. However, we can replace the single-channel assumption by a conditional theorem. If each branch fits the ring data and the averaged channel respects the ring symmetries, a genuine choice among distinct channels requires at least **four** dimensions to implement the average with a pure initial record. This bound is tight. An exact additional observation can identify the special two-dimensional channel without assuming symmetry or minimality. The ring does not require that observation or its outcome.

**Independent AI review.** [Grok’s signed verdict](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8267918319) on the [frozen draft](https://github.com/proteinfoldingengine/WetLabEngine/blob/34828231f7a5ad753fa5056ac97bdf41b5a24f41/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R29/symmetry/README.md) was “reproduced and conditionally supported.” Grok checked the claims with separate exact arithmetic, replayed the frozen Python program and checked all five references below. The review covers the mathematical results. It did not rerun the historical Node script. The release adds verification coverage and clarifies the phase controls as detailed below. This is AI review, with no claim of human peer review.

**What could be tested.** At half attenuation and closing phase i, repeating the same operation before and after the channel predicts **34.375%** for the symmetric minimum and **32.03125%** for the four-channel average. The difference is 2.34375 percentage points. Both give 25% on the original §110 setting. Distinguishing those two models is a narrower question than identifying the channel among all compatible maps. The eight-setting test in D3 addresses the latter in the exact limit.

## What was supplied

This supplement integrates [the archived §§110–111](https://github.com/proteinfoldingengine/WetLabEngine/blob/ca6578e00c71c97170ec43758f9e2c2701283268/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/README.md). Their [verbatim text](sections-110-111.md) preserves the original pre-review status and chronology. The two sections below restate those calculations. D1–D3 extend them.

Use four levels with cyclic indices, E_jk = |j⟩⟨k|, and H_j = z_j E_(j,j+1) plus its adjoint for phases (1,1,1,z), z = −1 or i. Fix 0 < t < 1. Let D be the unordered set of eight pairs mapping (I ± H_j)/4 to (I ± tH_j)/4. A compatible completely positive trace-preserving map Φ must be unital and satisfy Φ(H_j)=tH_j, by taking sums and differences. These are hypothetical input-output conditions. Identity fails the specified attenuation, but static input geometry by itself still permits doing nothing.

Rank always means Choi rank of a full channel. It equals minimum discarded dimension in a pure-record isometric implementation. A channel of rank r has an isometry from r Kraus operators by adjoining orthogonal record labels, reversible on its image and extendible to a unitary. This tells us the least cost for that channel, with no rule requiring a choice of the cheapest channel. A mixed record, an external random seed, a branch label and memory across uses are different resources.

## 110. The source supplies a phase reference for a conditional diagnostic

The top projectors of the input states are P_j^± = (H_j² ± H_j)/2. Define the unread operation F_P(X)=PXP+(I−P)X(I−P), with neither outcome selected. For the two rank-two channels from Supplement C the map multiplies entries by a correlation matrix C with adjacent entries t, diagonal ones and opposite entries a=C02=1, b=C13=t² ± i(1−t²), with conjugates on reversal. Start with ρ₀⁺. Apply F at P₃⁺, use the channel once, apply F at P₂⁺, then read P₁⁺.

The first operation gives entry 13 equal to −conjugate(z)/8. The channel multiplies it by b and the next operation contributes b conjugate(z)/16 to entry 12. The return probability is 1/4 + Re(b conjugate(z))/16. For z=i and t=1/2 the two predictions are **19/64 and 13/64**. The difference is 3/32. With real z=−1, conjugation makes the pair indistinguishable by any sequence of real operations and real effects. Without the first operation all original outputs agree. Without the second the distinction after the first lies on an opposite pair invisible to the original edge reads. This argument is for the specified one-channel menu. The projectors require no newly calibrated phase, but applying these two operations remains an extra condition.

## 111. The unordered data give a unique covariant rank-two channel

Each diagonal sign matrix permutes the supplied pairs. So does the shift W taking |j⟩ to w_j |j+1⟩ with w=(1,1,1,conjugate(z)). If a single-valued assignment f respects a unitary change of presentation, then f(gD)=Ad_g ∘ f(D) ∘ Ad_g⁻¹. Substitution of gD=D forces covariance of the assigned channel. Covariance constrains how an independently defined law transforms. The assumption that the physical law is such a single-valued assignment remains open.

Under conjugation by the signs the Kraus support splits into a diagonal block and six distinct pair blocks span(E_jk,E_kj). This follows by vectorizing Kraus operators in the positive Choi matrix. Covariance makes that matrix commute with the conjugation representation. Averaging against sign characters isolates its blocks. The shift cycles the four adjacent blocks and exchanges the two opposite blocks. Below rank four the adjacent blocks are absent. At rank two, support entirely in the opposite blocks annihilates adjacent coherences and is impossible. The diagonal case gives an entrywise multiplier with a=b real by the shift. The correlation spectrum is

    1+2t+a,  1−2t+a,  1−a,  1−a.

Consequently 2t−1 ≤ a ≤ 1. Only a=1 gives rank two. Denote this channel by Φ★. Rank one would be a unitary, which cannot shrink H_j. No independent basis-population requirement was used.

The four cyclic translates of the plus choice in §110 have rank two individually and all satisfy D. Their uniform law is invariant under the specified signs and shift. Its averaged channel Φav has a=b=(1+t²)/2 and rank four. These conclusions survive the full unitary stabilizer of D. Any such symmetry permutes the H_j up to sign, hence permutes their squared supports. The nonzero intersections of distinct supports are exactly the four vertex rays. Thus the unitary is a relabeling preserving ring adjacency with diagonal phases. Diagonal phases cancel in conjugation of entrywise channels, and dihedral permutations preserve this four-member orbit. The unordered data admit a symmetric distribution over channels.

## D1. Which premises survive a direct counterexample?

Even a single deterministic channel depending on the data in a coordinate-independent manner need not have minimum rank. Consider

    Φdep(X) = t X + (1−t) tr(X) I/4.

The attenuation is recoverable as the ratio of output and input deviations from I/4. The channel respects every unitary, fits D and has rank 16 because its Choi matrix contains the strictly positive term (1−t)I₁₆/4. Even insisting on fixed populations admits a=b=t, rank four. This second rule is the convex combination of identity and full dephasing in the vertex basis recovered from D. Both integrate into globally reversible implementations. Neither symmetry nor preservation of global information forces the minimum. Conversely the two channels of §110 have minimum rank separately and violate cyclic covariance separately.

The compatibility and accessibility clauses in R29 distinguish tests of a supplied continuation and give lower bounds on its implementation. They do not rank the competing full maps by physical necessity. A stationary alternative is allowed before imposing D. No dynamic execution follows from solving the extension problem.

## D2. Sharp rank threshold for distinct compatible branches

**Theorem.** Let a probability law on channels have its support in the channels satisfying D. Assume only that its average is covariant under the signs and W. If its average has rank at most three, almost every branch is the same channel. Rank four suffices for a nonconstant law by §111. This is a theorem about channel-valued branches with exact data. Individual measurement outcomes may still be random.

**Proof.** Positivity confines each branch Choi support to the mean support almost surely. For each vector in a finite kernel basis the nonnegative quadratic form has mean zero. Thus it vanishes almost surely, and positivity kills that vector. Use the block argument in §111.

1. **Diagonal support.** At rank two the mean is Φ★. Every branch then has diagonal Kraus operators constant within each parity class, so it has opposite multipliers one and D fixes the adjacent multipliers. At rank three the mean must instead have a=b=2t−1. Its correlation kernel contains (1,−1,1,−1). For each compatible branch the same kernel equation gives a=b=2t−1 even if the branch need not respect the shift.
2. **One diagonal line and two opposite lines.** This remaining rank-three case has a Kraus list D₀,A,B, from the three rank-one blocks. D₀ is diagonal and A,B act only within 02 and 13 respectively with zero diagonals. Shift covariance fixes equal magnitudes of the diagonal entries. The adjacent images require d_j conjugate(d_(j+1))=t. Hence D₀=√t I up to phase, and trace preservation fixes the two nonzero entries of each of A and B to modulus √(1−t). Every supported branch has form Σ h_mn K_m X K_n†, with K=(D₀,A,B), h positive and the mean represented by h=I₃. On E01 the four possible terms give distinct matrix units 01,21,03,23. The reversed input E10 gives only their reversals. Matching H₀ fixes h₀₀=1 and forces h₁₀=h₀₂=h₁₂=0. Hermiticity and trace preservation give h=I₃.

These exhaust the possibilities. In particular, under the minimum rank of the **average**, separate branch determinism follows given covariance of the average and exact compatibility in every branch. At rank three a law also concentrates but the data need not pick which rank-three mean.

**Necessary control.** With only mean data, Φ★ is itself a mixture of identity and conjugation by diag(1,−1,1,−1) with probabilities (1+t)/2 and (1−t)/2. Neither branch fits the prescribed t. A unique reduced map therefore cannot establish unique underlying dynamics. Per-branch rank two alone is insufficient, as the rank-four average illustrates. No claim is made about minimum classical seed entropy or how a law is sampled.

## D3. Discriminating the two predictions with original operations

At t=1/2, z=i, the §110 diagnostic returns 1/4 for both Φ★ and Φav. It was designed for two individual branches. We instead use P₃⁺ for both unread operations around the channel, starting with ρ₀⁺ and reading P₀⁺. For a Schur channel as above the return is 1/4+(t+Re b)/16.

| Test | Φ★ | Uniform four-channel average |
|---|---:|---:|
| §110 setting | 1/4 | 1/4 |
| Repeat the P₃⁺ operation | 11/32 | 41/128 |
| Additional opposite plus preparation and return from Supplement C | 1 | 13/16 |

For the two source-derived operations the new gap 3/128 is optimal in this menu at these parameters. More generally F_P is the average of identity and conjugation by I−2P, a phase-weighted swap on that edge. An edge state after one such operation has at most one opposite coherence of magnitude at most 1/8. Pulling the edge effect back through the second operation gives at most one of magnitude 1/4. The two channels differ on opposite entries by (1−t²)/2. Pairing the two conjugate entries yields a bound (1−t²)/32, attained by the repeated operation. This read distinguishes the proposed means, not fresh random sampling from a fixed implementation of the identical average.

**An exact identification test without a symmetry or rank premise.** For each j start with ρ_j⁺, use P_(j−1)^s for both operations and read P_j⁺. Average the probabilities equally over both signs s and all four j. Put V=I−2P_(j−1)^+ and K_j=V H_j V†. The preprocessed state is I/4+(H_j+sK_j)/8. The pulled-back effect is a diagonal term independent of s plus (H_j+sK_j)/4. Both cross terms cancel on averaging signs. For any compatible channel, the score is

    1/4 + (t + mean_j r_j)/16,    r_j = tr[K_j Φ(K_j)]/2.

Unitality, trace preservation and the Schwarz inequality imply Hilbert–Schmidt contraction. Since tr(K_j²)=2, r_j ≤ 1 and equality requires Φ(K_j)=K_j. For z=i the four K_j give real and imaginary quadratures on both opposite pairs. Thus saturation at 1/4+(t+1)/16 fixes E02,E20,E13,E31. Equality in Schwarz for the K_j puts them in the multiplicative domain, hence the generated matrix units and their products are fixed. This fixes each vertex projector and forces diagonal Kraus operators. The opposite multipliers are one and D fixes the rest, yielding Φ★. Conversely Φ★ attains that score. For z=−1 only real opposite quadratures appear. Mixing identity with weight t and dephasing in the four opposite-pair plus/minus rays with weight 1−t also saturates while changing populations. Thus the phase condition is material. Diagonal sign changes only relabel the tests. Conjugation at z=−1 confirms the expected indistinguishability in §110. Changing z from i to −1 changes the product of phases around the ring, called its holonomy. The product is unchanged by rephasing the four basis vectors. The second saturating channel at z=−1 therefore rules out dropping the holonomy condition in D3.

This last test identifies a reduced channel from an **additional exact statistic**. The supplied geometry does not fix the score. The protocol requires operations and measurements and finite data cannot certify exact saturation. No external phase calibration beyond the ring was inserted.

## Evidence and attribution

- [Source verifier](https://github.com/proteinfoldingengine/WetLabEngine/blob/ca6578e00c71c97170ec43758f9e2c2701283268/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/verify.js) at ca6578e00c71c97170ec43758f9e2c2701283268, Git blob c85469465bf02ce455aee61c2764474b8b6fe15e. Node 24.24.0 replay gave 6,672,460 cumulative checks, largest residual 1.77×10⁻¹⁴. This count spans the historical script. It is not an independent test count for D.
- [Exact verifier](verify.py) and [replay](REPLAY.txt) use Python 3 and SymPy 1.14. Run `python verify.py` with assertions enabled. The draft enumerated 4,096 settings for each comparison and phase at t=1/2. Following review the release repeats the enumeration and the eight-setting test at t=1/4, 1/2 and 3/4 for both closing phases. It also checks all eight ring relabelings on the channel orbit, both sign choices of the mixed support and ranks 2, 3, 4 and 16 at t=1/11, 1/2 and 9/10. After rescaling the three Kraus basis vectors, seven entries of the H₀ output and two trace conditions give a 9 by 9 minor of determinant −1 for arbitrary opposite phases. Its unique coefficient matrix is diag(t,1−t,1−t), equivalent to h=I₃ in the proof's normalization. The general results rely on the proofs.
- The algebra uses [D’Ariano on covariant operations](https://arxiv.org/abs/quant-ph/0310024), [Chiribella on constrained positive-matrix extremality](https://arxiv.org/abs/2311.10929), [Girard et al. on Schur channels and rank](https://arxiv.org/abs/2003.14405), [Heinosaari, Jivulescu, Reeb and Wolf on channel extension](https://arxiv.org/abs/1205.0641) and [Rahaman on multiplicative domains](https://arxiv.org/abs/1701.06205). See the original sections for relational-phase references. The particular ring calculations fall within standard finite-dimensional quantum information theory.
- Falsifiers include a nonconstant law with every branch compatible and a covariant mean of rank three or less, or a different compatible channel attaining the eight-setting ceiling at z=i. Neither arbitrary rank minimization nor spontaneous physical initiation is derived.
