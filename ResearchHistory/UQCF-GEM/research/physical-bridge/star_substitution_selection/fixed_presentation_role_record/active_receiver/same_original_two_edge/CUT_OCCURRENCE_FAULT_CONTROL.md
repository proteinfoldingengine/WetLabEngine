# Exact R-release occurrence fault control

**Status:** post-exploratory frozen control on the already reviewed two-edge relay. This was not prospectively preregistered and is not relabelled as such. The exploratory observation was disclosed in PR #228 comment 7438397548 before this freeze.

**Scientific parent:** `e936bb556ab0dedb00177222539c3c01b10007b6`, which adds only `cut_occurrence_fault_control.py` to the independently reviewed relay evidence. The accepted relay itself remains scoped by `REVIEW.md` at head `769504ca64bbc54b97dd5d8f9ebb00af865a7591`.

## Frozen claim

The script first reproduces each pinned v16.52 arm. It then performs a deliberately non-stock fault injection: inside the unchanged 19-node replacement call, intercept exactly the role-1 loss at R, restore that one membership bit, and delete only its emitted deletion frame. The replacement returns normally; the caller bookkeeping, every other membership edit, and the fixed receiver prior are left unchanged.

For both published arms:

1. the mutant executes a complete continuation rather than a failure-shortened suffix;
2. after the omitted R loss, the remaining edit list is exactly the stock list, with 12 edits and the same immediate next edit R gains role 6;
3. the phase-kind trace is unchanged;
4. the terminal table differs from stock only because R still retains role 1; and
5. the original independent path verifier rejects the mutant with `InterfaceNotPreserved: exact canonical endpoint`.

## Interpretation to review

This is evidence that, on this exact fixture and under the stated injected-return semantics, the subsequent worker actions are not gated on the actual occurrence of the R role-1 release. The terminal verifier detects the missed event but does not select or enforce the next native action.

This does **not** establish a legal alternate solution, a universal no-consumer theorem, absence of the event, or a physical mechanism. It does not negate the independently accepted same-original two-edge grade relay. It narrows the unresolved correspondence: another stock construction would need a real release-dependent local action, or an inherited receiver operand whose availability changes at the release.

## Required adverse checks

Independent review must check that the hook fires exactly once per arm, removes only the intended deletion frame, restores only the intended bit, preserves the full remaining edit sequence rather than merely its length, preserves the phase-kind trace, and is rejected at the canonical endpoint. Any broader claim must be rejected.
