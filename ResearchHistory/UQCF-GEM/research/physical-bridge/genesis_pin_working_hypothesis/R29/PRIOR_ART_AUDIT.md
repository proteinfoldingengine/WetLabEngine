# R29 scientific novelty and prior-art audit

31 December 2026 · Aaron Spradlin’s Genesis Pin research program · GPT analysis of [R29 at 62da2e0](https://github.com/proteinfoldingengine/WetLabEngine/blob/62da2e0d85a542097695a3ce20162a1b304d62f8/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_29_PROPOSED.md) and [§§79–84 at 898e7c0](https://github.com/proteinfoldingengine/WetLabEngine/blob/898e7c062679fee956206c1f4c9baa6d2a2ac9db/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/README.md)

## Decision

**No additional prediction beyond standard finite-dimensional quantum information theory was identified.** Consequential relational retention (CRR) organizes two questions. Which distinction reaches a specified readout? What record dimension suffices to implement a specified map? The source gives concrete, reproducible answers. Neither answer selects the map. Keep R29 proposed and R28 adopted.

## Claim-by-claim comparison

| R29 claim | Closest antecedent and scope | Finding |
| --- | --- | --- |
| A phase can be invisible to both local records | [Modi et al., masking](https://arxiv.org/pdf/1608.01695), restricted fixed-modulus families | Known mechanism. The universal no-masking obstruction concerns arbitrary unknown states. The phase family in §83 is restricted. |
| Subsequent access can reveal a hidden difference | [Laine, Piilo & Breuer](https://arxiv.org/pdf/1004.2184), Eq. 7 and subsequent controlled-NOT example, give identical marginals followed by local contrast. [Sargolzahi](https://arxiv.org/pdf/2311.03849) distinguishes existence of a revealing unitary from detection under fixed dynamics. | Strong precedent. Section 83 instead reads two coherent records together, with a source-specific coefficient 1/3. The precedents do not supply that coefficient. |
| A nonzero accessible difference is detectable | [Watrous, Theorem 3.4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf), Holevo–Helstrom discrimination | For a specified output state and arbitrary final binary tests with equal priors, success is (1+D)/2. If tests are restricted, optimize over the allowed effects or first specify a classical readout. Nonzero trace distance alone cannot guarantee a particular detector responds. |
| Minimum pure-record dimension | [Watrous, Corollary 2.27](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), finite-dimensional channel representations. [Terhal et al.](https://arxiv.org/pdf/quant-ph/9806095) study mixed environments. | Choi rank is the minimum discarded dimension for an exact pure dilation. An independent mixed input of rank k gives at most kd Kraus terms for discarded dimension d. This necessary count alone does not construct such a realization. |
| Approximation with one fewer dimension | [Ezzell, Holmes & Coles](https://arxiv.org/pdf/2203.00811), Theorem 2 on trace-distance state approximation. [Lancien & Winter](https://arxiv.org/abs/1711.00697) study low-Kraus-rank approximations under other output criteria. | The discarded spectral weight gives a state bound. A channel must also satisfy a partial-trace constraint. The construction below meets it for this example. |
| Memory needed between operations | [Bisio et al.](https://arxiv.org/pdf/1112.3853), Definitions 3–4, allow classical assistance at specified stages. [Pollock et al.](https://arxiv.org/pdf/1801.09811) probe memory by interventions. [Liu & Han](https://arxiv.org/abs/2610.20536) impose a protected subsystem and intermediate graph constraints. | Different resources. An environment discarded at the end and a memory passed between stages need not have the same dimension. Liu & Han, [Proposition 1 and Theorem 2](https://arxiv.org/pdf/2610.20536), distinguish graph cost b from process cost ab for an invertible example and test controlled-process feasibility by graph inclusion. The even R29 channel kills input off-diagonals, so their invertibility premise fails. |
| An internal event must occur | [Page & Wootters](https://doi.org/10.1103/PhysRevD.27.2885) and [Moreva et al.](https://arxiv.org/pdf/1310.4691) use clock correlations. [Connes & Rovelli](https://arxiv.org/pdf/gr-qc/9406019) propose a state-dependent flow. | Conditional dynamics and a proposed choice of flow do not exclude R29’s idle realization. No first physical action follows here. |

## Reconstruction and three additional controls

[Run the verifier](verify_crr_audit.py) with Python 3, NumPy and SymPy. It transcribes the five printed §84 matrices scaled by six. In zero-based z,x,u order the exchange swaps indices 21 and 5. The even and odd input columns are (3,22) and (4,21). Rank is computed over exact integers. Spectral and phase checks use floating point. These are mathematical tests, with no historical runtime replay or laboratory data.

For even, odd, combined and full inputs, the exact ranks without exchange are **3, 3, 3, 6**. With exchange they are **6, 5, 10, 19**. The combined value 10 need not equal the sum 11 because restricted amplitude spans need not contribute independent directions. The identity continuation by itself has rank one. Running both instruments while omitting their intervening exchange is a different control.

### A. The rank-five error bound is attainable

On the even span the normalized Choi state is block diagonal, J = diag(A,B)/2. The two output states have unit trace and ranks one and five. Both off-diagonal input operators map to zero. Let μ be the smallest positive eigenvalue of B. The six positive eigenvalues of J include μ/2 as the smallest. A state of rank at most five misses a unit vector in the support of J. Measuring its projector gives trace distance at least μ/2.

Remove the μ eigencomponent from B and divide what remains by 1−μ. Keep A unchanged. The resulting positive block matrix still has input marginal I/2, hence represents a trace-preserving channel. Its rank is five. The removed weight and the compensating increase on the other eigenvectors give exactly **μ/2 ≈ 0.012672503426** in normalized Choi trace distance. This proves optimality for this metric and input span. It does not give a diamond distance, an experimental error rate, or the cost of preserving the two original outcome registers separately.

### B. Same channel and rank, different local access

For the section 83 equal-weight phase inputs, the cross operator on the two records before the common factor 1/2 is |00⟩⟨b|/3, where b = (|12⟩ − |13⟩ − |32⟩ + |33⟩)/2. Both partial traces vanish. Phases separated by δ have joint trace distance |sin(δ/2)|/3.

Apply a joint reflection on the records with unit normal (b − |01⟩)/√2. It fixes |00⟩ and sends b to |01⟩. The second record alone now has the entire phase contrast. The first remains silent. Tracing out both records leaves the same reduced channel and Choi rank, since the reflection acts only on discarded outputs. This is an allowed mathematical comparison of dilations. Physical availability of that reflection was never assumed for the original source.

Thus the reduced channel cannot by itself determine how information is distributed between named records. The dilation, partition and accessible operations matter.

### C. Exactly two intermediate levels suffice for the same even channel

With no side channel, no shared resources and otherwise unrestricted factorization into two quantum channels, measure the even input in its two basis states and send the result as one of two orthogonal states. Prepare A or B accordingly. This [measure-and-prepare construction](https://arxiv.org/abs/quant-ph/0302031) reproduces the map exactly because both off-diagonal operators vanish. A one-dimensional intermediate system would yield a constant output, impossible because A and B have different ranks. The minimum intermediate dimension under these rules is therefore **two**, even though the minimum pure discarded dimension is **six**. If a separate classical bit is free, no quantum memory is needed for this factorization. This construction preserves the reduced map only. It does not preserve the original joint record access, impose Liu and Han’s graph condition or give a reversible two-dimensional environment.

These controls are consequences of standard theory. No priority or external review of the added calculations is claimed.

## Separating prediction test

Fix the states, permitted operations, channel and readout before looking at data. For each pair, ordinary theory gives D = ½‖AΦ(ρ−σ)‖₁ and r = rank J(Φ) for the specified pure-record task. CRR currently returns exactly those quantities. A distinct principle would need an independently stated restriction that rules out an otherwise allowed realization, together with an observable consequence. For example, derive why the original exchange must occur while identity is excluded, without putting execution into the premises. Then specify a readout that separates their predictions. A nonzero capacity cost conditional on exchange cannot select exchange.

## Search limits

Targeted public web and arXiv searches on 31 December 2026 covered the exact phrase “consequential relational retention”, parity and qutrit exchange with Choi rank, fixed-marginal correlation detection, quantum masking, mixed environments, low-rank trace distance, quantum protocol memory, protected-subsystem synthesis and relational time. Full papers or relevant sections were inspected where accessible. The Liu–Han preprint was checked in full text. Searches also followed its citation to [Sekatski’s programmable bottleneck framework](https://arxiv.org/abs/2608.25010) (abstract reviewed). No exact prior report of this operator tuple and rank table was identified. Different notation and incomplete indexing limit that negative result. Priority, patentability and experimental confirmation remain unassessed.
