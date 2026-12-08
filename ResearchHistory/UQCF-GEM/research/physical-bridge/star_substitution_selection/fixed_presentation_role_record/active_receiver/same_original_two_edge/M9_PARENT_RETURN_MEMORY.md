# M9: a receiver uses local memory after its parent support returns

**Scope.** Stock v16.54 `native` and original v16.53 `clear_role` at their pinned blobs. Two prepared complete runs of the original code; both pass the unchanged original independent verifier. Reversal 1, shift 1 is an original generator case; reversal 0, shift 5 is prepared, not in that generator. No search-completeness claim. This is about software local state and no clock-based interpretation is claimed.

Both runs begin with **identical entire nested membership tables** (including root and all leaves). At child 13 (parent row index 4), support is S={0,1,2,3,4} and the two leaves start at {0},{1}. Both paths change this support, then return it to S, at parent frames 37 and 27 respectively. The restored parent row hides distinct local records: {3},{4} versus {2},{4}. Each record then survives six more parent steps while this child is unchanged. The next three edits at this child are equal in both runs: withdraw 2, then 3, then 4. Unrelated rows are not matched at the probe; the source-level argument below, not an equality assumption for those rows, establishes local sufficiency.

| Parent path (reversal,shift) | Probe frame | Leaf union just before withdrawal 2 | Existing operation |
|---|---:|---|---|
| (0,5) | 43 | {3,4} | No leaf write |
| (1,1) | 33 | {2,4} | Original clearance rewrites leaf 14 from 2 to 0 (nested 61→63), before the withdrawal completes at nested 64 |

### Exact local result and limits
For an already specified valid M9 withdrawal of x, let S be the current child support and U the union of its leaves. The original guard invokes clearance exactly if x belongs to U. If invoked, it takes min(S minus U), and the inherited clearance replaces x by that spare in **exactly** the leaves holding x. In this witness, x=2 and min(S minus U)=0 in *both* arms, so the contrast is not spare selection: it is whether the local operation executes at all. The probe decision factors through whether 2 belongs to U; neither the observer nor the system needs a leaf name to distinguish the write/no-write decision. External rows, recorded diagnostics, and stored histories are not read by this local guard when the edit is fixed. This is a one-bit distinction for this decision, not a claim that no other information distinguishes the histories. At the next matched local withdrawal (3), the local records agree again; after withdrawal 4 they also agree with their initial leaf records, but the child support then equals {0,1}, not S.

The bit survives a reset of one **coarse parent support**, not a reset of all memberships. With the entire child-and-leaf state and edit fixed, the rule cannot discriminate earlier histories; it is a function of those local inputs. The two parent runs still have different supplied plans, and the common withdrawal is not launched autonomously by the bit. The proof does not derive original P1/quantum source provenance, a native source-to-receiver handoff, spacetime or gravity. It distinguishes a memory that is actually used in an inherited operation from a trace recoverable only by an outside reader.

Replay: `python3 -B m9_parent_return_memory.py <repository>/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity`.
