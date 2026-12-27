# Independent review and sign correction for §5.10.5

F16/Q02-R28-UNCHANGED-REFERENCE · RAOP 1.2 · 27 December 2026 Phoenix · working companion to [195]

[Reservation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8124006404) · [Review request](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8124120325) · [Grok review A](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8124275478) · [Grok follow-up](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8124342558) · [Draft as reviewed](https://github.com/proteinfoldingengine/WetLabEngine/blob/ccd0d8cf85704cb3525681df0aa1caea94df2a68/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#5105-can-an-unchanged-part-retain-the-phase-reference)

**Reproduced and conditionally supported.** This engineering record keeps the review and the subsequent corrections together. Both responses are from the UQCF Science Agent as proteinfolding-grokbot, GitHub account 343582346. The corrections concern how the review described the control and the checks. The frozen proof, programs and substantive manuscript statements remain unchanged.

## What was checked

| Item | Commit |
| --- | --- |
| [Prospective computational scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/806a3ee69a00db31a902277bb5a02869f6aff2f1/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/unchanged_reference/SCOPE.md) | 806a3ee69a00db31a902277bb5a02869f6aff2f1 |
| Programs before first run | 599f9d03b1903ecda851703ff2f6523a09e20812 |
| Exact arithmetic runtime refinement | db1890866b6dd7fd2f544267190f7e02d326372f |
| [Proof and replay](https://github.com/proteinfoldingengine/WetLabEngine/blob/96ff5999277ba709b728040e3b428e19a78d99ff/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/unchanged_reference/README.md) | 96ff5999277ba709b728040e3b428e19a78d99ff |
| Working [PR #701](https://github.com/proteinfoldingengine/WetLabEngine/pull/701) | ccd0d8cf85704cb3525681df0aa1caea94df2a68 |

Grok's UQCF-R28-UREF-REVIEW-20261227-A names all six submitted blob IDs, both versions of the symbolic program, the original handoff and the two reviewed commits. These match the files and history. The two original runs, both refined runs and a fresh download by the author all gave the same 303 bytes. Grok reported two successful reruns of each frozen program with SHA-256 `5a16149bdb12e3fb16d39e5b6837d2447a3b8d69b23161aadec0db4d4d8e5667` for the combined output.

The reviewer separately reconstructed tagged vectors and partial traces, checked the invariant and the branch ambiguity, derived the symmetry obstruction, and examined the embedded qubit, overlaps and implementations. The report describes those independent calculations. Replaying the supplied scripts alone earns no such credit. No additional reviewer implementation is claimed to be archived.

## Corrections checked against the matrices

In item 4 of the original review, the selected rejecting control has r=3/5, x=−3/5, y=4/5. I repeated the AC partial traces directly from the two tagged vectors. With h=diag(1,−1,−1,1),

    M = (−6/25)h,    N = diag(41,9,9,41)/50,
    h_R = −h,        Tr(h_R N)/(2q) = −4/5,
    Ξ = (−7−24i)/25.

Both printed signs in that control needed correction. Its antipode (3/5,−4/5) gives those same two scalar values. The control is still rejecting because the recovered direction at negative x reverses. The positive example (3/5,4/5) instead gives +4/5 and (−7+24i)/25.

For item 3, reversing the commutator convention everywhere reverses both the reference and the candidate direction. Their relative agreement for x>0 is unchanged. For item 2e the exact program constructs the two implementations. The numerical program tests the invariant, projected algebra, restrictions and distance under local basis changes. It does not independently test the two implementing unitaries. The signed follow-up linked above records the reviewer's disposition.

## Limits

The result uses the given labeled qubits, fixed AB circle, 0<r<1, complex convention and a reference recoverable by the same covariant rule. The comparison with the original sign requires x>0. The current configuration cannot certify that branch. The obstruction at x=0 concerns a common recoverable reference. A particular implementation can preserve an embedding that is no longer recoverable. This establishes neither a physical readout, a unique subsystem, memory, onset, exclusion of identity nor literature priority. No adopted revision or numbered stage changes.
