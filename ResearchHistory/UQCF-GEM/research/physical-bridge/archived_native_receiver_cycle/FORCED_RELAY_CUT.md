# When the activating cut is the only legal pruning

The [remote relay](REMOTE_RELAY_ONSET.md) previously started from a choice between two deletions at one source site. On its original uncut input there is a third legal deletion elsewhere in the tree. An ordinary v16.53 normalization of that input actually takes the quiet deletion first. In a new preparation, the v16.26 pruning relation has a single legal move anywhere in the tree. That move is the activating cut. Passing its actual output to the historical v16.53 normalizer produces one, two or three peer exchanges.

The construction answers which cut occurs **if a pruning step takes place**. The choice to run pruning and then normalize is an explicit composition in the checker. We have not identified a historical caller that initiates those two stages from this state. The normalizer by itself remains quiet on the active preparation when the pruning stage is bypassed.

## The old input

The exhaustive checks find three legal source choices in each of the six reference preparations of the previous experiment.

| Location | Legal withdrawal | Historical trigger | What the direct uncut normalizer does |
|---|---:|---|---|
| J | Cargo label | False | Leaves this incidence at J at edit 1 |
| N2 | 5 | True | Removes 5 only later, from a different state |
| N2 | 9 | False | Takes this exact cut at global edit 1 |

The rank-increasing cut can be identified by its trigger, but the atomic rule admits all three. The measurements above compare complete predecessor states. A later removal of label 5 at N2 does not reproduce the original source event. The second visit to K in each of these six direct trajectories contains no peer exchange.

## Making the first decision intrinsic to pruning

Two changes prepare the comparison. A leaf under T holds the cargo, which requires its ancestor J to retain that cargo. The former leaf N2 acquires two children and still holds {5,9}. Each new child holds a single label. Ancestor closure protects its label at N2, and coverage prevents removal of its sole incidence at the child. All four preparations have the same ordered topology. All initial holdings outside the two children agree for each fixed choice of cargo and traversal.

| Labels at the two new leaves | Entire maximal pruning sequence | Exchanges during K's second visit |
|---|---|---|
| 9, 9 | Remove 5 at N2. The resulting state is terminal under pruning. | One, two or three according to the cargo |
| 5, 5 | Remove 9 at N2, then 9 at N. Both moves are individually forced. | None |
| 5, 9 | Already terminal | None |
| 9, 5 | Already terminal | None |

With cargo 3, switching just one child's singleton from 5 to 9 takes a mixed, terminal source to the 9,9 source. The forced cut raises the cover number of N from two to three. The downstream routine consequently writes label 0 to both K and N, binds that overlap, and sends 3 from the first fork to the second, on to the third and then to the fourth. In the deeper construction, each receiving fork and both its leaves hold only 3 when that handoff completes. For a fixed receiving traversal and cargo, all four arms have the same receiving-cell edit history up to its second visit. Their receiving-cell holdings also agree at the whole-run endpoint.

## Why a pruning endpoint can be derived

Let each label's retained view be ancestor-closed on a finite rooted tree. Legal atomic pruning removes a nonroot leaf from one view while preserving the union of all views. Work on the union tree. For each nonroot leaf of that tree, choose one of its initial holders. For each label take the root and the ancestral paths to exactly the leaves assigned to it. These families are precisely the terminal prunings reachable from the initial family.

To see reachability, preserve the assigned paths and remove all other incidences deepest first within each view. Ancestor closure holds after every deletion. The preserved paths already cover the whole tree. To see completeness, a terminal family must have a unique holder at each union leaf, since either of two holders could otherwise release it. Those owners force all the ancestor paths just described. If any view retained additional nonroot sites, a deepest additional site could be removed without changing the union. The root-only tree has one terminal family.

Consequently a unique terminal family exists exactly when every nonroot leaf of the union has a unique initial holder. Its label views can then be read from the input without supplying an event, its address, or a target from a later run. Uniqueness of the endpoint alone permits multiple orders of deletion. For the preparations above, the checker separately tested every incidence with the original atomic producer at **each** step and found either one legal withdrawal or none.

A separate finite check enumerated all terminal states reachable by single-incidence legal deletions on the historical v16.26 cover domain through five vertices. Across 3,522 starting families, the leaf-assignment formula reproduced all 39,350 terminal choices counted per start. There were 303 starts with a unique terminal family. This census tests the formula for both single and multiple terminal families.

## The executed connection

The checker derives the terminal views from the initial singleton leaves. The original v16.26 factorizer takes the measured initial views and those derived terminal views, generates the atomic receipts, and passes its independent factor verifier. The checker follows each receipt's actual after-state and passes the final one to the historical v16.53 normalizer after measuring the rank profile. An already terminal input passes through directly. The factorizer itself requires an endpoint argument. Derivation of that argument and the call between the two versions are implemented in this experiment.

Across all 24 physical orders of the four receiving sites, three cargos, and both bare and forked receivers, the checker verified 576 complete normalization paths following terminal pruning. All 144 of the 9,9 runs relayed the cargo, with 48 each at lengths one, two and three. All 432 other runs were quiet during that same local visit. Another 144 runs passed the 9,9 input straight to the normalizer. Every bypass remained quiet during that visit. These are deterministic experiments on new inputs. Their receipts are new v16.26 records. The four originally logged campaign receipts have separate provenance.

[Reproduction script](forced_relay_cut.py) · [Compressed evidence, receipts, physical histories and all outcomes](forced_relay_cut_results.json.gz) · [Historical atomic rule and factorizer](https://github.com/proteinfoldingengine/WetLabEngine/blob/e61d5b0e827f7b412824ad46021e2ad6cc6f7875/ResearchHistory/UQCF-GEM/demos/v16.26-consistency-increment-law/engine.py) · [Historical normalizer](https://github.com/proteinfoldingengine/WetLabEngine/blob/7abbb1b85dc71110498c4a2998b8536c70770891/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py)

From the repository root, run with assertions enabled to emit the uncompressed JSON evidence.

```sh
python ResearchHistory/UQCF-GEM/research/physical-bridge/archived_native_receiver_cycle/forced_relay_cut.py ResearchHistory/UQCF-GEM/demos
```
