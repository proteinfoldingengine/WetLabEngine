# Relational information acquisition: an exact conditional access-rank theorem

**Status:** exploratory GPT-only mathematical result, independently executed exact-arithmetic audit, NOT a derived physical interaction law. No Gemini, external review or CI. Continues PR #301 and the user's approved pursuit of a possible relational information-transfer principle. The existing fixed six-vertex and coherent quantum quiet contracts are not replaced.

## 1. Question and inherited premises

Can the independent contrast directions newly accessible after an informational contraction be characterized by relationships alone, without specifying elapsed physical time or metric distance?

The pinned original archive is 0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8. The foundational P1 pushforward is the nearest-retained-prefix fiber sum (lineage.py blob e95e3e978779164dd91f09b80e3389247e6320c2). The enumeration convention comes from enumerate_cases.py (blob 6f2d77d0ceb706acb19cc9adbac0ac6ccded7e65); the four historical carriers are those in verify_certificates.py (blob d6d928982a65c1f72b4b9d3fc7e93c30653fed5f). The new script independently implements these formulas, not an original-module execution.

Credit the prior [edge-read component criterion](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7642466214), which states when a final single owner fiber sum is determined by specified initial edge reads. The present extension determines the entire possible retained contrast space and its rank by a graph on affected owners. It also supplies a finite rank cross-check and positive unit-source witnesses for all graph edges.

We assume an admitted mathematical pruning X -> Y of a finite rooted prefix tree, with D=X minus Y. Denote by r(u) the longest retained prefix of u. The initial comparison holds all retained singleton grades fixed and total grade equal; contrasts d are supported on D. An **explicitly supplied** set C of tree edges is initially readable as exact descendant-cone sums. This is a structural access model, not a claim that any physical receiver owns those reads. After pruning the comparison is allowed to inspect the entire retained grade; that post-access also remains supplied. There is no derivation of a native operation, physical preparation, receiver association, or change of access.

## 2. Exact theorem

Define B as the matrix on Q^D whose rows are the all-ones row and the cone-indicator row of each initially readable edge. The equal-initial-observation contrasts form ker B. Let P be the restriction to D of the inherited P1 fiber-sum map to Q^Y.

The independent acquired contrast directions form P(ker B). Its dimension is the operational linear diagnostic

\[
\nu = \dim P(\ker B)=\operatorname{rank}\begin{bmatrix}B\\P\end{bmatrix}-\operatorname{rank}B.
\]

This is a vector-space dimension, NOT a Shannon/von Neumann entropy, bit count, event rate or physical coupling strength.

Delete from X the edges in C. The resulting forest partitions D into nonempty observation cells S_j (intersect each tree component with D and discard empty intersections).

**Lemma.** ker B consists exactly of the contrasts whose sum on every S_j is zero.

Proof: each observed descendant cone is a union of forest components, so zero component sums imply zero observed cone sums and zero total. Conversely each component has sum equal to its incoming observed cone sum (or total for the root component) minus the sums of its outgoing observed cones. Each term is zero for d in ker B. This also proves the statement when a cell contains no removed address.

Form the affected-owner set V = r(D), and define a simple graph G on V. Put an edge between distinct a,b precisely when there exist u,v in the same observation cell with r(u)=a and r(v)=b.

**Theorem (conditional relational accessibility rank).**

\[
P(\ker B)=\operatorname{span}_{\mathbb Q}\{e_a-e_b:\{a,b\}\in E(G)\},
\qquad
\nu=|V|-c(G).
\]

Here c(G) counts connected components including isolated vertices; the empty graph has zero components.

Proof: in each observation cell the sum-zero subspace is spanned by singleton differences e_u-e_v. P sends each difference to e_r(u)-e_r(v), possibly zero. Conversely each graph edge is realized by such a difference. The edge-difference span of a connected component consists of exactly the vectors supported on that component with zero component sum: telescoping along a path gives every difference to a fixed vertex, and these differences span a dimension one less than the component size. Summing the independent component dimensions proves the claim.

Every edge witness has a nonnegative equal-total preparation pair, namely unit grade at u versus unit grade at v with identical retained singleton grades. These are legitimate mathematical grade inputs, not established physical preparations. For several receivers, the resulting contrast directions can be correlated; the rank is a collective post-readout quantity, not automatically available to any individual physical receiver.

## 3. Consequences and controls

- New grade distinctions are possible if and only if at least one initial observation cell contains removed addresses with different retained owners.
- If an initial read resolves all owner alternatives (every cell has at most one affected owner), the rank is zero. Increasing the set of initially observed edges only splits cells and removes graph edges; the rank cannot increase.
- With no initially read edges, all removed addresses lie in one cell. The rank is max(0, |V|-1). This maximal value relies on the declared equal-total constraint.
- Identity pruning or at most one affected owner has rank zero. The complete fine-edge read has rank zero. These are exact controls, not a universal assertion that a single-owner transfer cannot carry information when total or retained grades differ.

Minimal illustrative positive fixture: fine carrier {root,a,b,u,v} with u below a and v below b, coarse carrier {root,a,b}. Compare unit grade at u with unit grade at v; no retained singleton initially differs and both totals equal one. With no cone read, the new joint retained grade contrast is e_a-e_b, rank one. Adding the initial cone read on root->a already distinguishes this pair and disconnects the graph, so rank zero. The physical availability of either access interface has not been earned.

A stronger proposed **activation** principle is not established. An unchanged state with a newly declared readable effect could also yield a new available distinction; this is an access-interface change rather than a demonstrated coupling. Conversely an interaction can preserve the considered distinctions or erase them. Nonzero nu therefore certifies capacity for acquisition under the admitted map/access contract, not that an event must occur or be activated.

This extends rather than replaces the archived fixed-reader and center-access results (retained_reader_write/RESULT.md blob d85dd9e4178488de9bf27c81111c46a477823a2c; center_access_growth/RESULT.md blob 84e364e0984c509b4011a603fc0dcee34bf62bd6). Those results already distinguish preserving a fixed reader from exposing a newly available one. No novelty priority in general mathematics is claimed.

## 4. Executed exact audit

The independent Python script enumerates 17 rooted shapes through five vertices plus the four original historical fine carriers. For every prefix-retained subset and every subset of original tree edges, it independently computes the stacked rational matrix rank and the graph rank, and checks the span of mapped equal-unit witness differences.

| Result | Count |
|---|---:|
| Carrier/pruning/access configurations | 6,425 |
| Graph and exact rational rank agree | 6,425 |
| Positive acquisition rank | 369 |
| Zero acquisition rank | 6,056 |
| Rank one | 362 |
| Rank two | 7 |
| Unit-pair witnesses (occurrences) | 606 |
| Address relabeling and reversed-storage checks | 6,425 |
| Identity-pruning controls | 411 |
| Complete initial edge-read controls | 197 |
| At most one affected owner controls | 3,505 |

All assertions passed locally. These are exhaustive counts of abstract access configurations, not probabilities of events, unique physical interactions or new results on the original archive's scientific test suite.

The six-vertex control is kept exactly: active [1,23,47] removes child2 at source view2; quiet [5,23,43] removes child2 at source view0; each produces [1,23,43]. Local root cover changes 1->2 versus 2->2. Under the previously used supplied unit-count representation each source loses the same single leaf into its own root fiber, producing a +1 root grade. That source-local increment alone does not give a selector for the active/quiet gate. The audit verifies the two raw table transitions and cover changes, not a native physical response or the separate coherent quantum quiet contract.

Reproduction: python access_rank.py. Python standard library only; exact rational rank using Fraction. The locally executed script and JSON stdout hashes are recorded at publication. No original-source module, CI, external AI reviewer, or empirical experiment is claimed.

## 5. Hypothesis and physical-law research gate

Provisional hypothesis: an informational occurrence may generate a change in relational accessibility that determines which previously hidden distinctions can influence subsequent interactions.

The conditional result gives a concrete candidate mathematical invariant for that hypothesis: dimension of newly distinguishable grade contrasts. Its relational graph is derived from the supplied retained carrier and initial observation model, not a measured spatial graph or a physical geometry.

The next test must earn a native event/access correspondence **without choosing C or post-readout ownership to manufacture a desired result**. Identify one occurring source operation that changes an independently justified receiver-access relation on the same continuing provenance object. Show that the resulting distinction is actually available to an unchanged downstream consumer and changes its retained state or event distribution on the authentic matched active and quiet cases. Compare the effect of an intervention on that access relation, not merely the grade sum or the name of a reader. A positive rank alone does not entail activation, receiver delivery or a chosen transition probability. No physical time, force or distance is derived. A new physical postulate, if needed, must be made explicit and independently justified.

native_bridge_status=NOT_DERIVED; complete_native_example_qualified=false. No Gemini. Draft, unmerged.
