# Native continuation and receiver controls

**Result: state reuse and conditional retargeting were reproduced, but the tested constructor does not provide the missing live handoff. Native binding remains NOT_DERIVED.**

The original `layers` routine genuinely captures the state produced by its previous packet. However, it constructs two paths, reverses one, and rewrites them before returning its result. The proposed first occurrence is outside the allowed domain of the returned path and is absent from every one of the 1,762 returned paths checked. Arbitrary label renaming also changes its selected endpoints. These are failures of this candidate under the declared requirements, not a failure of the original program to implement its specified construction.

The quantum controls establish a second useful distinction. Holding receiver populations fixed does not hold the complete receiver state fixed. A valid intervention can change a joint relation while preserving the complete carrier state, but the intervention must preserve the original domain and its effect must be checked. One apparently natural way to erase the relation fails that domain test.

## Registration, sources and scope

The prospective contract was published and read back exactly before scientific execution, at commit [`4d51835b3b789c8746f3453617562a76365f9dd5`](https://github.com/proteinfoldingengine/WetLabEngine/commit/4d51835b3b789c8746f3453617562a76365f9dd5). Source inspection, analytical predictions and a static caller census preceded registration and are identified separately.

This is an unnumbered bounded diagnostic follow-up to draft [PR273](https://github.com/proteinfoldingengine/WetLabEngine/pull/273). Its publication parent is `e993d76b766b7197b8fda5179753da68ea0556ca`, a draft research head. No integrated-parent, full inherited-stack, merge, external-review or post-merge certification is claimed. The current manuscript and frozen earlier science are unchanged.

Structural sources are unchanged files at [`0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`](https://github.com/proteinfoldingengine/WetLabEngine/tree/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity). Quantum source definitions are pinned to [`33710b92f7d89e6bdc73c31d49f0fe50c6010c38`](https://github.com/proteinfoldingengine/WetLabEngine/tree/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization). Exact Git blob identities and local SHA-256 digests are retained.

## 1. What the original structural routine actually does

The original caller recomputes a minimum cover of `leg.last`, selects an ordered pair from it, and calls the original packet without an externally passed base. The packet therefore captures the state produced by the previous packet. This is a real dependency inside the original program; the test did not add a dispatcher or continuation.

The complete inherited `layers` subdomain comprises 304 cases: 32 with four labels, 80 with five, and 192 with six. All passed the original full certificate verifier. Current-state capture was reproduced throughout; the 272 cases with multiple packets also reuse the previous packet's output. A separately authored implementation using direct subset enumeration reproduced every full output, original path, cover-number list and layer record.

But the caller's output is a constructed path, not the uninterrupted forward execution used to construct it. Its input has cover number at least four, whereas the returned path is constrained to cover number at most three. Accordingly, none of those 304 inputs or first construction edges appears in the emitted path. The same first-edge failure holds across all 1,762 cases, including the new diagnostics and their permutations.

The original certificates are valid. What fails is promoting a temporary construction event into the accepted live occurrence required by the Genesis Pin question.

## 2. Retargeting works conditionally inside the constructor

Four new diagnostic fixtures keep both receiving rows fixed and vary only a remote row. They are source-admissible test inputs, not members of the earlier archived enumeration. The same first local construction edit adds label 0 to row 1 in every arm. It is not the same complete global transition, and it is not an admissible initial live event of the returned path.

Both probes start unchanged across the four arms: probe 5 is `{2,4}` and probe 6 is `{3,4}`.

| Remote row 2 | Next forward packet after the common edit | Probe 5 at forward endpoint | Probe 6 at forward endpoint |
| --- | --- | --- | --- |
| `{2}` | `(0,2)` | `{0,2,4}` | `{3,4}` |
| `{3}` | `(0,3)` | `{2,4}` | `{0,3,4}` |
| `{4}` | No second packet | `{2,4}` | `{3,4}` |
| `{2,3}` | `(0,2)` by numeric choice | `{0,2,4}` | `{3,4}` |

Thus the existing computation can condition a later response on a remote distinction while keeping the two probe inputs fixed. Its next packet reads current memberships; it does not reconstruct a prior event. The enclosing path object nevertheless retains the constructed trajectory for subsequent reversal and clipping. This is not a demonstration that the complete constructor runs without history. The remote relation itself is still supplied in the initial fixture.

The mask arm reaches the stopping threshold after the common edit. Its quiet probes are a result for the forward construction leg only. The final emitted path proceeds to the other leg's endpoint, where **both probes acquire label 5**. It is therefore not a globally quiet result. The mask changes stopping and activation together; it is not selective erasure while preserving an identical second-event boundary.

## 3. Label ordering determines much of the response

All 720 label renamings were tested for each of the two retargeting fixtures. Seven cyclic row rotations were tested separately for each fixture. Comparisons transport the labels or row indices and retain the declared orientation.

| Comparison | Matches | Total | Meaning |
| --- | ---: | ---: | --- |
| Label renaming: ordered endpoints | 12 | 1,440 | Most endpoint choices depend on label ordering |
| Label renaming: unordered endpoints | 24 | 1,440 | Removing orientation does not remove the failure |
| Label renaming: complete emitted path | 5 | 1,440 | Full trajectories are even more order dependent |
| Row rotation: ordered endpoints | 14 | 14 | These endpoint comparisons survive row presentation changes |
| Row rotation: complete emitted path | 6 | 14 | Intermediate traversal order still matters |

Identity permutations are included. These are exhaustive counts for the declared fixtures, not a universal theorem about every constructor or an analysis of all possible unlabeled equivalence classes. Numeric ordering is permitted by the original software specification; it is an additional supplied structure for a claim that the informational relation alone determines the actual destination.

Three deliberately malformed certificates were rejected: an omitted intermediate vertex, a wrong returned endpoint, and a wrong pre-clipping endpoint. Four instrumented diagnostic runs exactly matched four fresh uninstrumented calls, checking that observation did not change the producer's output.

## 4. Quantum receiver matching needs the complete state

For the original record-first writer, write `Y(H)=V H V*`. Its carrier marginal obeys

\[
L(H)=\operatorname{Tr}_R Y(H)=\frac{H+\operatorname{diag}H}{2},
\qquad H=2L(H)-\operatorname{diag}L(H).
\]

Each diagonal entry occurs in two coordinate-plane branches and is preserved; each off-diagonal entry occurs in one branch and is halved. The displayed inverse proves injectivity. Two implementations checked the identity on all nine Hermitian basis elements, including imaginary off-diagonal elements.

Consequently, changing only H while keeping V fixed cannot produce a different intact writer output with the same complete carrier marginal. This statement is restricted to intact outputs `VHV*`. It does not exclude changed writers, record-only postprocessing, or a receiver with a narrower accessible algebra.

The explicit inputs `H0=I/3` and `H1=J/3` have identical carrier populations and coordinate-event probabilities, yet their complete carrier states differ by squared Hilbert-Schmidt distance `1/6`. A populations-only control would therefore hide a local receiver difference.

## 5. A valid relation intervention and an invalid one

Let Q be the original six-dimensional exclusion domain and S the writer range. The complete supplied sharp channel is `C_S(X)=SXS+(I-S)X(I-S)`, retaining both outcomes. Intact writer states are quiet under this channel.

| Intervention | Complete carrier preserved? | Original Q domain preserved? | Observed result |
| --- | --- | --- | --- |
| Dephase the record, mixed input H0 | Yes | Yes | Remains quiet; output is `Q/6` |
| Dephase the record, coherent input H1 | Yes | Yes | Sharp-channel response has squared norm `1/12` |
| Replace joint state by product of marginals, either input | Yes | No | Exactly `1/3` of the weight lies outside Q |

Record dephasing supplies a legitimate carrier-matched intervention within Q. It changes the record marginal and is not a both-marginals-matched comparison; the observed response cannot be attributed exclusively to a change in correlations. Its outputs lie outside the intact fixed-writer image, so they do not contradict the injectivity result. Dephasing is an explicitly supplied experimental control; no native producer or activation is claimed.

The product intervention preserves both marginals and the original coordinate-event probabilities, but violates Q. It cannot count as a valid quiet or positive control. All three original event probabilities remain `1/3` in these examples, illustrating why positive event probability alone does not establish domain admissibility.

The valid dephasing control also shows why a mask must be calculated rather than assumed to silence a response: for H1 it creates a response under the supplied channel. These results test conditional behavior, not a mechanism that chooses and activates that channel by itself.

The primary quantum checker passed 75 exact matrix assertions plus three source identity checks. A separate implementation using pairs of rational numbers for complex arithmetic independently reproduced the basis identities and the quiet, active and rejected controls. Neither imports the other's implementation.

## 6. Expanded source search and the remaining obligation

The prior static source pass inspected every Python path outside the known quantum directory within the pinned physical-bridge tree: 433 paths, 293 unique blobs, no retrieval failures. It found no lexical references to the declared writer and sharp-face entry points. The exact source strings, identities, search terms and verification are preserved. This is a direct-reference census, not a semantic, dynamic or archive-wide absence proof.

The missing obligation remains an original producer that associates an accepted live occurrence with the relevant retained relation, delivers it to an original consumer, and adopts the resulting state on the ongoing native object. The candidate must begin inside the live admissible domain. Temporary states erased or reversed by a later constructor do not discharge that obligation. Nor does defining an operator separately establish its activation.

This experiment rejects the tested `layers` route as that producer under the declared contract. It also supplies precise receiver and masking controls for any next candidate. It does not prove that no inherited or physical rule can meet the requirement, and it does not establish a signal of gravity or any identified physical force.

## Reproduction and review

Read `PROSPECTIVE_CONTRACT.md` for the fixed domain and predictions, `structural/STRUCTURAL_REPORT.md` for the observed call traces, `quantum/RECEIVER_CONTROLS_REPORT.md` for the exact proof and matrices, and `independent/INDEPENDENT_REVIEW.md` for the separate comparison. `reproduce.py` checks the publication manifest, expands deterministic compressed evidence in a temporary directory, and reruns the recorded checks in fresh processes. It compares generated results with the frozen artifacts.

The review is independent implementation within the same GPT model lineage. Any later external or repository-wide verdict must be recorded separately. Passing these finite calculations does not close the native activation gap.
