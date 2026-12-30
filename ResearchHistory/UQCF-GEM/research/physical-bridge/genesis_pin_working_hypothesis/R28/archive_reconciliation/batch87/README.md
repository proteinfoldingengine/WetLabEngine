# Batch 87 · What rules out doing nothing?

**Safety alone leaves identity available.** A second requirement can force a unique output without specifying the deletion. Its force comes from excluding perfectly distinguishable responses along selected comparisons. The comparison requirement itself is additional. Nothing here forces an event to occur.

## Recovered premises

[3173](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/view_local_pruning/REVIEWED_DRAFT.md) gives safe idempotent alternatives even with the entire carrier known. [2584](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_information_boundary/REVIEWED_DRAFT.md) isolates positive extension evidence and the admissible interval below. [2637](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_record_followup/roc1_coupling_origin/AUTHOR_ADJUDICATION.md) supplies a separate scalar control. Composition, positivity and attenuation allow the constant multiplier one. This last model is an analogy, not a premise.

Let K be a certified finite rooted prefix tree inside the current carrier. Each of at least two indexed views Y is finite, rooted and prefix closed. Their union is the carrier. Each local output is a rooted prefix-closed subview. Require preservation of the union for all carrier completions and every combination of local outputs. No hitting-band or extra history condition is imposed.

Write B(Y) for the root plus all ancestors, including themselves, of leaves of K union Y that belong to Y. Safety is equivalent to B(Y) ⊆ output ⊆ Y. Each such nonroot leaf can be covered solely by this view in the completion K union Y, with all other views omitting just that leaf. Conversely each true carrier leaf is mandatory wherever present. Every intermediate view Z has B(Z)=B(Y). Indeed Y outside B(Y) consists only of internal vertices of K, since any vertex outside K has a descendant leaf of Y outside K, allowing itself. Thus K union Z stays fixed and its mandatory leaves in Y persist.

## A sharp test for unique selection

Fix K and one index. Consider any downward-closed finite family of possible views. At Y a stochastic rule P gives a distribution on safe outputs. Assume P²=P, meaning that applying the same kernel again with fresh randomness gives the same distribution. This is a mathematical consistency test, not a claim of physical repetition.

A comparison edge goes from Y to Y minus one optional terminal vertex. Every nonminimal Y (Y different from B(Y)) has such an edge. On a specified subset E of edges require only that the two output distributions share at least one possible output of positive probability. No quantitative minimum or equality is stipulated.

**The sole admissible kernel is deterministic B exactly when every nonminimal view has at least one outgoing edge in E.** In particular, if there are m nonminimal views, m comparisons suffice and fewer cannot suffice in this class.

Proof. Any output with positive probability must itself be absorbing. For a fixed input, draw Z from its output and then W from P(Z). The marginals agree by idempotence. Since W is contained in Z, their equal expected cardinalities imply W=Z almost surely. An absorbing nonminimal Y cannot share an output with a strict subview. Coverage therefore leaves only minimal outputs. The interval identity B(Z)=B(Y) forces Z=B(Y), which meets all comparisons.

Conversely, let A be a nonminimal view with no outgoing required comparison. Make A absorbing. At every strict superset X of A with B(X)=B(A), output A or B(X) with equal probabilities. Elsewhere output B. Both possible outputs are absorbing and safe. Every required edge ending at A shares A, and every required edge avoiding A shares the common minimum. No required edge starts at A. This proves necessity for unrestricted stochastic kernels. No permutation covariance or monotonicity is assumed.

## What the assumption costs

- Identity meets safety and idempotence. It fails each required comparison between distinct views. A perfectly copied view can distinguish them, so information alone does not entail overlap.
- Without idempotence, a half identity, half B mixture shares B along every edge yet retains each nonminimal input with probability one half. After independent reapplication that probability is one quarter. Reusing the same hidden coin makes each realized map idempotent but does not implement the kernel square.
- Deterministic rules behave differently. Three nested views with the same minimum can occur as the root, root plus one child, and root plus two successive descendants, with K extending one step farther. On a two-tip optional fork (four views with the same minimum), requiring overlap along a connected spanning tree forces equal deterministic outputs even if one nonminimal view has no outgoing edge. The stochastic converse uses mixtures.
- In the covered case, excluding every nonminimal absorbing view is already sufficient. The overlap test is a way to enforce that exclusion. It does not derive it. When K is just the root all views are minimal, and even full comparison coverage yields identity. The output law supplies neither a trigger nor an information-preserving physical implementation.

## Exact finite controls

Run python3 check.py with assertions enabled. The root is implicit. Bit masks encode optional vertices of a chain, two independent tips and a fork below an optional stem. Extend each tip in K to make all included vertices optional. For each family enumerate every safe kernel with probabilities in half-units and every comparison mask. Columns are masks of views, kernels, idempotent kernels, comparison sets and sets forcing uniqueness.

```
[0, 1, 3, 7] 180 25 8 1
[0, 1, 2, 3] 90 17 16 3
[0, 1, 3, 5, 7] 1620 106 32 3
```

The general proof does not depend on this finite grid.