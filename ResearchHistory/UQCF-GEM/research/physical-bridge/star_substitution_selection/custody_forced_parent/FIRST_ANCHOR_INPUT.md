# The first original ternary choice can be read directly from the entry table

In a v16.52 invocation that reaches its first ternary rank-two read, the three physical child rows **at outer entry**, their order, and the supplied outer palette order determine its physical pair and role. Earlier edits in that invocation cannot change this choice. This is stronger than determinism of the entire input: one may change earlier siblings, the prefix of actual edits, and the time of the read. The earlier example in case 4599 therefore cannot send its positive packet into this anchor's choice. A subsequent ternary read has a different dependency, demonstrated in the [nested experiment](NESTED_REPETITION.md).

## Source argument

Fix the tree and target, with an admitted nested holding table, pure integer masks, and ordinary execution of the pinned [v16.52 producer](../../../../demos/v16.52-recursive-ternary-composition/producer.py). Let v be the root of the first reached ternary rank-two call. For children a,b,c in their physical presentation, inspect their three entry holding sets. Choose the first pair with a nonempty intersection, then the earliest outer palette role in that intersection. These are exactly the physical values selected at producer lines 94–98. The claim is conditional on reaching that read. It gives neither a liveness guarantee for failing runs nor invariance to changing the supplied presentation.

1. On the active ancestor chain there is no earlier ternary rank-two node. Every proper ancestor has target one or full child arity. At target one, lines 99–103 fill the immediate child roots with all available roles. At full arity the child role list is filtered by its root's existing holdings. Neither operation changes the inherited relative order. Recursive renumbering at line 111 encodes this ordered list by consecutive local integers.
2. A previous sibling's normalization, path replay and final root trim touch only that sibling's subtree (lines 105–124). Ancestor-level transport runs only after all child calls finish. Along the active chain, ancestor expansion can add a previously absent incidence at v, but cannot edit a proper descendant of v before this invocation enters v. All three child rows are therefore unchanged. Their roles survive every ancestor filter by nesting.
3. The full raw input can also be predicted. Starting with the outer palette, filter it at each full-arity ancestor to roles in the original row of the child on the descent. At a rank-one ancestor keep the list. In the raw subtree masks every surviving role holds the local root and all proper descendant bits are the original entry bits. Consequently the stock first-overlap scan is exactly the entry-table calculation above. Earlier P1 packets move upward only; a transfer in a different subtree cannot deliver original mass inside v through this invocation.

This result concerns a single initial call. A change before that call can alter a child row. A nested ternary below an earlier anchor can inherit a reordered role list. Both boundaries admit constructive controls.

## Original archive and live interventions

A passive line trace captures the stock decision just after selection, reconstructs physical roles through the enclosing frames, and compares it to the independent entry calculation. The two archived paths match their complete certificates and the separate verifier checks the full trajectories.

| Archive case | Earlier edits | Earlier losses | Physical pair | Physical role |
|---|---:|---:|---|---:|
| 4599 | 23 | 12 | 10, 11 | 1 |
| 4521 | 31 | 22 | 14, 15 | 0 |

The controlled tree has root children D and V. D has two tips and is processed first. V has child rows a={x,y}, b={x,z}, c={y}. The outer and D targets are one and V's target is two. The pipeline starts with one identified original per role per site on a full common carrier and uses legal preparatory losses and zero gains. All controls have the same target profile at outer entry. At the read, x and y are compared separately using the inherited positive gluing operation on the four-site V subtree; this readout is part of the audit. The active worker has membership inputs.

| Preparation | Physical overlap chosen | Occupancy of original units on both chosen legs | First write at a |
|---|---|---|---|
| Baseline | x on a,b | Both present | Remove y, deliver a's original y to V |
| Drain and restore x on a,b | x on a,b | Both empty, while y on a,c has both originals | Same y loss, same positive delivery |
| Drain and restore y on a,c | x on a,b | Both present, while y on a,c has neither original | Same y loss, deliver zero |
| Remove only x at b from baseline | y on a,c | Both present | Remove x, deliver a's original x to V |

The complete membership paths in the first three rows are identical. The baseline x,y margins glue at the read. In each drained preparation they fail to glue; the next edit restores compatibility in both, with different packets. The original program already selected x and then trimmed the other role at a. The failure itself never enters that decision. A separate exterior control changes the earlier original-carrying losses and moves the read from frame 9 to frame 10, with the same local masks and anchor. All five runs pass the complete path verifier. [Prospective plan](FIRST_ANCHOR_INPUT_PLAN.md) · [Check](first_anchor_input.py) · [Exact read operands and paths](first_anchor_input.json)
