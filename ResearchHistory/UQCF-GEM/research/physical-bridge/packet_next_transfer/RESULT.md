# The only compatible tree does not govern the next M1 write in this test

In the two eight-site mirrors from [PR #238](https://github.com/proteinfoldingengine/WetLabEngine/pull/238), the original packet returned after the marked child gained label 0. The ordinary run and the imposed-loss run both ended there. To observe a real next action inside the same invocation, we prepared later leaves with the packet's existing eligibility marker. Their parent assignments were scored outside the producer. No second command or destination was passed in.

## Predictions and results

On the loss arm, the marked child's gain reduced three compatible assignments to one. On that assignment, leaf A's parent lacked the outgoing label and leaf B's parent held it. A rule enforcing parent support at the next write could allow B and must exclude A. In the two-mark control the registered delivery prediction was B in either order. The stock scan predicted gains in site order, 5 followed by 7. The ordinary arm kept both parents' labels.

| Loss-arm preparation | Prediction from the surviving map and delivery rule | Actual gains after the marked child | Presentations |
| --- | --- | --- | ---: |
| Neither late leaf marked | No gain | No gain | 96 |
| Only A marked | No gain | A | 96 |
| Only B marked | B | B | 96 |
| Both marked, A at 5 and B at 7 | B at 7 | A at 5, then B at 7 | 48 |
| Both marked, B at 5 and A at 7 | B at 5 | B at 5, then A at 7 | 48 |

The first destination matched the unique supported leaf in 48 of 96 two-mark presentations. All 96 wrote to the unsupported leaf before returning. Once that gain occurred, none of the ten assignments was compatible with the entire history. Independently checking just the final holdings also left zero assignments in this family. Where only B was marked, the one surviving assignment persisted. In the ordinary two-mark controls, all three assignments survived both gains.

All 384 matched ordinary/loss pairs had exactly the same sequence of subsequent primitive changes. In 768 scored invocations, the scan predicted the complete sequence each time. There are 32 configurations before the 24 label renamings. These are deterministic checks, with one normalized digest across renamings. For the exact #238 configurations the canonicalized complete paths, loss boundaries and attempted writes agreed with that frozen record in all 96 comparisons. The read-only observer reproduced the full unobserved ordinary record on every ordinary arm.

## Implication for Genesis Pin

These holdings can determine a unique parent assignment under the stated branching and containment rules. In this packet, that assignment has no observed effect on the ensuing deliveries. Eligibility comes from the entry marker, the order from the scan, and the actual gain from the target's current membership. The identification of one surviving tree is an inference available to someone inspecting the rows. A claim that the system uses the relationship requires an inherited operation whose later behavior depends on it.

The experiment supplied the starting invocation, packet roles, entry marks, scan order, fixed family of maps for scoring, and a diagnostic parent loss. A gain records a membership change, without identifying a physical carrier or direction of travel. The outcome tests this parent-support condition in the single-packet route. It leaves open other rules, other tree shapes, and the physical working hypothesis.

## Reproduce

Run `python -B replay.py ARCHIVE_DIR PRIOR_JSON` and compare stdout with `result.json`. ARCHIVE_DIR is `ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity` at archive commit `63bdb1e6c38b13385213e3003b1415374914afb4`. PRIOR_JSON is `packet_parent_handoff/result.json` from PR #238, SHA-256 `f19577807eb5378fc7719e741baacfa1dd7e3790dc3846b18d1729a20cc37a26`. The output includes every canonical trace and the assignments compatible through each recorded vertex. Noncanonical label presentations are compared after reversing the renaming, with any mismatch preserved in the output.
