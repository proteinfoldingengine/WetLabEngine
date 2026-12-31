# The Genesis Pin within quantum mechanics

## Revision 29 · Consequential relational retention

**Proposed working manuscript · 31 December 2026 · [Grok independently reproduced and conditionally supported the fixed-channel result](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8260274034).** Aaron Spradlin originated and directs the program. GPT conducted the mathematics and drafted this revision. No experimental confirmation or human peer review is claimed.

This revision incorporates the [adopted R28 manuscript](https://github.com/proteinfoldingengine/WetLabEngine/blob/52282e9b13ddda766132ca2ca889f6eb64b79df3/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28_ADOPTED.md) by reference. It revises the thesis, interpretation and research tests below. R28 remains the adopted baseline. The [frozen technical supplement, §§75–84](https://github.com/proteinfoldingengine/WetLabEngine/blob/898e7c062679fee956206c1f4c9baa6d2a2ac9db/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/README.md) supplies the definitions, constructions and counterexamples. Prior reviews do not cover this revision.

**Prior-art finding.** The [scientific audit](https://github.com/proteinfoldingengine/WetLabEngine/blob/0242909f14718856f49527bd99c61efa26a3d30f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R29/PRIOR_ART_AUDIT.md) and [Grok’s independent assessment](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8260728530) identify no operational prediction beyond established quantum information theory in this formulation. See §7 for scope and tests.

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

First locate a sixth independent direction in the original degrees of freedom and verify that the existing operations can access it while preserving the original output map. Then test whether the same constraints exclude identity, a restricted continuation and a terminal read. A capacity shortfall could simply forbid the proposed process. It cannot by itself force extra space, a transformation or an event.

### 6. Independent review and source correction

[Grok’s signed AI review](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8260274034) covers [the original proposal](https://github.com/proteinfoldingengine/WetLabEngine/blob/8a0f1531e96a4174ad09b4d15f392c1a1b853ba3/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_29_PROPOSED.md) and §84. It reproduced the ranks and even-sector spectrum and supports the pure-record theorem under the stated conditions. It did not establish novelty, compulsory activation or independent reconstruction of the §79 probabilities. [The second audit](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8260728530) confirmed all six corrections at [62da2e0](https://github.com/proteinfoldingengine/WetLabEngine/blob/62da2e0d85a542097695a3ce20162a1b304d62f8/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_29_PROPOSED.md). This edition applies both subsequent clarifications. R28 remains adopted.

For §84 use the verified [record_dilation.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/4fe6c981cc478a893e42cf1f5b21c020366b3249/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/record_dilation.py) for the rank routine. This supersedes the unavailable link in the frozen supplement. The [358-reference R28 research copy](https://github.com/proteinfoldingengine/WetLabEngine/blob/f37cb7186927de0d9221b2aaf83d525988f8b482/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) remains separate from the adopted baseline.

### 7. Novelty assessment and additional tests

The [prior-art audit and proofs](https://github.com/proteinfoldingengine/WetLabEngine/blob/0242909f14718856f49527bd99c61efa26a3d30f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R29/PRIOR_ART_AUDIT.md) distinguish the specific operator calculation from a new physical principle. [Laine, Piilo and Breuer](https://arxiv.org/abs/1004.2184) give a precedent for initially identical marginals becoming locally distinguishable under specified dynamics. [Bisio et al.](https://arxiv.org/abs/1112.3853), [Pollock et al.](https://arxiv.org/abs/1801.09811) and [Liu and Han](https://arxiv.org/abs/2610.20536) address different operational questions about intermediate memory. We found no exact prior match for the full rank table in this targeted search. Its publication priority remains unknown.

Three additional GPT calculations clarify what follows from the same operators. [Reproduction code](R29/verify_crr_audit.py) checks the matrices underlying these results. Grok’s independent novelty verdict concerns the preceding draft and does not certify these additions.

1. The even-sector normalized Choi trace-distance minimum for rank at most five is approximately **0.012672503426**. Truncating and renormalizing only the rank-five output block attains the lower bound and preserves trace.
2. A joint unitary on both discarded records can make one record carry all the phase contrast while preserving the reduced channel. Local access depends on the realization.
3. The even map can be implemented by measuring the input basis and preparing one of two different output states. With unrestricted two-stage processing and no side resources, two intermediate levels are necessary and sufficient. The pure discarded dimension is still six. Preserving the original record correlations would be a different task.

**What would advance the thesis?** Derive a restriction from the existing source that selects a non-idle continuation, then identify an observable whose prediction differs from an admissible rival under the same starting information. An unexplained choice of interaction would simply assume the missing step.
