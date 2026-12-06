# The original M5 return reads direction-specific rows that pairs and the exact guard cannot see

**Scope:** two original registered 9-label cyclic balance cases and controlled challenges at the boundary *after* their single original relocation. Two honest runs pass the full original verifier. The counterfactual injections are experiments on the unchanged return path, not alternate valid histories or physical measurements.

Compare the original generator cases with ordered widths `[4,2,3]` and `[2,3,4]`. For comparison use common physical labels A={0,1,2}, B={3,4,5}, C={6,7,8} for the attained groups. In the first encoding, ordered groups are ABC and the stock label indices 0…8 denote physical labels [3,0,1,2,4,5,6,7,8]. In the second encoding the ordered groups are BAC, and stock labels denote [4,5,0,1,2,3,6,7,8]. These explicit correspondences are analytical controls; stock does not read them or carry an external label identity.

| Original input | Ordered cycle | B labels before | Unique stock transfer | Newly generated physical triple read during return |
|---|---|---|---|---|
| [4,2,3] | A→B→C→A | {4,5} | A→B, label 3 | {3,4,6} |
| [2,3,4] | B→A→C→B | {4,5} | C→B, label 3 | {0,3,4} |

The gap-two rule admits exactly one relocation in each input. After it every group has size 3, with the same indexed physical group memberships in both arms. The matching covers are rank 6. The distinct unordered core triples have identical pair co-incidence counts: two labels in one group appear together in four triples, and a cross-group pair appears together in two. Reversing the cycle therefore changes 27 triples on each side but changes no pair counts or exact rank. The receiver starts with the same **group membership**, not necessarily the same incident triples or the same complete history. The cycle, initial group descriptions and presentation are supplied.

## Locate the read that really executes

In each observed original execution, the witness triple is absent from the initial table (its three physical members are initially in three different groups) and appears in a slot genuinely written by the relocation. The original while-loop stops; there is no extra command. The unchanged canonical suffix renames the live rows, forms the list of expected canonical triples and searches the live table for their representatives. Passive instrumentation checks the witness after the exact renaming map, and confirms that the actual representative set includes its unique row at index 4 in both runs. The instrumented honest output is exactly equal to the original uninstrumented result. The two ordered returned tables are literally identical in the stock canonical coordinates; the full logs and the physically indexed intermediate tables need not agree. No claim is made that a history-aware observer cannot invert a mapping it already knows.

## Two interventions at the same stock boundary

- **Only change storage.** Swap the newly generated witness with another existing triple after relocation, leaving groups, contents as a multiset, pair counts and rank fixed. The existing suffix takes the witness from index 0 rather than 4 and returns the same ordered canonical table. The code requires the value, not its prior slot.
- **Only reverse the live core relative to the current group metadata.** Replace the raw cyclic core with its reversed core on exactly the same three groups, keeping common rows and palette pads at their existing indices. Match all pair co-incidences, number of rows, group sizes and rank 6. Leave the honest program's group description and remaining suffix untouched. Each original suffix reaches its representative search and stops at the exact-row lookup with a missing row, before it can return the table. This is a controlled, metadata-mismatched boundary injection, not a claim that a correctly configured reversed cycle is inadmissible: the other honest arm already shows the opposite orientation can generate and complete.

**Meaning.** A direction-specific triple that did not exist before a source arrives is both generated and used by an already executing original continuation. The continuation directly distinguishes changes hidden from both pair counts and exact covering rank, even though the ordinary returned table can erase the difference. This earns actual higher-order content use under a supplied cycle; it does not derive the orientation selector, a physically receiver-local read (the scan is global), P1 original custody, or autonomous initiation.
