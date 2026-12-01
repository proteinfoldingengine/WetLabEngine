# A presentation-independent first contraction in the original star worker

The v16.43 star normalizer can execute an initially held, physically named deletion as its **first edit**, for every order of both the leaves and the labels. Its first-deletion choices across presentations are exactly the nonempty one-bit leaf deletions preserving the measured cover rank. In the singleton-choice cases the operation identity and occurrence as the first edit follow from the input, conditional only on this worker being invoked in its star domain with the live rank. No transition target or separate donor index is passed to the worker. Its later normalization still uses ordered coordinates.

## Why the first choices coincide with the mathematical menu

The root carries the fixed palette. A row is a nonempty leaf holding. Let q be the smallest number of labels meeting all rows, as measured in the original graph builder. The worker chooses a minimum cover H in palette order. At each leaf it keeps the first member of H held there and drops the other members of the row, one by one. Any such deletion is exact: the same H still covers all rows and deleting an incidence cannot decrease the rank. Singleton inputs have no possible nonempty deletion. Any first change on such an input has to be an addition.

Conversely take a deletion of x at leaf i that leaves the row nonempty and preserves q. Some post-cut minimum cover meets row i at a remaining label y. It is also a minimum cover before the deletion. Place leaf i first and put y first and x second in the palette. At least one minimum cover contains y, hence the lexicographically first minimum cover contains y. The routine keeps y at i, then x is the first discarded label. This proves equality of the two first-deletion menus without assuming that the routine visits every admissible path.

**When a single operand is unavoidable across all presentations.** There must be exactly one nonsingleton row. Otherwise each nonsingleton can be put first and trimmed. A row of size at least three admits at least two exact deletions by retaining a single member of a fixed minimum cover. For the remaining case let the sole pair be {a,b} and S the labels at the other, singleton leaves. If exactly one pair member lies in S, removing the other preserves rank |S|, while removing the member in S raises rank to |S|+1. If both are in S, either deletion preserves the rank. If neither is in S, either deletion preserves rank |S|+1. Thus a named first cut is independent of all priorities exactly when the pair has one member in S. The proof concerns finite nonempty star rows in the native trim; the computational campaign below fixes four leaves and three labels.

## Original record and exhaustive check

We read the archived v16.43 campaign certificate and reproduced its entire four-leaf/three-label entry, including its graph, state IDs and all 2,401 stored paths. The original independent verifier accepted that complete slice. Each of the 24 leaf orders and six palette orders corresponds to an indexed state in the archive. We decoded first edits and compared quiet-arm suffixes under that address mapping. Presentations that map to the same indexed input reuse the same verified computation. We separately tested every legal exact deletion with the explicit ordering constructed in the proof.

| Quantity | Result |
|---|---:|
| Physical input tables / input-presentation pairs | 2,401 / 345,744 |
| Exact input/deletion pairs realized by the construction | 9,696 |
| Tables with one fixed first deletion | 168 |
| Of those, live rank one / two | 24 / 144 |
| Presentations of the 168 forced tables | 24,192 |
| Exact equality of all edits after the cut to a quiet-arm run | 24,192 / 24,192 |
| Quiet-arm runs producing zero edits | 1,584 |

The count 168 also follows directly: choose the pair leaf in four ways, its retained and discarded labels in 3×2 ways, then assign the three singleton leaves either the retained or third label with at least one copy of the retained label (seven choices).

The quiet arm starts from the same physical input minus only the forced incidence, using the same sibling order, palette, worker and live rank. In both arms the minimum cover is S and every singleton leaf stays unchanged during the trim. The active arm takes one extra initial cut; from that boundary the held sets and H agree exactly. Consequently all subsequent physical edits agree. In 11,520 active presentations the cut incidence is added back later; it is present at return in 8,064. Equal final membership of a label does not restore evidence of uninterrupted original custody.

**One source-bound native certificate.** In indexed physical order take the four rows ({0},{1},{0},{0,2}). The original verifier's canonical endpoint here is ({0},{1},{0},{0}). The actual archived path is state 1785 → 1777. The quiet path is just state 1777. The archived certificate binds the path to its initial state and measured rank; the stock verifier rejects the quiet path if assigned to state 1785. But it accepts 1785 → 1789 → 1785 → 1777 for the same start, endpoint and zero excursion. State 1789 temporarily adds 2 at the third leaf. Thus the saved record distinguishes what actually ran. The verifier enforces an admissible path and does not require the factual cut to occur first. This is an original campaign record consumed by a verifier. No new local receiver field was observed.

## Two inherited operations on the same physical input

For physical Q leaves numbered 2–5 in the ten-site notation, reuse ({0},{0},{2},{1,2}). Its live rank is two, and singletons force the cover {0,2}. The v16.43 operator removes **1 at site 5** first in every presentation. On the same local star with the same live rank and the same ordering, v16.53 expands its four rows before contracting. In fact, for all 24,192 forced v16.43 input-presentation pairs, the v16.53 worker's first physical edit is an addition. Both sets of complete local paths were checked with their original verifiers under their respective canonical endpoints and allowed excursions. No common endpoint or common excursion bound is asserted for the two algorithms.

We also ran the original v16.53 ten-site Q-first caller on this focal input under all 144 presentations, keeping the outer and ternary ranks at two and using Q's measured rank two. Each run began with an addition and passed the original path verifier at peak one. The earlier #221 cut removing **2 at site 5** happened inside a running Q call whose target rank was **three**. That is a different rank condition. The v16.43 star routine has no ternary anchor; the tested outer v16.53 caller invokes its own four-child operation.

**Genesis Pin status.** The first physical contraction within a specified original operation can now be derived independently of both presentation orders and verified against an archived path. The extra source incidence determines whether that first contraction occurs. After the trim, the active and quiet workers have identical continuations. Deriving why the structure invokes that operation, and carrying the difference into a subsequent native receiver that acts on it, remain open.

Run `python3 -B star_entry.py` in this directory and compare the output with `star_entry.json`. The original campaign ZIP SHA-256 was `b08a46a74f104eaa85bf09895ea0d9d304f60f250b624135e34069ed4db6d288`. The compressed certificate SHA-256 was `f2de35e7f7fea13621c332cae71dbdc69da63cf8dd806827601fa90b07145a25`. The menu equality and re-acquisition counts were registered as a supplement after the initial uniqueness sweep.

[First-edit registration](https://github.com/proteinfoldingengine/WetLabEngine/pull/221#issuecomment-7325850013) · [Menu-equality registration](https://github.com/proteinfoldingengine/WetLabEngine/pull/221#issuecomment-7325930802) · [Pinned original v16.43 code and evidence](https://github.com/proteinfoldingengine/WetLabEngine/tree/7d636fa91ce261e65928889a42208ae3e5b277cc/ResearchHistory/UQCF-GEM/demos/v16.43-star-fiber-classification) · [Prior star-worker contrast](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7306854688) · [Earlier source-quiet control](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7325629024).
