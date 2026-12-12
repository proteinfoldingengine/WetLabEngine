# Relational precedence: disjunctive ordering under inherited compatibility

**Status:** exploratory exact mathematical result and executed finite audit. Native physical bridge NOT_DERIVED. No Gemini, independent review, CI or physical experiment. Continues PR #304 and the approved relational-information-transfer direction.

## 1. Question and explicit contract

Does a relational restriction do more than shrink a receiver's available moves? It can constrain the relative order of a *specified set of proposed operations*, even when no receiver has a preferred role. This result concerns admissible orderings, not selection, activation or a physical clock.

Pinned archive 0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8:
- [v16.26 engine.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.26-consistency-increment-law/engine.py), blob c10ac57f988a439144e21898bd2b33ece0838a9b: nonroot source-leaf deletion, preserved union and ancestor closure.
- [v16.34 producer.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.34-fiber-component-invariant/producer.py), blob 2de7a5016f93ca8b664921e1a7f44486396e18a5: q is the vector of minimum parent-local cover numbers; adj requires a one-incidence edit and exact equality of q.
- v16.28 diamond-attribution-closure/producer.py, blob 36c894db328c0865007df3ca273ddb059475fe4a, and v16.30 interaction-component-closure/producer.py, blob 6eb31eeb51386e7c92c64cd8ad48372eadcfa61d, analyze supplied deletion-event sets, precedence ideals and mixed responses. The present mixed deletion/gain test is not claimed to be an existing caller of either program.

The present **mixed admission contract is an explicitly declared diagnostic composition** of these inherited rules: one proposed source loss L must pass the bare v16.26 deletion guard; each proposed nonsource root-child gain must pass the exact *current* q guard of v16.34. Gains affect only the root coordinate of q. The carrier, source event and subset of gains in the episode are supplied, rather than derived. No claim is made that the archive already invokes this mixed episode. The chosen gain set is not a new physical selector.

## 2. Exact ordering theorem

Let K be all root children and suppose the original admitted loss L takes root cover from 1 to 2 when executed alone. Thus the source is initially the only complete-cover view. Let G be any finite set of distinct proposed additions of missing root-child incidences to nonsource views. For each nonsource receiver j whose planned gains would complete its root-child cover, write D_j for the set of all its initially missing child incidences, which is contained in G. Let J be the set of these candidate completions.

If J is empty, every permutation of L and G is legal under the declared mixed contract.

If J is nonempty, a permutation is legal **if and only if**

\[
\bigvee_{j\in J}\;\bigwedge_{g\in D_j}(g\prec L).
\]

Here precedes means only operation order within the proposed episode. No physical time coordinate or metric is introduced.

**Proof.** Until L, the source retains the full cover; adding root-child incidences preserves the complete q vector. The loss remains admitted independently of previous nonsource gains because its source holdings are unchanged and the full union can only be more redundantly covered. Immediately after L, the root cover is 1 if a nonsource receiver has completed K, and otherwise 2: it cannot exceed the cover 2 of the raw post-loss state. If a receiver completed before L, subsequent gains all preserve q at root cover 1. If none completed before L, all proper nonsource gains keep the root cover 2, but the first gain that would complete any receiver would lower it to 1 and fail the exact-q guard. Hence completion in the supplied plan requires at least one completed receiver before L. If no completion is planned, every subsequent gain is proper and legal. Other parent coordinates cannot change in this construction. This proves both directions.

For two eligible receivers, sizes d1 and d2 of their missing sets, and n total distinct operations including L, the exact count of legal permutations is

\[
N=n!\left(\frac{1}{d_1+1}+\frac{1}{d_2+1}-\frac{1}{d_1+d_2+1}\right).
\]

For one eligible receiver of deficit d it is n!/(d+1). These counts follow by inclusion-exclusion over the condition that L is last relative to each completed receiver's deficit set. Any other planned gains are unrestricted relative to those conditions. This is a combinatorial count, **not** a probability law over physically occurring orderings.

### Collective ordering is not an ordinary event poset

When two distinct nonsource receivers are scheduled to complete, every pair of individual events can occur in either relative order across valid permutations. Any two gains can be permuted before L. For a particular gain g and L, putting the other receiver's entire deficit before L permits g after L; putting all gains before L permits the reverse. Thus no fixed pairwise precedence holds. Nevertheless L first is forbidden. A poset on the given primitive events with all pairs incomparable would allow every permutation, contradicting this restriction.

The smallest logical witness has two one-gain completions. Actual finite example on the fixed tree, masks [7,7,63], source2 loses child2. Both nonsource receivers are missing child3; let their gains be G0 and G1. The admitted orderings are G0,G1,L; G0,L,G1; G1,G0,L; G1,L,G0. Both orderings beginning L are rejected. The condition is (G0 precedes L) OR (G1 precedes L). It is invariant under swapping these two receiver roles, but is not a universal causal order or an actual event selection.

## 3. Quiet controls and scope

For a no-rise 1->1 source loss all planned gains are permitted in any order, since a full cover remains throughout. For a no-rise 2->2 loss a plan completing a receiver has no legal ordering, since the cover remains 2 until the first prohibited completing gain; if no completion is planned, all orderings are admitted. The 36 raw 2->3 events in the fixed model are explicitly excluded from this audit and theorem's tested event classes.

The genuine fixed six-vertex controls retain their raw transitions:
- active [1,23,47] -- loss at source2 of child2 --> [1,23,43], root cover 1->2.
- quiet [5,23,43] -- loss at source0 of child2 --> [1,23,43], root cover 2->2.

For nominated receiver1 gain of child3 (mask23->31), the active gain is allowed before the proposed loss but forbidden after the raw loss. In the quiet case it is forbidden on either side. The active gain-first sequence instead ends at [1,31,43] and preserves cover 1. **That compensated loss has a different before/after receipt from the original committed active loss.** It cannot be substituted for the fixed active event or called a receiver response to that event. Nothing in this test forces the gain to occur; a bare source loss alone is legal. Indeed the original active loss followed by no gain remains a valid possibility under the tested contract.

This also does not provide an initially blind receiver's physical access to the exact-q legality test. The original physical active/quiet response and separate coherent quantum quiet controls remain unresolved.

## 4. Executed finite audit

The script independently reconstructs the inherited full-q and source-deletion formulas for the fixed six-vertex carrier p=(-1,0,0,0,1,1), 20 ancestor-closed masks, all covered ordered triples and admitted root-child deletions. For each event it enumerates all subsets of nonsource missing root-child gains, including the empty set. An independent subset dynamic program counts legal orders by applying the actual reconstructed guards at each intermediate state. Each result is compared with the theorem's combinatorial prediction. Original Python modules were inspected but not executed.

| Class | Source events | Gain-set plans | Candidate permutations | Admitted permutations |
|---|---:|---:|---:|---:|
| Active 1->2 | 2,721 | 19,680 | 178,257 | 94,143 |
| Quiet 1->1 | 6,684 | 18,420 | 47,676 | 47,676 |
| Quiet 2->2 | 2,130 | 11,808 | 59,562 | 5,850 |
| Total tested | 11,535 | 49,908 | 285,495 | 147,669 |

All 49,908 exact plan-count assertions passed. There are 12,123 order-sensitive active plans, of which 9,402 have one planned completion and 2,721 have two. The latter have 44,796 admitted of 84,312 candidate permutations. There are 7,557 active plans for which all orders are legal; every active plan with no gains included is one of these. Of the 2->2 plans, 8,034 are impossible and 3,774 permit every ordering.

The [audit.js](audit.js) contains the exact function actually executed in the publication tool calculation; [result.json](result.json) records its actual output. Run node audit.js. No historical campaign or external acceptance is claimed. The finite counts are counts of proposed episodes, not occurrences or frequencies in nature.

## 5. Physical-law interpretation and next gate

This is a precise, conditional relational ordering law: compatibility can induce a disjunction of event precedences, rather than a fixed pairwise order or predetermined participant. The mathematical structure may inform a pregeometric theory of event relationships, but it is not proof that physical time or causality emerges from these rules.

The prior PR #304 completion-access result states what becomes forbidden after a particular loss. This packet adds the joint admissibility of proposed events and proves a genuinely collective precedence condition. It also sharpens the physical obstruction: one cannot infer compulsory completion merely from the restriction. The unaccompanied original loss is admitted. Even in the successful proposed compound histories the set of gains was specified externally, and the compensated loss receipt differs from the original raw event.

**Next source-bound target:** determine whether an unchanged inherited operation actually produces an event set whose occurrence is internally contingent on this collective relational condition, or produces an accessible record of the condition after the authentic event. In particular seek the original event-owned record, not a constructed plan, and an actual consumer whose response or event distribution differs under the genuine matched controls without a supplied legality oracle. If none is derived, state the missing realization premise; do not equate legality, a disjunctive precedence condition, or schedule counting with an activation law.

Native bridge NOT_DERIVED; complete native example false. No Gemini, independent scientific review, CI, experiment, merge or physical-stage promotion.
