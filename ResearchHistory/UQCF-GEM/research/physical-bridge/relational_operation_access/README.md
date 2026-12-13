# Relational operation accessibility: a source deletion changes another holder's permitted future

**Status:** new conditional mathematical result and executed independent finite audit. No native physical interaction law derived. No Gemini or external review. Continues [PR #302](https://github.com/proteinfoldingengine/WetLabEngine/pull/302) and the user-approved relational information-transfer hypothesis.

## 1. Exact inherited rule and model

Original archive 0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8, [v16.26 engine.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.26-consistency-increment-law/engine.py), blob c10ac57f988a439144e21898bd2b33ece0838a9b, inspected in full. Its atomic operation requires a nonroot leaf in the deleting view, ancestor-closed holdings, and unchanged global union. Its factor method repeatedly applies admitted deletions toward a supplied endpoint. No autonomous actor or scheduler is assumed here.

Let X be a finite rooted tree with prefix-closed views Y_i covering X. At a nominated receiver j, hold the other views fixed, and write E_j = union of Y_i for i != j. The receiver's immediate deletion menu consists of the nonroot leaves in Y_j that also belong to E_j. Its reachable receiver-only deletion states are exactly

    R_j(Y_j,E_j) = {W : W prefix-closed, root in W, W subset Y_j, W union E_j = X}.

Proof: each permitted deletion maintains closure and the full union, giving necessity. Conversely delete Y_j minus W in reverse ancestry order. Every removed vertex belongs to E_j because W union E_j = X, and each is a current leaf when deleted. Thus all listed W are reachable. This is a mathematical set of possible continuations, not a probability law or a derived physical legality oracle.

## 2. Relational accessibility loss theorem

Suppose an admitted source event s != j removes a vertex v from Y_s. It leaves the receiver's own Y_j exactly unchanged. The external union E_j can only shrink, and the entire receiver-only reachable deletion set can only shrink:

    R_j(after) subseteq R_j(before).

For this full-coverage rooted-tree grammar, R_j strictly shrinks **if and only if** v is a global nonroot leaf, v belonged to exactly two views before the event, and j is the other holder.

Proof. If v remains in the exterior, the reachable sets coincide. Otherwise only the receiver can now hold v. The old and new constraints differ only in requiring v in W. If v has a child in X, that child must already be absent from the exterior: the admitted source deletion required v to be a leaf in Y_s, and no other exterior view held v; ancestor closure excludes their holding its child. Every old reachable W must already retain that child, and hence v. There is no change. If v is a global leaf, the receiver could previously delete it (it was present at both source and receiver), and afterward cannot. Precisely those old reachable states omitting v are now excluded. This simultaneously characterizes the immediate permission loss and the complete reachable-state loss, without searching for a preferred repair.

Thus the source event can change the receiver's possible operations without changing its holdings. The mathematical relation that matters is shared-versus-sole ownership. Neither a physical clock nor a metric enters the rule.

**Interpretation boundary:** this is a change in permitted actions under the declared incidence grammar. It does not prove the receiver observes the permission change, attempts the forbidden action, receives a physical record, or necessarily initiates a different operation. A real occurrence and a receiver-accessible observation remain separate premises.

## 3. Independent finite verification

The executed JavaScript calculations independently reconstruct the pinned atomic admission test. On the fixed six-vertex tree (-1,0,0,0,1,1), 20 legal single-view masks, every covered ordered three-view state and each admitted root-child source deletion:

| Root-cover transition | Events | Receiver deletion graph shrinks | No shrink |
|---|---:|---:|---:|
| 1->2 (active) | 2,721 | 1,872 | 849 |
| No rise (quiet, diagnostic) | 8,814 | 4,740 | 4,074 |
| 2->3 | 36 | 24 | 12 |
| Total | 11,571 | 6,636 | 4,935 |

There can be at most one affected nonsource receiver per event in this grammar. Across all 23,142 event-receiver comparisons, independent breadth-first traversal and the closed-form reachable-set condition agree, and the theorem exactly predicts both immediate menu changes and reachable-set shrinkage. The transported immediate menu-loss sets agree in all 555,408 comparisons (24 view/tree relabelings). No original Python module was imported or executed here. The consolidated [audit.js](audit.js) reproduces the executed JavaScript checks, and [results_summary.json](results_summary.json) records their actual counts and witnesses.

Example: before [1,5,63], source2 removes child2, after [1,5,59]. Receiver1 still holds mask5. Its immediate legal deletion menu changes from {2} to empty, and its reachable deletion states shrink from {1,5} to {5}. The lost relation is precisely the external co-owner of child2.

## 4. Authentic fixed active and quiet control: crucial rejection

Do not confuse the cover-rise classification with the receiver permission change. The original fixed histories are unchanged:

    active: [1,23,47] -- source2 deletes child2 --> [1,23,43]
    quiet:  [5,23,43] -- source0 deletes child2 --> [1,23,43].

In both, nominated receiver1 retains mask23, its menu changes from {2} to empty, and its deletion-only reachable states shrink from {19,23} to {23}. Both sources previously held the same element with the receiver; the exterior loses its last copy in both cases. The *entire* before/after receiver-only deletion graph is identical for the two histories.

This is a matched rejection of the stronger proposed interpretation: permission loss alone is insufficient for the original active-selective consequence. A physical law solely triggered by this local loss of action availability could not distinguish these two events. Their source identities, initial exterior configurations and cover changes differ, but those distinguishing relations have not been earned as an accessible receiver record. The 4,740 no-rise cases with permission loss provide further non-equivalence between the diagnostic root-cover rise and the receiver graph contraction.

The separate coherent quantum quiet contract is not replaced or passed. No actual available physical observation of admissibility is inferred.

## 5. Physical-law research direction

This establishes a more concrete bridge than grade contrast alone: changing an ownership relation changes the admissible future of another holder. The candidate relational accessibility law should distinguish (a) the change of possible actions under inherited constraints, (b) actual accessibility of the event-specific relation to the receiver, and (c) selection/occurrence of a subsequent action. Only (a) is established here.

Next target: trace a provenance-bearing native relation that changes a receiver's operationally accessible action or probability law *differently* between the authentic active and quiet histories, on one continuing object and without a supplied event callback, full exterior observation, or declared legality oracle. Do not install a gate that merely tests cover rise and label it inherited. The decisive experiment must vary the event relation while fixing the receiver's holdings and complete initial interface, and must preserve the quiet response. A particular response need not be uniquely selected if a nontrivial accessible consequence is forced across a justified event class.

Native bridge NOT_DERIVED. Complete native example false. Draft; no merge, external review, CI or physical-stage promotion.
