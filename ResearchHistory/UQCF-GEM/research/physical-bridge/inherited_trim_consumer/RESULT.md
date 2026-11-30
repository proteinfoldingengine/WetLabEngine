# A stock contraction enables first acquisition of its own label at a descendant

**Original v16.52 case 813.** In one uninterrupted normalization the worker removes label 2 at vertex 5. Five primitive edits later, its original replacement helper tests the vacancy of that same label in subtree 5. The guard passes and the helper copies 2 to the current support of donor 1 there. Leaf 7 acquires 2 for the first time in the entire run and retains it at outer return. Restoring just the removed membership at the guard blocks the unchanged helper before it writes. The outer invocation, incoming state, role assignment and traversal are supplied.

## The witnessed dependency

Case numbers and frame indices are zero-based. Case 813 has tree G, ranks (2,1,2,2), four labels, reversal and inflated preparation. The complete stock path matches the original certificate, and the independent verifier returns peaks [1,1,1].

| Frame | Observation |
| ---: | --- |
| 15 → 16 | The normalizer finishes processing child 5 and trims surplus label 2 there. Its mask changes from 3617 to 3585, exactly the removal of bit 5. Sites 6,7,8 do not hold 2. Site 5 is therefore a leaf of its label support. |
| 16 through 21 | No site in the receiver subtree holds 2. Other operations can change that label elsewhere. |
| 21 | The original worker enters the replacement on child 5 with donor 1 and incoming label 2. Donor 1 occupies sites 5 and 7 inside this subtree. |
| 22 through 25 | The helper adds 2 at sites 5 and 7, then removes 1 at 7 and 5. The first ever occurrence of 2 at site 7 is frame 23. |
| 41 | At full outer return, site 7 still holds 2. It kept that membership continuously from its first acquisition. |

**Controlled dependency.** At the actual read the indexed input is [383,161,5633,2561]. Restoring bit 5 of label 2 gives [383,161,5665,2561]. With the same child, donor and destination-label arguments the literal helper raises “role destination occupied” and emits zero edits. Adding a parent-supported bit at site 1 instead preserves the entire projected helper trajectory. The restoration test intervenes at the read; it does not assert that suppressing the earlier trim would leave all intervening stock decisions unchanged. The actual deletion and actual acquisition occur without a restart or added observer. The trace instrumentation records calls and never changes their arguments. [Witness and controls](case813.json)

**What carries the distinction.** For child region V and label y the guard asks whether its live support intersects V. Immediately before the deletion that intersection is the singleton {5}. It is empty after deletion and stays empty until the helper reads it. The tested label is the same label that was contracted. The destination leaves come from the live donor footprint. This establishes a causal enabling condition for an already scheduled transfer, including a receiver-owned membership absent at entry. The mechanism does not pass a unique receipt naming the earlier event; another history giving the same vacancy would pass the same guard.

## Scope across the archive and changes of presentation

All 7,236 cases matched the original stored paths. We instrumented top-level post-recursion surplus trims and the original same-child replacement calls, excluding the distinct within-helper contractions in the case-266 result. Of 11,979 trims, the matching procedure found 96 qualifying calls in 85 cases across all five carriers. Each produced a strict-descendant write and rejected the one-bit guard intervention. In 91 calls a written descendant held the label at outer return, in 87 at least one retained it continuously from helper completion, and in seven a descendant received it for the first time and retained it. These are counts of calls in a fixed archive. The first match, case 37, restores earlier holdings at three leaves; case 813 is the first acquisition witness. [Archive census](result.json) · [Acquisition and restoration counts](controls.json)

With case 813's physical initial table fixed, all 864 combinations of root order, receiving-leaf order and palette order passed the path verifier. In 192 the worker trimmed label 2 at physical site 5. Only **two** reproduced the entire specified 1-to-2, first-acquisition-at-7 and retention sequence. Both had the original root order. The other two branches' internal orders were fixed. For case 37, 18 of 72 presentations had the trim-and-return for label 0 and 18 for label 1. The positive result depends on presentation. The first execution of the case-813 order-test harness incorrectly reused the unpermuted rank vector in its second, instrumented replay. The path-equality assertion rejected it. Both replays now use the same physically permuted ranks and all 864 checks completed. [Order controls](case813.json)

## Why the pre-anchor route fails here

**Claim.** In one invocation of this pinned normalizer on a prefix-closed initial state, each ternary rank-two anchor reads the same physical label memberships on its immediate children as those vertices held at outer entry. Label priority and branch order may still change the selected anchor.

**Proof.** An invocation reads its own anchor before editing. On the path from the outer root to a recursive invocation, a rank-one ancestor can expand its immediate children before recursion, including the incoming subtree root. It cannot thereby edit that subtree root's children or any deeper descendant. Earlier sibling calls and trims operate on disjoint subtrees. Ancestor transport and the trim of the incoming child take place only after that child returns. Thus no earlier edit in the outer call touches the child sites scanned by this anchor. Recursive projection keeps the labels present at the incoming subtree root and renumbers them. Prefix closure ensures every label present at any of the scanned descendants is included. Translating the local names back therefore preserves exactly the original membership sets. This argument concerns the values read, not the precedence in which they are scanned. It excludes the initializer and a separate invocation.

Across 9,468 rank-two anchor entries, including 7,056 nested entries, the observer compared all 28,404 child membership sets against the physical outer input. All agreed; 260 invocations had nonascending local-to-physical label maps. Thus searching this invocation tree for an earlier stock deletion that changes the *membership read by the anchor* cannot close the #206 gap. The later vacancy consumer above does read a real contraction in its footprint. The two consumers are distinct. [Instrumented replay](audit.py)

## Reproduction and adjudication

From this directory in the PR checkout:

```sh
set -e
python3 -B audit.py > /tmp/trim-audit.json
cmp result.json /tmp/trim-audit.json
python3 -B controls.py > /tmp/trim-controls.json
cmp controls.json /tmp/trim-controls.json
python3 -B case813.py > /tmp/trim-813.json
cmp case813.json /tmp/trim-813.json
```

The archive SHA-256 is 374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9. Tests use the inherited producer, verifier and coverage module. All three outputs reproduced byte-for-byte in fresh processes. The structural anchor claim rests on the source argument; the call counts and presentation counts are bounded computations. This unnumbered draft does not derive the original invocation, a presentation-independent donor/destination, or physical access.
