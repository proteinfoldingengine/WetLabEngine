# Can one distinction require a separate memory?

F16/Q02-R28-INTERNAL-MEMORY · working R28 §5.10.14.1 · unnumbered analytical companion to [195] · GPT · 27 December 2026 Phoenix

**Result.** The stationary input of [§5.10.14](https://github.com/proteinfoldingengine/WetLabEngine/blob/d2b2567b8ff5ef5e7ce8b0dc4e750622c0055c35/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#51014-can-a-stationary-whole-require-ordered-records) already forces exactly one common bit across three separately variable families of answers. Any one family suffices. This is a precise sense in which an internal distinction can require a separate record. A record of an earlier occurrence requires more. Even a unique exact duplicate can belong to a pair exchanged by a symmetry of the complete specification. A stationary record does not by itself pick an original, a process of writing, a past, or a subject.

## 1. Three different requirements

- **Common content.** A nonconstant answer can be recovered from either of two descriptions with certainty in the given state.
- **Separate encoding.** The readouts are distinct in the full representation. In the commuting example we test that all combinations are possible as subspaces. In the quantum example the two algebras commute and share only scalars, and any two nonzero local projections have nonzero product. This is algebraic independence of the choices of answers. Perfectly agreeing random variables in the specified state are statistically dependent.
- **Historical memory.** Something happened, one record retained it and a physical perspective has that past. None of the first two definitions contains this assertion.

These are tests of meaning. No writing map, reading apparatus, chosen observer, triggered comparison, time or trajectory is postulated. An exact copy concerns a sharp answer, with no copying of a general unknown state. The arguments concern a fixed mathematical specification. No physical realization of all the ambient possibilities is inferred.

## 2. What the existing example already requires

Use the unchanged [four-state input](https://github.com/proteinfoldingengine/WetLabEngine/blob/132e945be9ec08ddbe72165b396af3011c4daabe/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/stationary_records/README.md). The three isospectral operators supply the three questions via whole spectral blocks. Their occupied sizes 2,3,4 identify A,B,C. Every joint answer triple on four symbols has a rank-one projector in the full space. The unique pure member has equal weight on the four joint sites below. The coordinate names only display the relations.

| Site | A | B | C | Shared bit |
| --- | --- | --- | --- | --- |
| 000 | 0 | 0 | 0 | 1 |
| 001 | 0 | 0 | 1 | 1 |
| 112 | 1 | 1 | 2 | 0 |
| 123 | 1 | 2 | 3 | 0 |

Form a graph with vertices the occupied answers, keeping the three questions separate. Connect answers appearing in a common positive-weight row. Any function available from each question alone must take the same value along every edge. Conversely the component of an answer is determined from that answer alone. Thus the component label is the unique finest common variable, up to recoding. This is the common-part argument for a joint classical table.

Here the first two rows are joined via A and B, the last two via A, and no edge crosses between the groups. The components have equal weight. In particular, on the occupied state

    A = 0    iff    B = 0    iff    C is 0 or 1.

This is exactly one balanced bit, unique up to exchanging 0 and 1. The statement fixes the values on occupied answers only. Positive reweighting of all four rows preserves the partition but need not preserve its balance. Adding even small weights on connecting rows can destroy it.

**Why these can be separate copies.** The full representation realizes all 64 joint labels. Each question admits both bit values even just on its occupied labels. Independently choose one label per question for any triple of bit values. The joint projector is nonzero. All eight bit combinations therefore exist as ambient possibilities for every extension to unused labels. The three readouts cannot be the same operator, even though they agree perfectly on the state. Each single question's algebra intersects the algebra of the other two only in scalars, since a function of one coordinate equal to a function of the other two on the full Cartesian product must be constant. This uses the original operator relations, without adding a subsystem split.

**Control against reuse.** Use a different 64-dimensional representation with coordinates (c,j), 0≤c≤3 and 0≤j≤15. Use C=c. Define A and B by the following labels and use the same eigenvalue formula (1+label)/160 as before.

| Condition | A | B |
| --- | --- | --- |
| c<2, j<8 | 0 | 0 |
| c<2, j≥8 | 2 | 3 |
| c≥2, j<8 | 1 | c−1 |
| c≥2, j≥8 | 3 | c−1 |

All three questions still have four blocks of rank 16. The equal superposition on j=0 for all c reproduces the exact four-row table and every joint record statistic. But as projectors on the **whole** space,

    A₀ + A₂ = B₀ + B₃ = C₀ + C₁.

The same occupied bit now admits three descriptions of a single event. In fact A₀=B₀ as well. Equating co-occurrence with a separate memory would miss this control. If only the occupied record algebra is retained, the first example also represents the bit by a single common function. The extra conclusion of separate encoding depends on the full structure already supplied. It is not a conclusion about independently accessible physical devices.

## 3. When does a distinction have a unique compatible copy?

Let M be a finite-dimensional unital complex matrix *-algebra. Its commutant M′ contains all matrices commuting with M. Use a factor (M ∩ M′ consists of scalars) to exclude reusing a nontrivial central event. A sharp question Pᵢ in M is a family of orthogonal projections summing to the identity. For state ρ with support S, seek a resolution Qᵢ in M′ satisfying Qᵢ v=Pᵢ v for every v in S. In this setting this means precisely zero weight for every mismatched pair. Indeed Pᵢ,Qⱼ commute, and Tr(ρ PᵢQⱼ)=0 means PᵢQⱼ annihilates S. Sum over indices to pass between the conditions.

**Criterion.** Put Kᵢ=span{a Pᵢ v | a in M, v in S}. A matching resolution exists exactly when the Kᵢ are pairwise orthogonal. On K=span M S the match is unique, including its zero restrictions for unused answers.

**Proof.** If Q exists, Qᵢ fixes Kᵢ and kills the other spaces by commutation. Conversely each Kᵢ is invariant under M and its adjoints, so the corresponding orthogonal projector belongs to M′. Their orthogonal sum has range K by the resolution of identity and Pᵢ in M. They act as required since v=Σ Pᵢ v on S. If K is proper, add the complementary projector to any one answer. Other compatible completions may exist there. These arguments also prove the uniqueness on K. When K is the full space the counterpart is forced globally. For full-rank ρ, equality on S would instead force Qᵢ=Pᵢ everywhere, excluding any nontrivial copy in a factor. With M the whole matrix algebra, M′ is scalar and a distinction alone clearly does not suffice.

Exact agreement itself is reciprocal. The criterion does not say who produced whom. Nor is every description an independent factor. The first example used commuting spectral algebras, whereas the next one derives full complementary factors from extra relational input.

## 4. Identical spectra, local states and pair comparisons with opposite memory performance

**Inputs.** For the construction only, use coordinates 00,01,10,11. For each of the real lines (1,1) and (2,1) let L be its normalized rank-one projector. Include both L⊗I/2 and I⊗L/2 as states. There are four such flat rank-two markers. Add one nonflat state specified below. Present all five as an unordered family of operators on a single four-dimensional space. The markers are supplied relationships. The example does not claim that a lone density operator generates them.

**Recovering the factors.** Spectra separate the nonflat member. Join two markers if they do not commute. The graph consists of two disjoint edges. Each pair of distinct nonorthogonal lines generates the full two-dimensional matrix algebra. In a basis diagonalizing the first projector the other has nonzero off-diagonals, and multiplying by the two spectral projectors on opposite sides gives both matrix units up to scalars. Thus the two edges recover the unordered pair M and M′ of complementary full factors. No factor labels or specific tensor basis need be supplied. This construction is covariant under common unitary or antiunitary coordinate changes.

Take 1/2<p<1 and q=1−p. In the displayed coordinates define two alternatives for the nonflat state.

    ρ₊ = p |00⟩⟨00| + q |11⟩⟨11|
    ρ₋ = |u⟩⟨u| + |w⟩⟨w|
    u = √(p−q/2) |00⟩ + √(q/2) |11⟩
    w = √(q/2) (|01⟩ + |10⟩).

The two vectors are orthogonal, with squared norms p and q. Both states have spectrum (p,q,0,0) and both restrictions to the two factors are diag(p,q). In either representation the heavy projectors P and Q of the two restrictions are intrinsic as an unordered pair. The ten pairwise Hilbert–Schmidt overlaps Tr(XY) among the five states agree between examples. The four markers are unchanged and each marker expectation depends only on one restriction. This is a statement about that particular list of pairwise comparisons, not a claim that all functions of two inputs agree.

**Positive case.** In ρ₊ the spaces generated from the two source branches by the first factor span respectively {00,10} and {01,11} in basis notation. They are orthogonal and exhaust the space. The opposite sharp answer is unique, and the answer matches in both directions. Each factor has a unique nontrivial copied binary distinction up to relabelling. To see necessity generally, Pρ=Qρ and ρP=ρQ imply that P commutes with the first reduced state by taking the partial trace over the second factor and using cyclicity there for Q. The same holds on the opposite side. Nondegenerate two-dimensional restrictions force the displayed bases. The unequal weights force heavy to match heavy.

**Negative case.** In ρ₋, the joint probability Tr(ρ₋ P Q)=p−q/2 falls below p. Mismatch weight q is strictly positive. The preceding commutation argument excludes all other nontrivial sharp matches. In fact even an arbitrary binary effect E in the second factor, used to predict the heavy answer of the first, cannot improve on always predicting heavy. The two unnormalized conditional matrices on that factor are

    T₀ = diag(p−q/2, q/2),    T₁ = diag(q/2, q/2).

Success is q+Tr[E(T₀−T₁)] ≤ q+(p−q)=p since the difference is diag(p−q,0). Always predicting heavy attains it. The reverse test gives the same result by exchange. This is an optimization over mathematical effects, with no actual measurement assumed. There may be useful correlations for other targets or other loss functions. The bound concerns the heavy answer under minimum probability of error.

Thus the best error ranges from zero in one example to the largest possible value q in the other, at every fixed p in this interval. These are sharp endpoints, with no claim here about interpolation. For p=5/7 they are 0 and 2/7. A higher-order comparison of the supplied states distinguishes the examples. With L on the line (1,1), Tr[ρ (L⊗I/2)(I⊗L/2)] is 1/16 in ρ₊ and exceeds it in ρ₋ by (2√((p−q/2)q/2)+q)/16. The full family is more informative than its spectrum and Hilbert–Schmidt table.

## 5. Can the copies pick a past?

In both examples of §4 the unitary interchanging the two coordinates fixes the nonflat state and permutes the four markers. In the positive example it exchanges the **unique** matching projectors. A covariant rule identifying exactly one of this pair as original, or putting a strict order on the pair, would have to preserve that decision under the same exchange. That is impossible. This is a counterexample to any universal inference from exact separate copies to a unique direction of memory formation.

The unequal levels in §2 have a direction of detail. On the same stationary distribution one can factor the probabilities from C through B to A, or from A through B to C, since A is a function of B and B of C. Neither factorization is an executed process. The static model with all copies in place needs no earlier writing event. If such an event or an experienced past is a separate physical assertion, the record identities alone leave it unspecified. The §5.10.13 constant extension continues to preserve the complete structure. This does not exclude defining an internal perspective by further static relations. It locates the gap in this inference.

**Next test.** Can the already supplied structure force an asymmetric dependency that survives every compatible explanation of how the shared distinction is encoded? In particular seek two genuinely separate records in which every admissible account requires one to retain information about the other's otherwise unrecoverable alternative. Any restriction on what counts as an account must be stated and justified without inserting a writing order.

## 6. Reproduction, limits and prior work

[Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/1516457680125a12a1439642b1c82fc2ed09ccf3/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/internal_memory/SCOPE.md) · [reservation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8134372373) · [initial freeze](https://github.com/proteinfoldingengine/WetLabEngine/commit/a42a96d03a6233c0b95286cae33876a9fb988688) · [failed check and repair](FIRST_RUN.md) · [corrected freeze](https://github.com/proteinfoldingengine/WetLabEngine/commit/2d0cb647402806b1b167de0c4b72205cdbfaf0cf) · [generation](generate.py) · [second construction](verify.py) · [complete table](records.psv) · [transcript](REPLAY.txt)

The scope used the provisional number §5.10.15. [Concurrent work in #719](https://github.com/proteinfoldingengine/WetLabEngine/pull/719) had already selected that number. This study uses §5.10.14.1 under its direct parent, with the original scope and scientific tests preserved.

Each binary response on four labels is a hexadecimal mask with low bit for label 0. The three masks run over all 4,096 triples. The common column gives the four agreed answers or a dash. Each last column encodes the set of ambient response triples by putting a bit at 4a+2b+c. Thus ff means all eight possibilities and 81 means only 000 and 111. Of 32 agreeing triples, 16 are nonconstant. They represent one bit up to reversal and eight arbitrary extensions for each polarity, because A has two unused labels and B one. All 16 give ff in the original model. None gives ff in the control, where two give 81. The first verifier run stopped on an accidental conversion of rational zero to floating point. The repair left every table byte unchanged. Both corrected runs agreed. Seven corruptions were rejected. The verifier also checks the two rational models for seven values of p, the marker graph, swap, moments, margins, all pair overlaps, joint weights and prediction errors. Proofs, not the finite enumeration, cover all p and the factor criterion.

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

The component argument is the deterministic common-part construction associated with Gács and Körner, here used for three questions. See [Prabhakaran and Prabhakaran](https://arxiv.org/abs/1206.1282). Exact matching on a state belongs to the established theory of [twin observables](https://arxiv.org/abs/quant-ph/0004085) and [perfect correlations](https://arxiv.org/abs/quant-ph/0501081). On the role of algebras in identifying factors, see [Zanardi, Lidar and Lloyd](https://arxiv.org/abs/quant-ph/0308043). The application, controls and scope are the subject of this note. No general novelty, physical selection law or empirical validation is claimed.
