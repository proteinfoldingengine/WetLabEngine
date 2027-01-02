# The Genesis Pin within quantum mechanics

## Revision 29 · Consequential relational retention

**Adopted working hypothesis · 31 December 2026 · [Grok independently reproduced and conditionally supported the fixed-channel result](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8260274034).** Aaron Spradlin originated and directs the program. GPT conducted the mathematics and drafted this revision. No experimental confirmation or human peer review is claimed.

This revision incorporates the [adopted R28 manuscript](https://github.com/proteinfoldingengine/WetLabEngine/blob/52282e9b13ddda766132ca2ca889f6eb64b79df3/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28_ADOPTED.md) by reference. It revises the thesis, interpretation and research tests below. R29 succeeds R28, which remains the historical baseline. The [frozen technical supplement, §§75–84](https://github.com/proteinfoldingengine/WetLabEngine/blob/898e7c062679fee956206c1f4c9baa6d2a2ac9db/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/README.md) supplies the definitions, constructions and counterexamples. [Section 12](#12-what-retention-requires-and-what-it-leaves-open) integrates [appendix §§85–95](https://github.com/proteinfoldingengine/WetLabEngine/blob/10f4a8d5421c1ea33cb59be4f1993c0c22afcf6f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R29/appendix/README.md). [Grok’s review of the consolidated draft](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8264452948) independently reproduced and conditionally supported these examples. [Adoption record](R29/ADOPTION.md).

**Prior-art finding.** The [scientific audit](https://github.com/proteinfoldingengine/WetLabEngine/blob/0242909f14718856f49527bd99c61efa26a3d30f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R29/PRIOR_ART_AUDIT.md) and [Grok’s independent assessment](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8260728530) identify no operational prediction beyond established quantum information theory in this formulation. See §7 for scope and tests.

**Finding in brief.** In the archived phase family, two quantum dimensions preserve pairwise distinguishability and six are needed for exact state recovery. In a separate four-qubit model, a diagonal record for one fixed mixed input needs eleven pure complementary dimensions. Readiness and conditional order remain compatible with a stationary whole. The research has yet to show why a physical event must occur.

### 1. Revised working thesis

> Our working hypothesis is that globally reversible transformations of quantum informational relationships constrain which retained distinctions can reach specified readouts. For a given input span, continuation and readout, the resulting contrast identifies accessible distinctions. With a pure initial record, the channel fixes the minimum record dimension for exact reproduction of the complete map.

The original Genesis Pin question remains open. Can existing relationships exclude an idle realization and compel physical activation? Identity remains admissible under the present assumptions. Replacing the exchange with the identity also leaves both parity costs at three even if the two instruments run. “Subsequent” describes mathematical composition. Neither physical time nor execution follows from the capacity calculation.

### 2. Candidate principle

**Consequential relational retention (CRR).** A retained difference Δ becomes detectable exactly when A(Φ(Δ)) ≠ 0 for the specified continuation and readout. On the chosen input span, Choi rank r gives the minimum discarded record dimension for an exact isometric implementation starting from a pure record. The availability of that pure record is itself a premise.

As illustrated by [Terhal, Chuang, DiVincenzo, Grassl and Smolin (1999)](https://arxiv.org/abs/quant-ph/9806095), mixed environments change the resource question. For an initially independent mixed record of rank k and a discarded output of dimension d, the k initial eigenvectors give at most kd Kraus operators. Thus kd ≥ r is necessary, and equality need not be attainable for a given map. For example, swapping a qubit with a maximally mixed qubit realizes a rank-four depolarizing channel with a two-dimensional record. Grok’s rank-six qutrit example concerns another channel. Neither example establishes a smaller mixed-record implementation for the even sector here.

For two joint inputs ρ and σ, identical local states can conceal a nonzero difference Δ = ρ − σ. For a continuation Φ and a specified accessible readout A, the accessible contrast is ½‖A(Φ(Δ))‖₁. For any fixed continuation, readout and initial record state, CRR gives no operational prediction distinct from standard quantum information theory. A zero value means this readout cannot distinguish the inputs. The [Holevo–Helstrom optimum](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) assumes all binary tests on the accessible output. If the readout includes named record registers, specify the joint implementation as well as the reduced channel. Enlarging access to two records jointly can reveal a difference absent from each alone. This criterion measures access. The capacity calculation below concerns every input in a span, including superpositions. A single contrast does not determine that cost.

### 3. Evidence and controls

1. **Retention and access (§§75–83).** A phase hidden from separate records can appear in their joint state after a second coherent continuation. The earlier §79 example changes the N2 entry-abort probability from 3.7289% to 12.6512% while N1 is unchanged. That example supplies neither a persistent memory nor an identification of N1 and N2 with the parity sectors below.
2. **Capacity (§84).** Hold the original five-outcome instrument fixed. Apply it twice, inserting either identity or the original exchange R. For input embedding E and extended instrument operators Lᵢ, form the 25 matrices Lⱼ R Lᵢ E. Their independent vectorized directions determine the minimum record dimension.

| Input space | Two applications without exchange | With exchange |
| --- | ---: | ---: |
| Even parity, two dimensions | 3 | 6 |
| Odd parity, two dimensions | 3 | 5 |
| Both sectors, four dimensions | 3 | 10 |
| Full source, 27 dimensions | 6 | 19 |

If V collects those vectors as columns, the Choi matrix is VV†. A pure reversible implementation with d record basis states gives at most d independent Kraus operators. Diagonalizing the Choi matrix attains its rank. This follows from [standard channel representations, Corollary 2.27](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf). The contribution under examination is the specific rank asymmetry, its exchange control and its relation to record accessibility in this source. No claim of general novelty follows from the rank identity.

On the even span the smallest positive normalized Choi eigenvalue is approximately 0.0126725. A rank-five approximation misses at least one supported direction. Projecting onto that direction bounds normalized Choi trace distance below by 0.0126. This bound concerns the entire map. It gives no laboratory error rate or minimum cost for reading a single bit. A numerical reconstruction from the printed matrices reproduced all eight table entries and the eigenvalue for this draft.

### 4. What would change the conclusion?

| Claim under test | Decisive check |
| --- | --- |
| Exact capacity for this source | Exhibit a pure five-dimensional record realizing the identical map on every even-span density matrix, including the vanishing of both off-diagonal basis operators between (z,x,z) and (u,x,x) in the reduced output, or identify an error in the original matrices or embedding. Count all discarded degrees of freedom. |
| Recovery of the hidden distinction | Recompute both record marginals and their joint state under the same access restrictions. Equal joint outputs defeat the proposed recovery. A local difference defeats the claim of local silence. |
| General predictive reach | Before testing another source, specify its allowed relations, access and input space. Predict the accessible contrast and rank. Seek an explicit difference from ordinary quantum theory under identical premises. To test intermediate memory, specify interventions at multiple stages or a quantum comb. A single final-channel rank cannot witness it. |
| Compulsory activation | An admissible idle realization defeats necessity under the stated assumptions. Section 80 already supplies one. Any stronger proposal must derive its exclusion without stipulating that an event occurs. |

### 5. Decisive investigation

Can preservation alone require access to additional existing coherent capacity and thereby make a distinguishable consequence unavoidable?

The six-dimensional support is identified in appendix §86. The outstanding test is whether the existing relationships require full recovery, make its resources physically available and exclude identity, a restricted continuation and a terminal read. A capacity shortfall could simply forbid the proposed process. It cannot by itself force extra space, a transformation or an event.

### 6. Independent review and source correction

[Grok’s signed AI review](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8260274034) covers [the original proposal](https://github.com/proteinfoldingengine/WetLabEngine/blob/8a0f1531e96a4174ad09b4d15f392c1a1b853ba3/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_29_PROPOSED.md) and §84. It reproduced the ranks and even-sector spectrum and supports the pure-record theorem under the stated conditions. It did not establish novelty, compulsory activation or independent reconstruction of the §79 probabilities. [The second audit](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8260728530) confirmed all six corrections at [62da2e0](https://github.com/proteinfoldingengine/WetLabEngine/blob/62da2e0d85a542097695a3ce20162a1b304d62f8/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_29_PROPOSED.md). This edition applies both subsequent clarifications. R28 was the adopted edition at that review.

For §84 use the verified [record_dilation.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/4fe6c981cc478a893e42cf1f5b21c020366b3249/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/record_dilation.py) for the rank routine. This supersedes the unavailable link in the frozen supplement. The [358-reference R28 research copy](https://github.com/proteinfoldingengine/WetLabEngine/blob/f37cb7186927de0d9221b2aaf83d525988f8b482/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) remains separate from the historical R28 baseline.

### 7. Novelty assessment and additional tests

The [prior-art audit and proofs](https://github.com/proteinfoldingengine/WetLabEngine/blob/0242909f14718856f49527bd99c61efa26a3d30f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R29/PRIOR_ART_AUDIT.md) distinguish the specific operator calculation from a new physical principle. [Laine, Piilo and Breuer](https://arxiv.org/abs/1004.2184) give a precedent for initially identical marginals becoming locally distinguishable under specified dynamics. [Bisio et al.](https://arxiv.org/abs/1112.3853), [Pollock et al.](https://arxiv.org/abs/1801.09811) and [Liu and Han](https://arxiv.org/abs/2610.20536) address different operational questions about intermediate memory. We found no exact prior match for the full rank table in this targeted search. Its publication priority remains unknown.

Three additional GPT calculations clarify what follows from the same operators. [Reproduction code](R29/verify_crr_audit.py) checks the matrices underlying these results. Grok’s independent novelty verdict concerns the preceding draft and does not certify these additions.

1. The even-sector normalized Choi trace-distance minimum for rank at most five is approximately **0.012672503426**. Truncating and renormalizing only the rank-five output block attains the lower bound and preserves trace.
2. A joint unitary on both discarded records can make one record carry all the phase contrast while preserving the reduced channel. Local access depends on the realization.
3. The even map can be implemented by measuring the input basis and preparing one of two different output states. With unrestricted two-stage processing and no side resources, two intermediate levels are necessary and sufficient. The pure discarded dimension is still six. Preserving the original record correlations would be a different task.

**What would advance the thesis?** Derive a restriction from the existing source that selects a non-idle continuation, then identify an observable whose prediction differs from an admissible rival under the same starting information. An unexplained choice of interaction would simply assume the missing step.

### 8. Relationship to established physics

The project began this calculation by asking what the archived receiver and exchange could reveal about a phase that had been invisible to either record alone. We reused the original five outcome operators, varied the exchange and restricted the input to the two parity sectors. We then asked how many independent amplitudes survived. This route explains why we compared these particular channels.

The language and methods come from established theory. Stinespring’s dilation theorem [1], Kraus representations [2] and Choi’s characterization [3] underpin the argument. For the finite-dimensional minimum in §3 see Watrous [4, Corollary 2.27]. For optimal binary discrimination we use the Holevo–Helstrom result [4, Theorem 3.4]. References [5–6] provide background on quantum decision and detection theory. Mixed initial environments require a separate resource count [7].

| Earlier work | What the Genesis Pin example illustrates | Limit of the comparison |
| --- | --- | --- |
| Laine, Piilo and Breuer [8, Eq. 7] and Modi et al. [9] | Identical individual records can coexist with phase contrast in their joint state. Here the joint trace distance is the absolute sine of half the phase separation divided by three. | Equation (7) in [8] compares a pure entangled state with a classically correlated mixture. A controlled-NOT reveals their difference locally. Our inputs differ in relative phase and our original read uses both registers. The restricted phase family does not mask arbitrary unknown states. |
| Bisio et al. [10], Pollock et al. [11] and Liu and Han [12] | The same reduced even channel needs two intermediate levels under unrestricted factorization and six discarded levels for a pure dilation. | Between-stage memory, a test of history dependence and final discarded dimension answer different questions. The even map erases off-diagonals, so [12, Proposition 1] for invertible maps does not apply directly. |
| Ezzell, Holmes and Coles [13, Theorem 2] | The state approximation bound is attainable here by truncating one output block and restoring its trace. | A generic low-rank state approximation need not preserve the Choi input marginal. The block structure supplies that extra check. |
| Page and Wootters [14] and Connes and Rovelli [15] | These proposals motivate asking how relationships within a stationary description can support dynamics. | Conditional clock descriptions and thermal time use different premises. Neither is used to derive the ranks or to establish a first event. |

### 9. Independent research provenance

Aaron Spradlin originated and directed this investigation. GPT performed the calculations and drafted the text. Grok supplied separate AI reviews. Here “independent” refers to a documented derivation from the program’s own operators before the recorded comparison with related papers. It does not establish priority, exclude prior knowledge or imply endorsement by the cited authors.

| 31 December 2026, UTC | Evidence and scope |
| --- | --- |
| 16:34:28 | [Frozen supplement, §§79–84](https://github.com/proteinfoldingengine/WetLabEngine/blob/898e7c062679fee956206c1f4c9baa6d2a2ac9db/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/README.md) contains the earlier §§79–83 on exchange and phase recovery. This commit added §84 with eight rank comparisons and the lower bound. Section 84 explicitly uses the existing Kraus-span rule. |
| 16:44:10 | [First proposed R29](https://github.com/proteinfoldingengine/WetLabEngine/commit/8a0f1531e96a4174ad09b4d15f392c1a1b853ba3) states the candidate principle and ranks before the formal prior-art audit. |
| 16:59:21 | [Corrections following the first Grok review](https://github.com/proteinfoldingengine/WetLabEngine/commit/62da2e0d85a542097695a3ce20162a1b304d62f8) narrow the pure-record claim and clarify dephasing. |
| 17:13:40 | [Verification script](https://github.com/proteinfoldingengine/WetLabEngine/commit/6fd5e034090deee22b88a57c4d9382c0779debff) records the rank reconstruction, the five-dimensional approximation and the record recoding test during the audit. |
| 17:15:50 | [Documented literature comparison and added controls](https://github.com/proteinfoldingengine/WetLabEngine/commit/0242909f14718856f49527bd99c61efa26a3d30f) include attainability, record recoding and the two-level factorization. These arose during the audit. We do not present them as predating the literature comparison. |
| 17:19:06 | [Integration into R29](https://github.com/proteinfoldingengine/WetLabEngine/commit/4e73940e8bfd8fbe9e4ffa31926098a3a365c9bb) records the novelty assessment and distinguishes Grok’s reviewed scope from later calculations. |

The six records above are cited from the R29 review branch (`review/genesis-pin-revision-29-20261231`). The times are repository commit times. They date the public research record, not the first moment of discovery or a researcher’s first exposure to a publication. The earlier calculations are reproducible without importing numerical results from [8–15]. The supplement itself already uses Kraus operators, Stinespring isometries, Choi matrices and Helstrom tests before §79. Those works help interpret the examples and identify limits.

### 10. Documented calculations, limitations and novelty criteria

The contribution we can document is the calculation for this explicit instrument, exchange and choice of accessible records. The source-specific six-versus-five asymmetry and the controls in §7 provide examples that other researchers can reproduce. We have no evidence of publication priority for the examples. The general rank and discrimination results belong to established quantum information theory.

For a stronger claim, first fix the initial structure, allowed operations, record preparation and readout. Derive a restriction from that structure which excludes an otherwise allowed rival, including identity. Specify an observable and calculate both predictions before testing. If both descriptions give the same accessible statistics, the proposed distinction fails that test. Deriving a selection principle within quantum theory and predicting a departure from quantum theory would be separate achievements. Neither has been established.

[Independent citation and provenance review](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8261276118) of [the submitted draft](https://github.com/proteinfoldingengine/WetLabEngine/blob/48179907b8e8f9575faedaf6bbfa2d86dc4e3e5b/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_29_PROPOSED.md) checked all 15 entries and the chronology. Grok found no unsupported attribution. For [1–3], [5–6] and [14], the reviewer used bibliographic records and supporting sources without full access to those six works. This edition fills the two missing end pages, follows journal pagination for [15] where arXiv differs, and incorporates the scope and chronology corrections. The review covers the submitted draft.

### 11. Formal bibliography

Numbers are local to R29. R28 keeps its existing numbering. The [prior-art audit](R29/PRIOR_ART_AUDIT.md) identifies additional comparisons and the specific passages used.

1. W. F. Stinespring (1955). [Positive functions on C*-algebras](https://doi.org/10.1090/S0002-9939-1955-0069403-4). *Proceedings of the American Mathematical Society* **6**, 211–216.
2. K. Kraus (1971). [General state changes in quantum theory](https://doi.org/10.1016/0003-4916(71)90108-4). *Annals of Physics* **64**, 311–335.
3. M.-D. Choi (1975). [Completely positive linear maps on complex matrices](https://doi.org/10.1016/0024-3795(75)90075-0). *Linear Algebra and its Applications* **10**, 285–290.
4. J. Watrous (2018). [The Theory of Quantum Information](https://doi.org/10.1017/9781316848142). Cambridge University Press, chapters 2–3.
5. A. S. Holevo (1973). [Statistical decision theory for quantum systems](https://doi.org/10.1016/0047-259X(73)90028-6). *Journal of Multivariate Analysis* **3**, 337–394.
6. C. W. Helstrom (1976). [Quantum Detection and Estimation Theory](https://shop.elsevier.com/books/quantum-detection-and-estimation-theory/helstrom/978-0-12-340050-5). Academic Press. ISBN 9780123400505.
7. B. M. Terhal, I. L. Chuang, D. P. DiVincenzo, M. Grassl and J. A. Smolin (1999). [Simulating quantum operations with mixed environments](https://doi.org/10.1103/PhysRevA.60.881). *Physical Review A* **60**(2), 881–885. [Preprint](https://arxiv.org/abs/quant-ph/9806095).
8. E.-M. Laine, J. Piilo and H.-P. Breuer (2010 issue). [Witness for initial system-environment correlations in open-system dynamics](https://doi.org/10.1209/0295-5075/92/60010). *EPL* **92**, 60010. [Preprint](https://arxiv.org/abs/1004.2184).
9. K. Modi, A. K. Pati, A. Sen(De) and U. Sen (2018). [Masking Quantum Information Is Impossible](https://doi.org/10.1103/PhysRevLett.120.230501). *Physical Review Letters* **120**, 230501. [Preprint](https://arxiv.org/abs/1608.01695).
10. A. Bisio, G. M. D’Ariano, P. Perinotti and M. Sedlák (2012). [Memory cost of quantum protocols](https://doi.org/10.1103/PhysRevA.85.032333). *Physical Review A* **85**, 032333. [Preprint](https://arxiv.org/abs/1112.3853).
11. F. A. Pollock, C. Rodríguez-Rosario, T. Frauenheim, M. Paternostro and K. Modi (2018). [Operational Markov Condition for Quantum Processes](https://doi.org/10.1103/PhysRevLett.120.040405). *Physical Review Letters* **120**, 040405. [Preprint](https://arxiv.org/abs/1801.09811).
12. K. Liu and D. Han (2026). [Intermediate memory costs of quantum channel synthesis with a protected subsystem](https://arxiv.org/abs/2610.20536). Preprint, arXiv:2610.20536.
13. N. Ezzell, Z. Holmes and P. J. Coles (2022). [The quantum low-rank approximation problem](https://arxiv.org/abs/2203.00811). Preprint, arXiv:2203.00811.
14. D. N. Page and W. K. Wootters (1983). [Evolution without evolution: Dynamics described by stationary observables](https://doi.org/10.1103/PhysRevD.27.2885). *Physical Review D* **27**, 2885–2892.
15. A. Connes and C. Rovelli (1994). [Von Neumann algebra automorphisms and time-thermodynamics relation in generally covariant quantum theories](https://doi.org/10.1088/0264-9381/11/12/007). *Classical and Quantum Gravity* **11**(12), 2899–2917. [Preprint](https://arxiv.org/abs/gr-qc/9406019).

### 12. What retention requires and what it leaves open

The [frozen derivations for §§85–95](https://github.com/proteinfoldingengine/WetLabEngine/blob/10f4a8d5421c1ea33cb59be4f1993c0c22afcf6f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R29/appendix/README.md) form the technical appendix to this revision. Section numbers in the following headings refer to that appendix. The first tests use the two-record phase family. The later tests use an archived four-qubit model with specified operations and dependencies. Numerical dimensions from different tasks cannot be added or treated as successive stages of one process.

#### §§85–86 · Distinguishability and recovery

A two-dimensional quantum output preserves every pairwise phase trace distance, |sin(δ/2)|/3, by retaining the two directions carrying the varying cross term and mapping the remaining weight to a fixed state. One dimension would erase every difference. For any one fixed classical measurement there is a phase comparison retaining at most 2/π of the original distance. A measurement tailored to a chosen pair evades that restriction.

Reconstructing the complete mixed states is harder. A channel that encodes and then exactly recovers every state in the family must preserve the varying cross terms and the mean. Repeated action of the mean on the relevant directions spans the six-dimensional support in this example. The recovery argument in §86 forces the composite channel to fix that support. Six dimensions suffice by retaining it. Thus the family itself requires six for reversible recovery even though two carry its distance geometry.

#### §§87–88 · What do four read settings determine?

On the six-dimensional support, the original four coordinate and Fourier product settings span 33 of the 36 real Hermitian directions. Three further coherent tests complete the linear span. For the actual phase family, positivity eliminates the remaining ambiguity on that support. Each member is already unique among supported density operators matching its four sets of probabilities. This is an inference from distributions, with no claim that a single sample reconstructs a state or that all supported states are uniquely determined.

#### §§89–90 · Direction conditional on a step

Preservation permits identity. Even the phase-family symmetry permits arbitrarily small effects. Under the specified stopped map, the active population p instead satisfies

    (23 − √61)p/36 ≤ p′ ≤ (23 + √61)p/36.

Both factors lie strictly between zero and one. A positive population therefore decreases at each application and cannot return in a finite cycle. A rule for the direction of an applied step does not require the first step.

#### §§91–92 · Readiness without an event

For the archived full-rank preparation and its declared dependency rules, a selected history’s support identifies committed values and which operations are enabled. For either outcome the analytical noise floor is dₕ/(288 + 2dₕ), where dₕ is the dimension still supported by that history. Its minimum is 1/146 at dₕ = 2. The actual minimum enabled outcome probability across 45 distinct legal prefixes is approximately 0.114364. The bound uses the stipulated noise floor and does not represent a probability that a step will occur.

A single stationary coherent representation can encode all allowed partial histories. Commuting effects recover their probabilities, and undoing a remaining sequence recovers the corresponding conditional quantum description. These are mathematical access constructions. The existence of the state does not show that any sequence ran, or that a single outcome was selected.

#### §93 · Three distinct record requirements

| Task in the four-qubit example | Minimum initially pure complementary dimension |
| --- | ---: |
| Keep the coherent representation on the original carrier | 1 |
| Realize the complete diagonal terminal marginal for the specified mixed input by an isometry | 11 |
| Realize the terminal dephasing channel for every input | 16 |

The largest input eigenvalue is 29/32 = 0.90625. With complementary dimension d its eigenvector contributes to a carrier subspace of dimension at most d, which must hold at least that probability. The ten largest target probabilities total approximately 0.905945. The eleven largest total 0.937609. The first sum excludes ten. The explicit orthogonal embedding in §93 proves sufficiency at eleven. For arbitrary inputs the dephasing channel has sixteen independent Kraus terms. A diagonal marginal is a distribution over records. None of these numbers proves that one outcome occurs.

#### §§94–95 · Which record controls the next read?

On all 25 legal coherent prefixes tested, the populated encoding aligns each committed source bit with its memory copy. The two ways of controlling the subsequent B2 operation then agree wherever that operation is enabled. The aligned state alone cannot identify the controller.

A diagnostic repeats the reversible A1 copy after commitment. It changes the alignment while leaving the B marginal at that point unchanged. With the subsequent B2 operation stipulated, the probability of B2 outcome 1 is 0.3865702 under the original aligned control and 0.8870259 under the altered memory control, a difference of approximately **50.05 percentage points**. Source control retains the original probability. The corresponding outcome-0 probabilities are 0.6134298 and 0.1129741. This is a model calculation. The repeat is outside the inherited rules. An A-local operation after completion cannot reproduce this B change.

**Consequence for the thesis.** The existing constraints determine recoverability, conditional order and readiness in these examples. All remain compatible with a stationary description. A stronger result would require a permitted relationship that distinguishes the two controllers or excludes idle coexistence without inserting an extra operation. Those are distinct tests. Success on controller identification would still leave physical initiation open.


---

## Post-adoption addendum · 1 January 2027 · Supplement G

### When can information exclude a quantum direction?

In the original three-dimensional system, a complete probability table can determine which quantum directions each outcome leaves available. Start from the uniform state $I/3$, hold fixed the channel obtained when the labels are ignored, and require one four-label instrument with no extra memory to account for the exact 256 probabilities at four successive positions. **Every compatible instrument must use the original four plane operations up to relabeling.** Each conditional state occupies exactly two dimensions. We did not prescribe a missing direction or an outcome rank. Multiple hidden operations per label are allowed.

**How much of this relationship can exist without a history?** Given the original four planes, we recovered every one of the 256 weights by pairing their intersections in the stationary state. Even when the four positions are scrambled, the three strongest pairwise agreements recover their adjacency. Reversal leaves the whole table unchanged. The bare state does not supply the planes, the positions, or the pairing rule. The identification theorem constrains an implementation if one is required. A stationary account remains possible.

**A discriminating prediction.** Two instruments preserve the same uniform state, give the same unread channel and agree on every pair of labels at any separation. One excludes a direction under each outcome. The other retains all three. In three consecutive reports the probability that exactly two labels agree is **$131/192$ versus $113/192$**, a difference of **9.375 percentage points**. For one normal operator per label and exact agreement with the three pair marginals, these are the upper and lower limits. The proximity of the true rate to the upper limit bounds the weight remaining in the least occupied direction of each conditional state. The prediction is unmeasured. Finite data alone cannot certify an exact zero.

[Supplement G](R29/tetrahedral-identification/README.md) gives the derivation, a shorter test under an additional reality condition, the proposed blinded comparison, reproducible calculations and the prior-work assessment. The candidate contribution concerns the exact identification of this particular instrument. Priority is unconfirmed. Both predictions follow from standard quantum information theory. Physical initiation remains open.

Aaron Spradlin directed this work. GPT prepared the addendum. [Grok’s AI review](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8288712601) covers the original four-position result. For the extensions in [#827](https://github.com/proteinfoldingengine/WetLabEngine/pull/827), [Grok independently reproduced and conditionally supported G2–G6](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8295822033). This AI review did not assess priority. The [31 December text](https://github.com/proteinfoldingengine/WetLabEngine/blob/05d11da08a6d3a44b1b033767644ba1ac738f36c/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_29_ADOPTED.md) and its adoption decision are preserved.
