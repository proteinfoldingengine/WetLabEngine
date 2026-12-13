# Relational completion accessibility: exact gain-graph law under inherited constraints

**Status:** exploratory mathematical result; executed independent finite source-formula audit. No physical activation, native receiver read, or empirical law derived. No Gemini or external model review. Continues [PR #303](https://github.com/proteinfoldingengine/WetLabEngine/pull/303).

## 1. Why examine completion accessibility?

PR #303 showed that an admitted source deletion can remove a receiver's legal deletion permission while the receiver's own holdings remain unchanged. However, that restriction is identical in the authentic fixed active and quiet events. Here we test the complementary *gain* graph under the existing exact-profile compatibility relation, not a new repair rule. This gives a different relational distinction without supplying an extra endpoint, preferred receiver, or new dispatcher.

## 2. Inherited mathematical objects

Original archive pin: 0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8.

- v16.26 engine.py, Git blob c10ac57f988a439144e21898bd2b33ece0838a9b: legal source leaf deletion, ancestor closure and unchanged full union.
- [v16.34 producer.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.34-fiber-component-invariant/producer.py), blob 2de7a5016f93ca8b664921e1a7f44486396e18a5: q is the vector of minimum cover numbers of each parent's children; adj admits a one-incidence difference with exact unchanged q. The original components procedure explores the given state graph; it does not select an actual event or invoke a receiver action.

Fix a rooted carrier, its full root-child set K, and a family of prefix-closed views covering the carrier. Let A_i=Y_i intersect K. Let t=tau(root) be the minimum number of views whose child holdings cover K. At a nominated receiver j, hold all other views fixed. The restricted gain graph allows only additions of missing root children to j, one incidence at a time, preserving the full initial q. It is a diagnostic subgraph of the inherited adj graph, not the complete physically accessible command interface.

Each such gain preserves prefix closure (root is already retained), full union, and every non-root cover number: only a root-child incidence changes, so no other parent's child incidences change. Therefore exact-profile legality reduces to maintaining t. No metric or elapsed time is used.

## 3. General conditional reachability theorem

Write W for the receiver's root-child holdings after a sequence of gains. For a fixed exterior, the reachable vertices are precisely

    R_j = { W : A_j subseteq W subseteq K, tau(root; W, exterior) = t }.

Necessity follows from each exact-profile edge. Sufficiency follows because along any monotone path of additions from A_j to W, the cover number can only decrease, and both endpoints have the same cover number. Thus every intermediate number equals t.

For t>=2, a new cover of size at most t-1 must contain the gaining receiver: the fixed exterior alone could not cover K with fewer than t views in the starting configuration. Equivalently, a candidate W is reachable exactly when it cannot cover K together with any subset of at most t-2 exterior views. For t=1, every superset W is reachable.

In particular:

- t=1: every superset of A_j, including K, is reachable.
- t=2: every proper superset candidate W≠K (including A_j itself) is reachable, but K is not.
- t>=3: reachability additionally depends on combinations of exterior holdings.

Hence:

**Completion-access loss theorem.** An admitted source deletion taking t from 1 to 2 leaves the holdings of every nonsource receiver unchanged but removes exactly one vertex from each receiver's restricted gain graph: the complete-cover endpoint K. It also removes the arcs into that endpoint. All other vertices and gain arcs remain.

Proof: the nonsource receiver must have been incomplete, since otherwise it would still cover K after the source loss. The two explicit cases of the general reachability theorem apply to identical A_j.

**No-rise monotonicity.** If the source deletion leaves t unchanged, its effect on the restricted nonsource gain graph can only be a weak enlargement, never a loss of reachable states. For a previously reachable W, removing the source incidence cannot decrease its cover number below t; gaining W in the new state cannot increase the new starting cover number t. Hence the new cover number at W is exactly t. This also preserves previously permitted gain arcs. At t=1 or 2 the reachable sets are actually unchanged, since they depend only on t and A_j.

These theorems concern mathematical admissibility conditional on a source occurrence. They do not assert that all such paths are physically available to the receiver, that the receiver observes their removal, or that an alternative action must occur.

## 4. Exact original matched control

Use the unaltered six-vertex carrier p=(-1,0,0,0,1,1) and the original raw loss of child2:

| History | Before | Source | After | Root cover | Nominated receiver1 gain vertices |
|---|---|---:|---|---|---|
| Active | [1,23,47] | 2 | [1,23,43] | 1->2 | {23,31} -> {23} |
| Quiet | [5,23,43] | 0 | [1,23,43] | 2->2 | {23} -> {23} |

The receiver's own mask23 is identical throughout. In the active history the actual existing adj predicate permits a one-incidence gain of child3 before the source deletion, producing mask31, and forbids the same gain afterward. In the quiet history that gain is forbidden both before and after. The other parent-local cover numbers remain (2,0,0,0,0) in each history.

Thus the **change** of the restricted gain graph separates these histories, although the final graph alone does not. The PR303 deletion graph loses the same permission in both histories. These are distinct inherited admissibility interfaces.

**Mandatory initial-access qualification:** if the complete restricted gain graph or its permission test were independently established to be available to the receiver initially, these preparations would already be distinguishable. We therefore cannot call this a first-acquisition witness from a completely matched initial interface. There is no derived native legality oracle, event-memory carrier, or consumer reading the graph change. The original fixed quiet *physical response* and coherent quantum quiet tests are not certified by this graph calculation.

## 5. Actual executed finite audit

The published [audit.js](audit.js) contains the same JavaScript function executed in the tool calculation; [result.json](result.json) is its exact result object. The original Python sources were inspected, not imported or executed in this packet. Full-q graph traversal was independently compared with direct enumeration of reachable vertices. The test covers every covered ordered triple of legal views and every admitted root-child loss for the fixed six-vertex carrier.

| Root-cover event class | Source events | Receiver gain graphs lose vertices | Receiver gain graphs unchanged |
|---|---:|---:|---:|
| 1->2 | 2,721 | 5,442 | 0 |
| No rise | 8,814 | 0 | 17,628 |
| 2->3 | 36 | 72 | 0 |

All 5,442 active comparisons lose exactly one vertex, the complete receiver root cover. The 3,762 deficit-one cases lose a directly available completion gain; 1,530 deficit-two and 150 deficit-three cases lose a reachable completion rather than necessarily a first move. All 23,142 event-receiver comparisons satisfy the completion criterion. All 555,408 transported comparisons of the complete restricted reachable gain vertex sets pass.

## 6. Wider-star adverse control

The same-cover invariance in the fixed six-vertex case must not be extrapolated to arbitrary cover numbers. Independently enumerate all ordered triples of root-child masks for stars of widths 3,4,5, requiring complete union and a legal source deletion. Masks in this separate star test encode leaves only (implicit common root); leaf bits are numbered from zero.

- Three children: 1,323 events; all no-rise cases leave the gain graph unchanged.
- Four children: 12,348 events; 216 are 3->3, and 144 of their 432 nonsource receiver comparisons gain reachable vertices.
- Five children: 108,045 events; 5,940 are 3->3, and 3,960 of their 11,880 receiver comparisons gain reachable vertices.

All no-rise controls obey the general non-shrink theorem. Every 1->2 comparison loses exactly the complete-cover endpoint, including the wider cases. Example with four leaves: [1,6,10] -> [1,4,10] when source1 deletes leaf bit1. Receiver0 stays mask1 and t=3. Its reachable root-gain vertices grow from {1,3} to {1,3,9}. The gain to mask9 becomes permitted because the former partner covering its complement has lost a shared child. This is a genuine source-formula counterexample to a universal quiet-no-change rule. The aggregate finite counts are illustrative checks, not event frequencies in nature.

## 7. Candidate physical-law direction and next gate

A precise mathematical consequence of relational change is the creation or removal of a receiver's possible continuations. This establishes a structured constraint, not a spontaneous physical coupling. One should distinguish (1) the graph of permitted operations, (2) actual receiver-accessible knowledge of a changed relationship or constraint, and (3) an actual native response or selected event.

Next: locate an inherited operation that retains or operationally uses the source-event change of completion accessibility on the same provenance object. It must not be credited simply because an external auditor can compare the two graphs, or because an injected callback queries old and new q. Test the authentic matched active/quiet events with an independently justified complete initial receiver interface. A forced nontrivial consequence would suffice; no unique microscopic interaction law is required.

Native bridge NOT_DERIVED. Complete native example false. Original fixed physical quiet and quantum quiet controls remain unresolved. No external AI review, CI, experiment, or merge.
