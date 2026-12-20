# Revision 28 evidence reconciliation

This is an audit of the **proposed** manuscript. Revision 27 remains adopted. The results concern specific proofs, sources and computations within supplied models. They do not establish what initiates a physical interaction.

- [All 183 entries](historical.csv) link each original item to its initial and subsequent independent dispositions. Filter on initial_status = unverified to recover the 46 assigned for follow-up.
- [Manuscript changes](changes.csv) separate six edited entries from five additions. The comparison uses the exact numbered line including the number and excluding its final newline.
- [Review sources](sources.csv) records SHA-256 of each UTF-8 comment body. Original corrections remain visible in the shared thread. The signed-in UQCF Science Agent is an AI reviewer, and its judgments are limited to the indicated work.

## The original 183

**All 46 verification gaps are resolved.** Of these, 44 moved to verified and two were checked as historical documents. [Grok's final disposition](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7896471497) applies to the scientific evidence as corrected. It leaves original machine and timing metadata outside the finding.

| Independent report | Verified in this audit | Prior review reused | Document or metadata only | Unverified | Disputed |
|---|---:|---:|---:|---:|---:|
| [First reconciliation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7895153898) | 112 | 16 | 9 | 46 | 0 |
| [Historical studies and documents](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7895355044) | 135 | 16 | 11 | 21 | 0 |
| [Helper and argument replays](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7895449441) | 142 | 16 | 11 | 14 | 0 |
| [Analytical, source and chart checks](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7895618564) | 151 | 16 | 11 | 5 | 0 |
| [Controlled NumPy comparison](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7895672642) | 153 | 16 | 11 | 3 | 0 |
| [Original logs and dense control](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7895784945) | 155 | 16 | 11 | 1 | 0 |
| [Exact Fourier verification and final disposition](grok-7896471497.md) | 156 | 16 | 11 | 0 | 0 |

Each row supersedes the previous count for the same [183-entry manuscript](https://github.com/proteinfoldingengine/WetLabEngine/blob/3fbb63b53e63e9c84f821ebdb26ff380c9f72181/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md). Verified entries include literature and analytical checks. Prior reuse retains the original review limits. Items 1, 2, 29, 30, 152, 153, 159–161 and 177–178 document governance, manuscripts or prior reviews. None counts as a newly reproduced experiment.

### What changed in the 46

- **Historical studies and documents.** [Grok's follow-up](grok-7895355044.md) reproduced 23 studies. Thirteen were byte-exact, nine agreed numerically and one combined a byte-exact main run with numerical agreement on a control. Entries 152 and 153 are historical documents. The earlier no-verdict record remains a no-verdict.
- **Archived dependencies.** [Nine replays](grok-7895449441.md) gave five exact outputs and numerical agreement for 100 and 102. Two outputs required further checks. The [original helper bytes](../helpers/) are now available together. The prior archive reference for demos does not identify every helper.
- **Numerical comparison.** With the original scripts, we reproduced [both fingerprints for 103 and 112](../output_comparison/). Only two singular values and six projective mismatch values, including the extrema, changed between NumPy distributions. All exact fields agreed. For 100 and 102 switching the same distributions also reproduced both reported fingerprints, including the differences in 11 fields and one field respectively.
- **Ten analytical handoffs.** The original comment bodies match all ten SHA-256 digests. The selected symbolic checks pass. These computations do not reconstruct the historical run logs. Entry 35 explicitly assumes a unit direction and a strictly positive probe strength at most one. At zero strength the conditional contrast vanishes, so the rank formula requires that assumption.
- **Source 69.** [Watrous, Chapter 1, pp. 26–27](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf#page=27) establishes the unique orthogonal positive and negative parts of a Hermitian operator in equations (1.142)–(1.144). Membership of the two parts in a prescribed span is a separate question.
- **Draft 104.** The comparison uses the same translated PR #169 withdrawal pattern at all three sources. With the supplied leaf symmetrization, the result covers 2,380 × 7,381 tests. A broader claim would fail. The [archived diagnostic](https://github.com/proteinfoldingengine/WetLabEngine/blob/66a31a3384fd28ba18847aa2260341d010dacd8d/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_chart_model_tests_2026-12/03_multichart_search/variety_diag.out.json) records a failure at sources (0, 1, 39), vector choices (0, 0, 3) and erasure (0, 6). Timed searches and the remaining draft are outside this result.

[Grok verified eight handoffs and the textbook reference](grok-7895618564.md), plus the analytical arguments for 35 and 36 and the fixed-pattern chart comparison for 104. The [controlled recheck](grok-7895672642.md) reproduced both original output hashes using NumPy 2.3.5. The recorded numerical changes in 2.5.5 leave the exact results intact.

### Recovered evidence

We [recovered the original scripts, figures and logs for 35 and 36](../recovered/). Both JSON digests match the original public comments. Rerunning both scripts produced byte-identical figures and numerical records. We also completed the unchanged dense demonstration for 104, matching the original nine results byte for byte. [Grok independently regenerated all four files and the dense control](grok-7895784945.md). The sampled path and noisy measurement grid remain floating-point controls without interval certification.

**Scope at [the dense rerun](grok-7895784945.md).** The reviewer verified the precise §1.3 claim and the original dense control. The quantum lift is supplied. The 17,566,780 main tests use one designated key in each of 2,380 translation classes. There are 2,830 source rows, including 450 exact repeats. Twenty unique cases hold three pair keys, giving 2,420 pair records. The 2,197 archived variants cover prefixes only. The reviewer initially retained 104 in the unverified column pending the wider study review below.

### Results of the wider review

[Grok's final report on 104](grok-7896136254.md) verified the corrected calculations. The main result survives within the supplied coherent relabeling model. The corrections below are necessary when citing the older exploratory draft.

- **What the labels reveal.** A reduced state in the label-preserving model can have an off-diagonal entry of 1/121. The earlier diagonality argument fails. The two histories use disjoint edited observations, which preserves the claimed trace distance. For charts {0, 3} in the example, that distance is 6/121.
- **Which pattern works.** The fixed pattern passes all 17,566,780 single and pair tests. In a separate sweep of 20,480 configurations, varying the pattern produced 62 failures. A shorter diagnostic omitted one translation class with 16 failures, accounting for its lower count of 46.
- **When a diagonal comparison is insufficient.** The [exact computation](../study_104/small_worlds/) and the [numerical replay](../study_104/python_recount/compact.txt) agree on the 18 settings the original rule left undecided. In all 18, diagonal probabilities match but off-diagonal entries differ.
- **Which records existed.** Of 27 pairs with equal histograms, 19 had different profiles and three of those gave the same reduced state. The 76,369 sampled worlds yielded 319,902 applicable checks. Five labeled runs matched all 2,197 archived variants. The other 9,703 variants and two additional small-system instances are new calculations. The audit does not establish historical execution of these extra cases or reproduce the original machine timings.

### Final editorial and numerical checks

The [editing review](grok-7896419962.md) confirmed that the §5.5 perturbations are examples. It also flagged three outdated scope statements and two omissions about 104. The [corrected version](https://github.com/proteinfoldingengine/WetLabEngine/blob/2bba4bf44733f79e7b377134926c77d8f78c7f82/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) addresses those points. Only 104 changed in the numbered register.

The [provenance addendum](grok-7896421468.md) distinguishes the 935-byte twin output from the script that generated it. The output has Git blob f4cc2c30 and SHA-256 starting 4e528f10. The script has Git blob 12dcd28b and SHA-256 starting 52cc99b6. The C++ program was a later validation tool. The reviewer reproduced the original numerical Fourier minimum, leaving exact verification open at that cutoff.

The [exact check](https://github.com/proteinfoldingengine/WetLabEngine/tree/9ff4ddef35c41df39e1d7a4b723e88d5c4683c6a/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/historical_followup/study_104/python_recount/) uses rational bounds to order 36 distinct squared magnitudes from 968 inputs. It establishes a strictly positive minimum attained 32 times. It runs in the Python standard library and reads the 25 shape coordinates from the pinned PR #169 input.

[Grok independently confirmed the exact certificate](grok-7896471497.md) and moved 104 to verified. The minimum magnitude is approximately 0.20397435223867046. The original double-precision value is about 6.26 × 10⁻¹⁵ lower. Both round to 0.204. This verdict covers the mathematical result. The [separate editorial closeout](grok-7896516735.md) covers the integration at 2bba4bf4 and the [reviewed 189-entry draft](https://github.com/proteinfoldingengine/WetLabEngine/blob/8558a89f9aa7c70442a755f90b00328873cf6c8f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md). It confirms that the three stale statements and both missing qualifications were resolved. This closes the historical evidence check. Formal adoption remains a separate decision.

## The manuscript after the first audit

The [188-entry draft](https://github.com/proteinfoldingengine/WetLabEngine/blob/7b9daa04ecab6745b157b7ceeee74ee3690ae5d6/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) retains 177 original rows verbatim. Entries 4, 5, 32, 69, 89 and 90 changed. Section 1.2 is unchanged from the original review. It distinguishes the author's account of motivation from the dated application of published mathematics. The attribution does not establish priority.

The record for 32 uses the documented verification command. Grok withdrew the earlier discrepancy. The exact prior review for [89](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7890816437) concerns the collective floor and [90](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7890976642) concerns splitting. These correct the shifted links in the first summary without changing any count.

| Added entry | Evidence and boundary |
|---|---|
| 184 | Reports D and I document historical checks. |
| 185 | Reports A–C and the dependency addendum preserve the initial limitations and subsequent corrections. |
| 186 | [Grok's separate review](grok-7895253820.md) reproduced the conditional phase-blindness result. The text of §5.4 and the reference match the reviewed badbbfb3 version at 7b9daa04. A nonzero click probability can coexist with zero sensitivity to these two phases. |
| 187 | Reports E and F preserve the initial failed download for 69. |
| 188 | The G/H reports and 183-entry summary are historical snapshots. Subsequent judgments are recorded above. |

[Grok’s comparison of all three versions](grok-7895729472.md) verified the five additions and the corrected source mapping. The follow-on draft at 8cf9c5d6 corrected the scope of 35–36 and 104. The reviewer called for the Waterloo link throughout, current counts, explicit disclosure of the missing historical evidence and the supplied quantum layer. The three-snapshot comparison applies to those versions.

## Further reviews on 20 December 2026

[The editorial check](grok-7895832080.md) found no remaining mismatch in the reconciliation at [eb47c420](https://github.com/proteinfoldingengine/WetLabEngine/blob/eb47c4200636738c05afd1fbfdfcd235c8f0d154/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md). No numerical rerun was part of that editorial check.

[The separate review of §5.5](grok-7895894668.md) supported entry 189 at [e2fd1faf](https://github.com/proteinfoldingengine/WetLabEngine/blob/e2fd1faf4656cb3498c77f334ebba721f0f78e44/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md). Entries 1–188 remained byte-identical to eb47c420. The new theorem concerns the five specified receiver branches with exact logical retention. The reviewer's two perturbations demonstrate that arbitrarily small departures *can* reveal phase. They do not imply that every perturbation does so. The [coordinator check](../../check_perturbation.py) reproduces both examples and adds a silent pointer rotation. Run it beside the unchanged §5.5 verifier with SymPy 1.14.0. Its [recorded output](../../perturbation-result.txt) is a separate follow-up.

The [study 104 supplement](https://github.com/proteinfoldingengine/WetLabEngine/tree/b523e5bffee6ecc3f3c9d3dd036d138b78c42d3b/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/historical_followup/study_104/) separates the historical prefixes from new runs and identifies two errors in the wider draft. The historical tally above is tied to the cited reports.

[Grok’s interim check](grok-7896027482.md) confirmed both historical corrections and the recorded L4 sample. The original [104 review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7895784945) covers the fixed-pattern result. A [second implementation](../study_104/python_recount/) reproduces the multichart tables without a compiler, checks the original small examples and reruns the historical sample without caching.

### Changes after the first 188-entry draft

| Manuscript | Edited entries since preceding version | New entries |
|---|---|---|
| [8cf9c5d6](https://github.com/proteinfoldingengine/WetLabEngine/blob/8cf9c5d653a2b08165e5b7d52fd858e6862fcbb6/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) | 69, 104, 186 relative to 7b9daa04 | None |
| [eb47c420](https://github.com/proteinfoldingengine/WetLabEngine/blob/eb47c4200636738c05afd1fbfdfcd235c8f0d154/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) | 35, 36, 69, 104 | None |
| [e2fd1faf](https://github.com/proteinfoldingengine/WetLabEngine/blob/e2fd1faf4656cb3498c77f334ebba721f0f78e44/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) | None | 189 |
| [b8b8c62d](https://github.com/proteinfoldingengine/WetLabEngine/blob/b8b8c62dd73f10eb316d313ead5d812fcebf9f24/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) | 104, 189 | None |
| [2bba4bf4](https://github.com/proteinfoldingengine/WetLabEngine/blob/2bba4bf44733f79e7b377134926c77d8f78c7f82/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) | 104 | None |
| [8558a89f](https://github.com/proteinfoldingengine/WetLabEngine/blob/8558a89f9aa7c70442a755f90b00328873cf6c8f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) | None | None |

Run `python -B check_edits.py` to check these transitions. It also verifies that §1.2 is identical to the original 183-entry version at each step.

## Checking this ledger

Run `python -B verify.py` in a checkout with the cited commits. It validates register hashes, receipt identities, status totals, the 32-run log, the recovered manifests and the dense chart output. This is a consistency check. It cannot judge the scientific conclusions.

## Coordinator reproduction

The [32-run log](coordinator-32.txt) lists nine helper runs and 23 historical main runs. All match the SHA-256 values in the unchanged [manifest](../evidence.json) under CPython 3.12.16, NumPy 2.3.5 and SymPy 1.14.0. The [replay tool](../replay.py) verifies archive members directly. Eight packages contain the script only within a tracked ZIP. Counting only these primary runs excludes supplementary commands, timed searches and documents. A match here is to the coordinator's recorded outputs. It does not substitute for a reviewer or certify every archived byte.
