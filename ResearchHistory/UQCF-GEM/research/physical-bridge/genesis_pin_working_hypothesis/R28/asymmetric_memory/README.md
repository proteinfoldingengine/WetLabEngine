# Can one record retain a distinction the other cannot recover?

F16/Q02-R28-ASYMMETRIC-MEMORY · working R28 §5.10.14.2 · analytical companion to [195] · 27 December 2026 Phoenix · GPT

**Yes for unequal access within a stationary whole.** The original example already forces a third-record contrast visible perfectly from one description and wholly invisible from another. A separate theorem identifies the least occupied rank on two equally sized qubit factors with equal local spectra for a one-sided exact answer about the whole spectrum. In a matched example the carrier, answer and asymmetry are determined together. None of these facts establishes that a record once knew more than it does now.

## 1. An unchanged example with a third source

Use the [original stationary family](https://github.com/proteinfoldingengine/WetLabEngine/blob/132e945be9ec08ddbe72165b396af3011c4daabe/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/stationary_records/README.md) and the [separate-encoding analysis](https://github.com/proteinfoldingengine/WetLabEngine/blob/702324d6ecfd638c8b9305e7744d23cc86302db4/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#510141-can-one-distinction-require-a-separate-memory). In the full representation all 64 combinations of three four-valued answers correspond to nonzero subspaces. On the given state the occupied triples are

| A | B | C | Weight |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 1/4 |
| 0 | 0 | 1 | 1/4 |
| 1 | 1 | 2 | 1/4 |
| 1 | 2 | 3 | 1/4 |

The numbers of occupied answers identify the three descriptions without naming them in advance. Use the middle record B as the target. The **only** two distinct B answers giving the same A answer are 1 and 2. Thus the unresolved comparison is intrinsic up to reversal. It also occurs between separate mathematical carriers. C reads this pair as 2 versus 3. Every effect in the spectral algebra of A assigns the same expectation to both branches, since both have A=1. With their equal conditional weights, minimum errors are 0 on C and 1/2 on A. The comparison is conditional on these two B answers. No postselection is performed. For the entire three-valued B, minimum errors are 0 and 1/4 respectively. Four of the eight binary functions of B separate the pair. Each incurs error 1/4 on A and zero on C. The others are already functions of A.

This is a general feature of a strict nested chain with A determined by B and B by C on its joint support. Some A answer must group at least two occupied B answers. Each such contrast is invisible to A and resolved by C. There need not be a unique contrast in other chains. For the common bit in §5.10.14.1, in contrast, all three recover it. An exact duplicate of the **same** bit cannot at once be missing from one of the two putative copies.

## 2. A test independent of the choice of a target record

For the remaining results take the four flat markers from [§5.10.14.1](https://github.com/proteinfoldingengine/WetLabEngine/blob/c077ec429101e4ca9c88655906a46047a7347119/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/internal_memory/README.md). Each line through (1,1) or (2,1) gives its projector L and the two markers L⊗I/2 and I⊗L/2. A fifth density matrix ρ is spectrally distinct from the markers. These five operators are supplied as an unordered set. The tensor coordinates display the examples. Joining noncommuting markers recovers two disjoint edges. The two nonorthogonal, distinct lines on each edge generate a full two-dimensional matrix algebra. Indeed the off-diagonal entries of one line in the eigenbasis of the other are nonzero, giving both off-diagonal matrix units by multiplication with the spectral projections. Thus the data recover two unordered complementary factors, called L and R below. The markers are essential relational input. Physical access to an algebra is not inferred.

A **spectral answer** is a nonconstant binary function of the distinct positive eigenvalues of ρ. Retain each whole eigenspace and ignore null space. This choice of target class follows §4.19.32. We inspect all such answers, without ordering labels by size or naming a basis inside degeneracies. For the two groups of eigenvalues let the respective parts of the spectral sum be ρ₀,ρ₁. A carrier can recover the answer exactly iff the two positive restrictions have orthogonal supports. In fact a binary effect E for answer zero must equal identity on the first support and zero on the second, since both nonnegative error terms must vanish. Conversely the support projection works. Only static restrictions enter this criterion.

If Tr ρ₀=p ≥ q=Tr ρ₁, write T₀,T₁ for the restrictions on the carrier being tested. Best success is the maximum of

    q + Tr[E (T₀−T₁)]      over 0 ≤ E ≤ I.

Always guessing zero gives p. It is optimal exactly when T₀−T₁ is positive semidefinite. If a negative eigenvalue exists, exclude its direction from E=I. Complete blindness requires the stronger equality T₀/p=T₁/q. Throughout, p,q are the actual branch masses, unless an equal-prior comparison is explicitly stated.

## 3. Why the two earlier matched states tie

In any two-dimensional support K in two qubits, put τ=Π_K/2. For **every** pair of states σ,ν supported there, with D half the trace norm of the difference,

    D_L² − D_R² = 2 (Tr τ_R² − Tr τ_L²) D².

For a nonzero difference diagonalize σ−ν as D times the difference of two orthogonal unit ray projectors spanning K. Let Xᵢ,Yᵢ be their restrictions to L,R. Each pure ray has equal marginal purities by its Schmidt decomposition. For a traceless two-by-two Hermitian Z, (‖Z‖₁/2)²=Tr(Z²)/2. Expanding the two squares gives the formula since τ_L=(X₀+X₁)/2 and likewise on R. The zero difference is immediate.

For rank-two ρ with eigenvalues a,b>0 the same coefficient equals (Tr ρ_R²−Tr ρ_L²)/(2ab), by expansion in its eigenbasis. Equal local spectra therefore force a tie for every contrast supported there, including all contrasts in the two rank-two examples of §5.10.14.1. Perfect recovery on one side would give distance one on the other as well. A flat rank-two state has no nonconstant spectral answer. Rank one has none either. The identity also shows that if the purities differ, the less pure side of ρ has strictly greater trace distance for every distinct pair within K. Greater distance alone need not give zero error.

## 4. Rank three and the exact threshold

**Theorem.** Let a rank-three two-qubit state have the same two local eigenvalues p>q=1−p>0. A nonconstant occupied spectral answer perfectly recoverable on L is possible for every p in (1/2,1). In that case it is unique up to reversal, is the middle positive eigenvalue versus the other two, and no nonconstant spectral answer is perfectly recoverable on R. There is a realization in which R cannot beat always guessing the majority **if and only if p>2/3**. These are existence and classification claims within this class, not a guarantee from p alone.

**Necessity and normal form.** Exact recovery on a qubit forces the two restricted parts to have orthogonal one-dimensional supports. Positivity implies that each whole part is supported on its respective local line times the opposite qubit. For example zero trace on the orthogonal sector annihilates that sector under the positive square root. Thus in a suitable basis

    ρ = |0⟩⟨0| ⊗ T₀ + |1⟩⟨1| ⊗ T₁,
    Tr T₀ = p,    Tr T₁ = q,    T₀+T₁ = M = diag(p,q).

If T₀ had rank one, its eigenvector of weight p would attain the largest Rayleigh quotient of M. T₁ must annihilate that vector, leaving total rank at most two. Hence T₀ has rank two, T₁ rank one. Write T₁=q vv* for a unit v and t=|v₀|² in the heavy basis of M. Direct determinants give

    det T₀       = q(p−q)t,
    det(T₀−qI)   = q(p−q)(t−1),
    det(T₀−T₁)   = q[2(p−q)t−p].

Rank three requires t>0. At t=1 the q eigenvalue crosses both groups, forbidden for a function of whole eigenspaces. Therefore 0<t<1. The first two determinants and trace p show that the eigenvalues α,β of T₀ satisfy α>q>β>0. The only possible answer on L separates q from α,β, since the two occupied local lines are fixed by the nondegenerate marginal. On R the α and β eigenvectors form a basis. The q vector has nonzero overlaps with both, since v is not an eigenvector of M or T₀ when 0<t<1. No separation into two orthogonal groups is possible on R.

**Sufficiency and bound.** Every 0<t<1 gives a positive T₀ with those inequalities and thus the displayed exact answer on L. Since Tr(T₀−T₁)=p−q>0, the last determinant is nonnegative precisely when

    t ≥ p/[2(p−q)].

Such a t below one exists exactly when p>2q, or p>2/3. At p=2/3 the putative equality would require the excluded spectral collision. For any smaller p in the domain, R can improve on the majority guess even though it cannot be perfect. For larger p both regimes occur at different t. With equal priors on the two answers, their normalized R states have distance

    D_R² = 1 − (p−q)t/p²,

by taking minus the determinant of (M−vv*)/p. This is strictly between zero and one. No advantage at the actual weights therefore does not mean absence of information. This is the minimum rank for one-sided **exact spectral** recovery under the equal-local-spectrum premise, including for the stronger baseline-error example when p>2/3.

## 5. Matched controls and a numerical instance

At p=8/11 and t=4/5 the two blocks of ρ are

    T₀ = [[28,−6],[−6,12]]/55,    T₁ = [[12,6],[6,3]]/55.

Their sum is diag(8,3)/11. The two global block spectra are (6,2)/11 and (3,0)/11. The uniquely recoverable bit asks whether the eigenvalue is 3/11. L is perfect. On R the difference is [[16,−12],[−12,9]]/55, positive semidefinite of rank one. Its best error is 3/11. The distance between the normalized alternatives on R is √5/4. Swapping the two factors exchanges these scores. That swapped display is a relabelling of the same unlabelled structure.

There is a genuinely different control with **the same full spectrum and both marginal matrices**. In order 00,01,10,11 use

    ρ_null = [[11,0,0,√11],[0,5,1,0],[0,1,5,0],[√11,0,0,1]]/22.

Its even block has eigenvalues 6/11,0 and its odd block has 3/11,2/11. All three occupied eigenvectors have Schmidt rank two. No nonconstant spectral question is perfectly readable from either factor. The 3/11 eigenvector is the symmetric odd line. On either factor its weighted restriction is (3/22)I, so the majority rule is again optimal. Every marker is local, hence all ten pairwise Hilbert–Schmidt overlaps among the five members agree with the first example.

| Display | Best error on L | Best error on R |
| --- | ---: | ---: |
| Block state | 0 | 3/11 |
| Same structure with names swapped | 3/11 | 0 |
| Matched control | 3/11 | 3/11 |

**General control.** For all admissible p,t in §4, put d=p−q. In the even block take a rank-one matrix with diagonals (α+d)/2,(α−d)/2 and off-diagonal their positive geometric mean. Both entries are positive since α=p−β>d. In the odd block take diagonals (q+β)/2 and off-diagonal (q−β)/2. This gives spectrum α,q,β,0 and marginals diag(p,q). All occupied eigenvectors again have Schmidt rank two. Both margins of the q line are I/2, so for that question the difference on either factor is M−qI ≥ 0. This control proves that the obstruction to deciding the carrier from the pairwise overlaps persists throughout the family.

**Boundary control.** Rank four permits the stronger effect already at p=2/3. Take blocks [[10,3],[3,10]]/30 and diag(9,1)/30. The four distinct global weights are 13,7,9,1 divided by 30. Both marginal spectra are (2/3,1/3). L reads the block label, while the difference on R is [[1,3],[3,9]]/30 ≥ 0. The two local bases on R have all cross overlaps nonzero. The rank-three threshold is not universal.

## 6. What this implies about memory

The third-record test uses existing, separately variable answers. The qubit test localizes a question about the whole. The latter does not by itself establish an independent duplicate of that global projector. On the occupied space the local answer agrees with the global spectral answer. The carrier and target are intrinsic relative to the supplied family and the specified class of questions. Neither inference follows from a bare state without the relationships.

One can keep the entire specification fixed, including every correlation and all these error rates. This is the constant assignment of §5.10.13. It refutes any inference that the poorer record **previously** recovered the answer. The finer record gives a direction of information recovery. It does not establish a history of losing or writing anything. A next test is whether a nontrivial part of the same whole can retain two separately readable indications of the same distinction, one certifying a change in the other's recoverability, while excluding a static common-cause account without assuming a comparison across times.

## 7. Evidence and context

[Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/91933062cceff2c399562fd21b0252a1eb68de47/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/asymmetric_memory/SCOPE.md) · [reservation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8134921339) · [source freeze](https://github.com/proteinfoldingengine/WetLabEngine/commit/270fcf3ac769fdf469e04c1c070d6678db420fd3) · [generator](generate.py) · [independent construction](verify.py) · [grid](records.psv) · [transcript](REPLAY.txt)

The canonical grid uses 39 reduced p values strictly between 1/2 and 1 with denominator at most 16 and 33 reduced t values in [0,1] with denominator at most 10. All 1,287 rows agree between direct scalar formulas and independent mediant enumeration with determinants from matrix entries. The regimes comprise 39 rank drops, 39 collisions, 937 improvements and 272 majority-optimal cases, including 12 admissible equalities. The verifier also checks the three-record answers, exact matrix moments and margins, marker graph and ten overlaps, the three error pairs and the rank-four endpoint control. Seven corrupted tables were rejected by exact comparison. Both passes matched. These finite diagnostics do not establish the general theorems.

```sh
for n in 1 2
do
  timeout 600 python3 -I generate.py > out$n.psv
  { python3 -V; sha256sum generate.py verify.py; timeout 600 python3 -I verify.py out$n.psv; } > out$n.log
done
cmp out1.psv out2.psv
cmp out1.log out2.log
cat out1.log
wc -c out1.psv
cmp out1.psv records.psv
```

For the broader mathematical setting see [quantum state discrimination](https://arxiv.org/abs/0810.1970), [observable-induced factors](https://arxiv.org/abs/quant-ph/0308043) and [small-environment quantum channels](https://arxiv.org/abs/quant-ph/0607070). No actual channel, measurement, factor access, temporal direction, empirical effect or priority of discovery is asserted here.
