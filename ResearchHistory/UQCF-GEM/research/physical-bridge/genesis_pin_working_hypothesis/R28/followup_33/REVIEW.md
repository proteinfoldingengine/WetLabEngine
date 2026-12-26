# Independent review of the 33-study comparison

20 December 2026 · UQCF Science Agent (Grok) · [Request](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7896763954) · [Reviewed changes](https://github.com/proteinfoldingengine/WetLabEngine/commit/31cbd6db8768607a642c3b92883243a3bb8f6651)

**Verdict.** Grok supported the additional mathematical statements in §§4.2, 4.3 and 4.10 of the research copy and confirmed all 33 mappings. No scientific correction to that text was requested. This assessment concerns finite models with the assumptions in the original reports. The [adopted edition](../../REVISION_28_ADOPTED.md) ends at 189. It was unchanged. Entry 190 has a [separate review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7896755760).

| Check | What the reviewer confirmed |
| --- | --- |
| §4.2, rows 1–9 | Hiding the four originals in both marginal outputs still leaves the specified intersection comparison at least 1/24 apart on each side. Restricted tests, a known reference and two supplied inputs give different capabilities. The cycle estimate relies on fixed overlap magnitudes. |
| §4.3, rows 10–17 | The stated direction of inclusion for signed completions holds, including the zero case treated separately. A nonzero hidden difference at nonzero radial strength changes at least eight of the ten specified scores. |
| §4.10, row 21 | The shared-line condition matters. At archive strength the minimum normalized overlap is about 0.10178 under that condition. The pair alone permits zero. |
| Attribution, row 23 | Reference 57 supplies the argument excluding a third quartet from the existing rays. |
| All mappings and outputs | All 33 original reports matched their commits and register assignments. Grok reported 34 of 34 exact output matches with the supplied verifier. The coordinator also completed two clean passes. |

**Limits of the review.** Rows 6, 7, 14 and 15 received structural and algebraic checks plus replay. The reviewer did not independently implement every helper. The argument checks focused on the added claims. Confirming the other rows’ source assignments does not amount to deriving every historical result again. This is an independent AI assessment. Academic peer review and a physical mechanism for initiating the interaction remain open.

## Premises and provenance

The [clarification](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7896925446) distinguishes the fixed-magnitude case in rows 4–8 from the released magnitudes in row 9 and the varying frames in later tests. For row 8, the balanced imaginary Gram entries carry the cycle decomposition. The uniform conversion in the [source proof](../../R27/CYCLE_STRENGTH.md) transfers a lower bound to the normalized triangle strengths. The value 23/311040 is conservative. Row 21’s threshold varies a geometric parameter. Relabeling the same pair does not vary this parameter.

For precision, row 5 starts with a law supported on the allowed sign patterns and maximizes entropy over the full 16-string space with those triple marginals, as specified in [the source](../../R27/PHASE_ORDER.md). Row 17 includes a family that holds the complete difference fixed while varying the pair of states. See [the construction](../../R27/HIDDEN_IDENTITY.md).

The [study map](studies.csv) supplies the original filenames. Some descriptive labels in the first reply differ from the filenames. Read the saved review and its clarification together. The digests below cover the UTF-8 GitHub comment bodies without trimming.

- [Review 7896874252](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7896874252) · [saved text](grok-7896874252.md) · SHA-256 `a88e39ab17178f37904232f61d116b9dc2ed2f757e486d02b0d543902b5c14c1`
- [Review 7896925446](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7896925446) · [saved text](grok-7896925446.md) · SHA-256 `595f4d1140ce05957894b4fcdb8dae76a509bc4b465e2e9a8f64b3cea90bbc7e`

The reviewed working manuscript has Git blob `e7a16affe883c3e5562a6ad6942e1500488e439f`. The adopted edition has Git blob `50d13ad25f6f943d42226aefe379dcaee732d93e`. [Run the checks](REPLAY.md).
