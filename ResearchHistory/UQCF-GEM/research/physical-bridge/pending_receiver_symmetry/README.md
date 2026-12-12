# Genesis Pin: symmetry-safe saturation of all eligible pending losses

**Status: bounded conditional mathematical construction; native Genesis Pin initiation NOT_DERIVED. No Gemini or external AI review was called.**

This is a direct continuation of [PR #291](https://github.com/proteinfoldingengine/WetLabEngine/pull/291), using the exact original tree `(-1,0,0,0,1,1)`, three ordered views, the fixed active/quiet family, original v16.26 deletion semantics and original v16.34 single-incidence equality-of-q adjacency. This stacked work does **not** introduce an inherited dispatcher or claim a physical law. Original archive: `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`; original blobs: `engine.py c10ac57f988a439144e21898bd2b33ece0838a9b`, `producer.py 2de7a5016f93ca8b664921e1a7f44486396e18a5`.

## First theorem: 120 two-candidate receipts cannot choose one equivariantly

PR #291 proved that 1,224 of 2,721 admitted root-child cover-raising losses have exactly two eligible **one-gain** repairs. On the complete rooted-tree, view-label automorphism group (view permutations S3 and sibling swaps 2↔3, 4↔5), precisely **120** of those 1,224 authentic loss receipts admit a stabilizing automorphism that exchanges the two admissible receivers. The automorphism fixes the full before-state, after-state, actual source view, deleted child and root-parent structure, not merely the local cover value.

Concrete witness, masks including the root bit:

```text
before [7,7,63], source view2 deletes child2
after  [7,7,59]
eligible one-gain repairs: +child3@view0 OR +child3@view1
```

Swapping views 0 and 1 fixes that entire event and interchanges its two candidate responses. A deterministic permutation-equivariant *single-receiver choice* must be fixed by every symmetry of the input; neither candidate is. Thus this exact contract cannot yield one compulsory receiver under a label-independent rule. An equivariant stochastic chooser gives no individual choice more than probability 1/2. This does **not** prohibit the unordered set, a multi-receiver operation, a new state distinction, or an inherited physical symmetry-breaking law. In the other **1,104** two-candidate cases no such candidate-exchanging automorphism was found in the fully enumerated group; that does not make either choice compulsory.

## Second theorem: a label-independent precommit bundle exists for every admitted root cover 1→2 loss

Given the original **prospective, uncommitted** source leaf loss `r=(before,s,c)`, obtain its proposed adopted state `Z`. Let `K` be the actual children of the affected parent in the union. For every non-source view `j`, compute the deficit `D_j = K \ support(Z_j)`. Put `d=min_{j != s}|D_j|`, select **all** recipients with `|D_j|=d`, and add **all** their missing children before executing the same requested deletion.

This is the **minimum-deficit all-tied saturation proposal**, not an inherited Genesis operation. It uses no numerical priority, receiver index, chosen first write, goal endpoint, or external donor dictionary. The SOURCE receipt and complete current holdings are inputs; choosing the batch and initiating its execution are newly specified.

**Proof of exact-q legality.** Before an accepted root 1→2 loss, the source view covers every root child, and no other view does (otherwise cover would remain 1). Every non-source recipient has the root. Every proposed gain adds a missing root child to such a recipient; its ancestor is already present, and the union of nodes is unchanged. Before the loss, the source still covers all root children, so local cover stays 1 after **every** gain. After all gains, at least one selected receiver covers all children, so the subsequent source loss also leaves root cover 1. Other parent covers are unchanged because only root-child membership is added and their descendants are not modified. Therefore every primitive gain, and the final compensated deletion, is an exact-profile v16.34 edge. All gains commute as incidence additions and every ordering yields the same endpoint. The compensated deletion is original-v16.26-admissible because the source view has not changed and the union remains covered. Its trigger is **false**, whereas the original uncompensated active receipt had trigger **true**.

### Complete finite test results

| Smallest deficit and number of tied receivers | Events | Pre-loss gains per event |
| --- | ---: | ---: |
| Deficit 1; one receiver | 1,314 | 1 |
| Deficit 1; two receivers | 1,224 | 2 |
| Deficit 2; one receiver | 18 | 2 |
| Deficit 2; two receivers | 165 | 4 |
| **Total** | **2,721** | **1–4** |

The independent executable enumerates all 20 legal ancestor-closed masks, every covered ordered three-view array, and every original-semantics admitted root-child 1→2 loss. **All 7,758 distinct permutations of precommit gain operations** pass complete-q preservation and union tests. **65,304 relabeling checks** (2,721 events × 6 view permutations × 4 rooted-tree sibling automorphisms) confirm the *unordered action set* is covariant. The original fixed quiet `Q=[5,23,43]→Z=[1,23,43]` has local cover 2→2, so the proposed saturation operation does **not** run and does not change the nominated receiver. The fixed active `A=[1,23,47]` selects its sole child3@view1 gain as in PR #291.

A four-gain witness is `[3,5,63] −child2@view2→ [3,5,59]`. The two equally deficit-two recipients are views0 and1; the gain set is `{(0,2),(0,3),(1,1),(1,3)}`, yielding `[15,15,59]` after the original source deletion. All 24 gain orders are legal exact-profile primitive paths.

## The real missing link is unchanged

The theorem **solves the structural non-uniqueness of an admissible repair by allowing an unordered multi-receiver set**, not the physical initiating law. The original v16.26 `atomic` already *commits* the uncompensated A→Z event. An externally supplied precommit saturation replaces it with another full receipt. The original v16.34 adjacency requires exact q and does not itself launch this pending transaction. The source does not provide (i) receipt-owned scheduling before the original commitment, (ii) a native atomic or distributed transaction boundary to adopt the unordered set, or (iii) independently justified physical coupling semantics.

Thus **all 2,721 conditional geometry-preserving compensations are constructible in this model**, while the objective of a complete endogenous Genesis Pin example remains **NOT_DERIVED**. A full physical derivation would need to identify an unchanged originating operation that starts the correct transaction from native information and adopts its result, or state a genuinely new physical postulate openly. A stochastic/simultaneous operation must have its own original adoption rule; merely declaring these gains to be simultaneous is not proof.

## Audit controls and evidence

- [`symmetry_test.py`](symmetry_test.py): reimplements pinned original `q`, admitted loss and exact adjacency, enumerates the entire automorphism group and proves the 120 stabilizer counterexamples and **3,762** distinct original 1/2-candidate precommit orderings (1,314 single gains plus 1,224 doubled orders). The original complete fixed quiet control is preserved by the separate saturation test.
- [`saturation_test.py`](saturation_test.py): full all-minimum-deficit bundle, all-order tests, 65,304 transported set controls and fixed quiet refusal. It imports only the neighboring independently written `symmetry_test.py`.
- Original sources were inspected by their immutable Git blob IDs. The calculations were run locally in logically equivalent independently written Python checks; committed scripts provide a separately reproducible implementation. **No GitHub Actions run and no external AI review is claimed.** All source code on this branch is new diagnostic material; it is not inherited runtime code.
- This new research branch is stacked on PR #291 and remains draft/unmerged; thesis assertions and the statuses of PRs #288–290 are unchanged.

**Next falsifier:** examine any proposed original parent/receiver handler for an actual pending-operation record, a source-owned invocation, a permutation-covariant adopted multi-receiver transition, and the unchanged fixed quiet contract. Do not count preselected batch semantics as inherited simply because each constituent edge is original-legal.
