# Prospective q3 source-role copy and P1 grade ledger test

Date: 2026-12-06 America/Phoenix. Parent [PR #230](https://github.com/proteinfoldingengine/WetLabEngine/pull/230); prior grade-overlay stock negative test and independently accepted stock A/B fixed-cut support contrast are known. **This protocol was committed before the new ledger verifier.**

## Question and exact objects

The original v16.53 worker's `clear_role` moves membership supports at leaf sites 6 and 8 from role3 to role1 through FOUR add-before-delete primitive toggles in the actual verified A path after frame19 (A masks [539,551,673,865]). The original single-source grade `g` in P1 is an *extensive scalar grade on sites*, not a role label. Test the tempting but unearned hypothesis that `membership(i,s)=1` means “role i owns the original unit at site s” at every intermediate primitive state. If this is mistaken, how precisely does the mistake manifest?

- Unmodified exact source: v16.53 producer.py blob `0501a1b32c0a660646ff95ecbb8a37a8f2e04b80`, verifier.py blob `54e23706c170d0bb82c1b78161290145b6b99af7`; original previously reviewed q3 A/B test scripts are pinned in [verify.py](verify.py). Reuse actual A path frames 19..23 and B at frame18, no manually edited old code, original independent path-check.
- P1 candidate site-origin vectors: `g_a=a e6+(1−a)e8` with exact rational nonnegative a in {0, 1/4, 1/2, 3/4, 1}, total=1. These are diagnostic decorations, NOT stock arguments or acquired grades.
- Diagnostic "incidence-owned" role grade `R_i(H,g)=sum_{s:role_i\in H_s}g(s)`. The total role mass `M(H,g)=sum_i R_i` is **not** a P1 invariant; compare it to the true site total `sum_s g(s)=1`. Restricted to grades on these two sites, both sites have exactly one holder at frame19; thus M=1 initially.
- Compute M at **every actual stock frame** 19,20,21,22,23, and the role1 and role3 marginals. The original add-before-delete operations should produce source-dependent transient double-counting.
- Compare to genuine extensive P1 site grade, which remains fixed because stock `clear_role` changes role membership masks but not the set of sites or a P1 contraction. `P_XY(g)` to retaining root5 but dropping 6/8 sends every `g_a` to e5. Expose the kernel direction e6−e8.

## Prospective predictions (may be disproved)

1. Actual first four q3 clearance edits copy site6 to role1, copy site8 to role1, erase site8 from role3, erase site6 from role3 (their chronological order is prescribed by original `clear_role` sorted and reversed `used`). The site-holder multiplicities across frames 19–23 are (1,1),(2,1),(2,2),(2,1),(1,1). If the actual path differs, report failure.
2. For grade `g_a`, diagnostic M across these states equals `[1,1+a,2,1+a,1]` **or another formula dictated by the observed actual edit order**. Do NOT hardcode a formula if source shows reverse deletion of site8: then after removing site8 total =1+a; correct.
3. The native original support path and future action remain independent of a, since no grade input is supplied; nevertheless an *externally evaluated* role-incidence total can temporarily exceed one. For W6 and W8 the first duplicate step occurs at different primitive edits. This demonstrates that naive role claims cannot automatically be interpreted as conservative original-unit custody; it does **not** prove physical no-cloning or exclude a separate allocation/grade ownership map.
4. General **sibling-retraction noninjectivity:** P1 maps every g_a to e5. No source-blind function of (fixed membership masks, e5, fixed pending cut and original current local support) can recover a for all a. A swap-equivariant, deterministic, nonnegative **integral** singleton lift of e5 into exactly one of interchangeable leaves6 or8 is impossible: input is invariant under leaf swap, neither integral output singleton is. A real-valued swap-equivariant split (1/2 each) is possible but reconstructs neither e6 nor e8 as an inverse to the many-to-one retraction. State precisely which symmetry assumptions are in force; a native named leaf index could defeat symmetry only by importing that datum.
5. No original site contraction is claimed in this clearance. Any virtual per-role grade allocation or duplication warning is a post-hoc read unless an inherited original operation actually computes it.

## Falsifiers, controls and scope
- Original A/B pending-cut replay, exact masks, exact four primitive toggles, and original independent verification must pass. A mutated actual role holding changes the original mask and belongs to the already verified **support positive** control, not a P1-grade-only test.
- Use exact Fraction rational arithmetic and two independent ways to compute diagnostic mass (sum over roles and weighted site-holder counts). For each a, verify actual grade conservation on unchanged sites, grade retraction and output masks. No P1 grade supplied to stock.
- Test leaf6↔leaf8 swap at A frame19: their role memberships and ternary shape are equivalent **after forgetting source names/order**, while g=e6/e8 are swapped. If order/indices are intrinsic, state that assumption and do not claim intrinsic symmetric nonselection.
- Preserve all failed experimental checks in Actions, report exact source blobs and logs, freeze stdout and seek adversarial review. This is a mathematical no-automatic-ownership theorem, not a physical no-cloning theorem.

**Status:** preregistered prospective extension of PR #230; native_bridge NOT_DERIVED; no physical quantum/spacetime claim.
