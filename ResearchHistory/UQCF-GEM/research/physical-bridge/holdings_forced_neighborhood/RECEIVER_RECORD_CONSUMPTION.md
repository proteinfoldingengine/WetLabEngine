# A live receiver record changes a second leaf within one archived call

In two stored v16.43 executions, the same four-leaf normalizer first makes opposite withdrawals at D. Three edits into each run, all holdings other than D agree. Its running color-count loop then uses those holdings to generate different local histories at E. E has the same singleton and the same quiet history up to that boundary. Both calls reach the identical complete canonical endpoint.

## The archived pair

Physical traversal order is X, Y, D, E. The root holds the full palette in both. Each row below gives the four leaf holdings. Record indices belong to the four-leaf, four-label entry of the original campaign.

| Record | Start | Live color-loop entry | Compressed holdings at E over the entire call |
|---|---|---|---|
| 24405 | b, d, {b,c}, a | b, c, **b**, a | a → {a,c} → c → {a,c} → a |
| 24261 | d, c, {b,c}, a | b, c, **c**, a | a throughout |

In the first preparation the three singletons require a, b and d, so the unique minimum cover keeps b at D. In the second they require a, c and d, so D keeps c. The worker then renames the noncanonical cover label d. This leaves X=b and Y=c in both runs while preserving the actual retained label at D. E has still never changed. Both root covers equal three. The caller, palette order, traversal, next loop index and target are identical. The earlier chosen cover differs in the call frames, but the remaining color loop reads the current singleton colors, indices and fixed dimensions; it does not consult the earlier cover.

In record 24405 there are two copies of b, so X can change from b to a directly. The state then reads a,c,b,a. The next goal is to change Y from c to b. Y now holds the only c. Removing it outright would lower the cover. The routine must first place c at a later leaf whose existing color is duplicated. D holds the only b. E holds a duplicate a, making E the sole eligible later leaf. The stock routine therefore changes E. In record 24261, X initially has the only b, so the routine first makes a b at Y, whose c is duplicated at D. The next goals are then already met and E stays quiet. E can distinguish the pulse by its own row size during the run, even if it cannot name its labels. A terminal snapshot loses that distinction.

**Control for the causal read.** At the same source-code boundary in each run, set only D to the value from the other run while leaving the caller's other variables, including the previously chosen cover, untouched. Both swaps reproduce the other archived suffix frame for frame; both same-value controls reproduce their original suffixes. Only the suffix is validated after a swap. The diagnostic splice is external. The two unmodified, naturally occurring campaign routes are the primary evidence.

## Where the previous control survives

The two original four-leaf comparisons from the [exact-cover study](EXACT_COVER_CONSUMER.md) never differed only at D at color-loop entry across 1,152 paired presentations. We broadened the screen in the registered four-leaf domain. At paired color-loop stages we required the same D doubleton initially, identical named initial footprints of its two labels, the same exact cover number, agreement at all other current rows, and D still carrying the original opposite first-loss records without intervening edits. Each arm must force its retained D label across all minimum covers. The script includes each index of the prefix-fixing loop and entry into the final cleanup, for q below four. Under those conditions there were 1,694 pair-stage comparisons. Among them 484 had different next edits with both arms active. None had different subsequent holdings sequences at any other individual leaf after repeated local frames were removed. Different interleavings alone do not establish a remotely readable record.

The positive pair was selected in a follow-up search relaxing the matched initial footprints. X and Y both differ initially, and the original footprints of b and c differ. The clean isolation is reached inside the running call. In the 576 joint leaf/palette presentations of that pair, 144 isolated the original D record at loop entry. Four gave both isolation and a different subsequent history at the initially quiet E. These are order-dependent executions, not independent trials or a probability of propagation. Tree, target, invocation and presentation remain supplied. The loop itself selects the second write without an extra call or supplied destination.

[Prospective scope](RECEIVER_RECORD_CONSUMPTION_SCOPE.md) · [Replay](receiver_record_consumption.py) · [Counts and physical states in bit-mask form](receiver_record_consumption_expected.json) · [Stock color loop](../../../demos/v16.43-star-fiber-classification/producer.py). The replay observes the original Python loop boundaries, verifies primitive paths and exact cover, and checks unmodified paths against the pinned campaign certificate. The causal swap and relaxed-footprint witness are exploratory extensions.
