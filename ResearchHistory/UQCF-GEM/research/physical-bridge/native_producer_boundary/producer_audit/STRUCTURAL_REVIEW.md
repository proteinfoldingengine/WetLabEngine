# Same-lineage independent review of the upstream structural audit

Date: 2026-12-10, America/Phoenix. Review type: separate-agent source, proof, and replay review within the same GPT lineage. **This is not external acceptance or a Gemini verdict.**

## Verdict

**ACCEPT the bounded source-substitution findings, with the original conditional positive preserved.** The unchanged full normalizer does produce and adopt parent edits without receiving an explicit future parent path. It is nevertheless not an implementation of the direct lift's full declared quiet/retargeting contract on these fixtures.

The strongest falsifier keeps the actual complete parent transition fixed, including its actor, lost label, and before/after supports. A valid quiet preparation is changed by the full normalizer even though the direct inherited lift completes that same source event without changing the descendants. This uses neither an idle substitute nor an invalid quiet preparation.

The audit does not establish an archive-wide absence theorem or invalidate the accepted PR271 direct-lift result. The wider native event-to-relation correspondence remains open.

## Evidence inspected and independently replayed

I read the unchanged original `producer.py`, particularly `clear_role`, `lift_root_path`, `_normalize`, `normalize`, and `normalize_four`; its `feasibility.py` and `cover.py` dependency; and the original independent `verify_nested` implementation in v16.54 `verifier.py`. I read both producer audit scripts and their complete deterministic result files.

The source identities were checked by the replay scripts:

| Source | Immutable Git blob |
|---|---|
| v16.53 producer.py | 0501a1b32c0a660646ff95ecbb8a37a8f2e04b80 |
| v16.53 feasibility.py | 9e995e21c9a477034a2fd4be615e28a2551b0bf9 |
| v16.53 cover.py | 7680cbacb22eac984f5377ad0b679e95b4632785 |
| v16.54 verifier.py | e19999dfd46cd134d8191a59da7b8bf2cdb74b43 |

The first three are pinned to commit `f6d4d792aa6ec1d7c058eeb21fa3a4de267dacb8`; the verifier is pinned to `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`.

I copied the scripts and original source files into an isolated temporary directory, ran fresh Python processes, and compared the outputs byte for byte with the stored producer results:

| Output | SHA-256 | Independent reproduction |
|---|---|---|
| results.json | 8165dfd8fe991290c8c5620309cf38ef01e78b574549a8f8abee7dd722cfdc55 | Exact byte equality |
| arity4_results.json | e499b9ff7921b99c707c118e566c4c27516071e94055f2796a92a560618e3f3f | Exact byte equality |

The review additionally recomputed declarative guards on the 20 stored paths: full fixed root, nonempty supports, nesting, single-incidence edits, the global deviation bound, exact endpoint covering numbers, complete source-event boundaries, and the six-case input inventory. Covering numbers were recomputed as a direct minimum hitting-set predicate on the row sets. No source function was changed or patched.

The review code and machine-readable receipt are `check_structural_review.py` and `structural_review_results.json`. These are independent checks of the existing bounded panel, not a new scientific campaign.

## The original positive remains valid

For the direct inherited lift, an admitted parent support loss is decoded from the supplied next root boundary. If the departing label occurs in proper descendants, the original source finds an unused parent label and calls `clear_role`; otherwise it commits only the parent loss. The clearance's descendant writes are actually adopted before the parent mutation.

Under the fixed tree and target profile, the affected receiver set comes from current holdings. On the unique-spare fixture, the replacement comes from current parent support minus proper-descendant use. These are source-derived conditional operations, not diagnostic writes added by the new audit.

The audit's failure is specifically a proposed upstream substitution: using the whole original normalizer to remove the explicit future parent-path input while retaining the direct lift's same one-use response contract. That substitution deserves its own controls because the normalizer has a broader canonicalization objective.

## Profile (2,2): the complete source boundary is changed

The parent begins at `{2,3,4}`. The direct accepted transition is

\[
\{2,3,4\}\longrightarrow\{2,3\}.
\]

The positive receiving leaf initially holds `{4}`; the matched quiet receiving leaf holds `{2}`. In both arms, the direct lift performs the same complete source transition. The positive path has three incidence edits and replaces the leaf's 4 by 2. The quiet path has only the parent deletion and keeps every descendant unchanged.

The whole normalizer produces 37 edits in each arm. Its actual deletion of label 4 at the same parent instead has boundary

\[
\{0,1,4\}\longrightarrow\{0,1\}.
\]

Its root projection contains 30 vertices rather than two. The quiet leaf ends at `{1}` rather than its starting `{2}`. Thus this normalizer cannot be substituted as if it were merely an internally activated realization of the originally fixed complete event.

The same limitation affects the two retained-spare arms: the direct lift produces leaf `{1}` or `{2}` according to the spare in the current parent state; the full normalizer ends at `{1}` in both arms. This is a failure to preserve that declared final response distinction, not proof that the normalizer has no intermediate record-sensitive effects.

## Profile (4,2): the same complete event is preserved, yet quietness fails

This is the stronger comparison because it removes the preceding boundary mismatch. All six cases have the same tree, palette order, target profile, parent support `{0,1,5}`, and three other root children `{2}`, `{3}`, `{4}`. The two leaves below the edited parent are all ordered pairs of distinct singleton labels from `{0,1,5}`.

Every direct-lift and full-normalizer path completes exactly the same root-level event:

\[
P_1:\{0,1,5\}\longrightarrow\{0,1\}.
\]

It is the only root-child membership edit in every path. Both algorithms' root projections are identical in all six cases. All source executions pass the original verifier; none of the quiet arms depends on a failed precondition.

| Initial leaf pair | Declared quiet? | Direct lift final pair | Full normalizer final pair | Direct/full edit counts |
|---|---|---|---|---|
| (0,1) | Yes | (0,1) | (0,1) | 1 / 1 |
| (0,5) | No | (0,1) | (0,1) | 3 / 3 |
| (1,0) | Yes | (1,0) | (0,1) | 1 / 5 |
| (1,5) | No | (1,0) | (0,1) | 3 / 5 |
| (5,0) | No | (1,0) | (0,1) | 3 / 7 |
| (5,1) | No | (0,1) | (0,1) | 3 / 3 |

The direct lift is quiet in both and only the two preparations with no departing label 5 below. The full normalizer is quiet in only one of those two.

For the swapped quiet preparation `(1,0)`, the original normalizer performs four descendant edits that exchange the leaf assignments, then deletes the parent's 5. Its source event is genuine and unchanged, and both leaves are initially nonempty with exact interior covering number two. Counting this as an invalid input or as an idle-event substitution would be incorrect.

The retargeting control is also substantive. Moving 5 from the right leaf in `(0,5)` to the left leaf in `(5,0)` moves the direct lift's response and preserves the unaffected leaf. The normalizer still ends at `(0,1)`; on `(5,0)` it performs seven edits and also changes the initially unaffected right leaf. Therefore its two successful aligned examples cannot justify the full receiver-sensitive contract.

The comparison is about indexed receiver states. Treating `(0,1)` and `(1,0)` as interchangeable after the test would replace pointwise quietness by a different, coarser guarantee. The declared direct-lift contract keeps the actual receiver holdings fixed when 5 is absent below.

## Why the source gives this result

In this profile, the original `_normalize` recursively normalizes the binary child using the parent's ordered labels `(0,1,5)`. Its disjoint-target rule assigns the first leaf 0 and the second leaf 1. After adopting that child trace, the outer call removes the parent's labels beyond its minimum width: here, exactly 5. The other three root children already have their canonical disjoint labels and require no root change.

This gives a real positive source fact: the parent loss is produced inside the original normalizer, without an externally supplied `root_path`. On the aligned active and aligned quiet preparations it reproduces the direct response. But the same canonicalization rule explains why the swapped quiet state is changed. The supplied target and order are doing more than identifying a pending support loss.

This finding is consistent with the earlier parent-projection result: identical parent inputs can yield the same parent edit word while descendant normalizations differ. It does not overturn that theorem or derive a descendant-controlled choice of the parent event.

## Conditional endpoint proposition

Let a constructor produce a fixed receiver endpoint \(c\) for every input in a declared quiet family \(\mathcal Q\), while completing the same accepted source event \(e\). If \(\mathcal Q\) contains two states with different receiver projections, the constructor cannot preserve both receiver projections pointwise.

Proof: quietness would require \(c=R(q)\) for every \(q\in\mathcal Q\). Two distinct values of \(R(q)\) contradict that equality. This says nothing against constructors whose endpoint depends on the quiet input, nor against a different declared response horizon.

The six-case source analysis supplies the needed endpoint premise for this fixture: the full normalizer always ends at the leaf pair `(0,1)`. The two valid quiet inputs `(0,1)` and `(1,0)` therefore make the mismatch unavoidable for this constructor on that family. No physical minimum-action principle or archive-wide canonicalization theorem is needed.

## Final review disposition

- Original conditional direct-lift positive: retained.
- Internal production of a parent edit by the original normalizer: verified on the stated fixtures.
- Substitution preserving the entire declared quiet/retargeting family: rejected by valid same-event controls.
- Failed preconditions counted as quiet: none.
- New native activation or physical event correspondence: not derived.
- Archive-wide impossibility: not claimed.

The scientific value is a precise source-contract correction: an inherited producer is not automatically the needed producer merely because it eventually makes the desired parent deletion. Its full operation must preserve the declared quiet family and response relation on the same event.
