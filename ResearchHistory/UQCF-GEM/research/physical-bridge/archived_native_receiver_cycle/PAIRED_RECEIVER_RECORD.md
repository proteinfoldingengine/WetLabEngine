# Two source exchanges write one distinguishable pair into a receiver

In a new preparation of the archived v16.53 normalizer, two branches each hold two candidate labels. A third branch starts with none of the four. Two independent changes to enclosing singleton holdings determine which label from each source travels directly to that third branch. The receiving branch and its entire initial subtree agree across all four preparations. All sibling orders give it the same two selected labels together in one of its own binary forks at completion of the central call. The specific binary fork can change with traversal. Its stored holdings identify it relative to the receiver's prior. One invocation of the archived producer performs all the exchanges and writes.

## The four records

Call the sources S and L and the receiving branch W. These names are for comparing physical sites. The three branches have identical tree shapes. Each has three binary forks. S holds {4,7} and L holds {5,9}. Every binary fork at either source has one of its two labels in each leaf. W initially holds {0,1,2,3,6,8}. Its three forks hold {0,1}, {2,3} and {6,8}, likewise with one label per leaf. The central parent K has the ten labels 0 through 9.

Here is the case in which S and L are both visited before W. Either order of S and L gives the same table. The rightmost column describes one fork inside W at central completion.

| First singleton | Second singleton | Holding at W's root | Pair in W with neither member in W's original holding |
|---:|---:|---|---|
| 4 | 5 | {4,5,6,7,8,9} | {4,5} |
| 4 | 9 | {4,5,6,7,8,9} | {4,9} |
| 7 | 5 | {4,5,6,7,8,9} | {7,5} |
| 7 | 9 | {4,5,6,7,8,9} | {7,9} |

W's root has the same six labels under all four interventions in this comparison. Inspecting its three child holdings and comparing them to W's own initial holding recovers both selections. The two labels are also stored singly in the two leaves of the identified fork. The decoder uses label equality and membership, so a common renaming preserves its result. It needs no sender log, sibling index, global clock or transfer trace. The comparison with the prior is an analytical readout. The program's actual later edits are described below.

## Why both labels have to come from peers

At K the three child supports are disjoint. The ranks within those children give minimum widths 6, 2 and 2. Every admissible state with that rank profile must therefore occupy at least ten distinct labels at the child roots. Exactly ten are available. All are occupied once among the three branches at the start of central transport. Every completed role swap preserves that partition. The original disjoint worker consequently finds every required role in an existing slot. Its fallback for a missing role is unreachable at this level. Temporary duplication or absence can occur between the individual edits that implement a swap.

This is a restriction of the original algorithm and the measured profile. Dropping a selected label from its source while keeping it absent everywhere else would leave at most nine occupied labels. Substituting the other label of that source reduces an internal rank. Substituting a label held by W makes the source and W overlap and reduces K's rank. The independent verifier checks both substitutions at both sources. Fixing the two source holdings identifies the original holder of each selected label.

## Why W is the first peer and how its leaves record the pair

Write x for the selection in {4,7}, z for the selection in {5,9}, and x′ and z′ for the other members of those pairs. At central entry the effective order of roles is

$$
(0,1,2,3,x,z,6,x',8,z').
$$

In slot coordinates the prepared holdings always reduce to W = (0,1,2,3,6,8), S = (4,7), L = (5,9). These are positions in the effective order. They do not depend on which physical labels are x and z. The archived sorter places each role in its owned slot, using a third slot for a swap within one branch. Six possible orders of these three initial blocks exhaust the first-peer calculation. The checker independently sorts the ten slots and compares each selected role's entire sequence of physical exchanges with the two original replacements in each actual cross-branch swap. In all six rows the first exchange carrying x goes from S to W and the first carrying z goes from L to W. Some later swaps temporarily move a role again.

The entries below are the source and destination of every swap carrying each selected label in the six slot calculations. They also show which later detours can occur.

| Central visit order | Route of x | Route of z |
|---|---|---|
| W S L | S → W | L → W |
| W L S | S → W | L → W |
| S W L | S → W → S → W | L → W |
| S L W | S → W | L → W → S → W |
| L W S | S → W | L → W → L → W → S → W |
| L S W | S → W → L → W | L → W → L → W → L → W |

W has six consecutive slots. Its possible starting offsets are 0, 2 and 4, since both peers have width two. Positions 4 and 5 therefore always fall inside W. Its three binary forks each get two consecutive slots. Their boundaries are even, so positions 4 and 5 land together in exactly one fork. Each of the other global slot pairs contains at least one member of W's initial holding. This proves uniqueness of the receiver-local readout for every central sibling order and for independent permutations of all forks and leaves. The current incidence determines a receiving branch before any traversal is specified in this family. No per-exchange destination or leaf address is an argument to the program.

## Where the priorities come from

Ten enclosing ternary parents implement the effective order above. Each has a nested subtree, a singleton that shares one label with that subtree, and a spectator with a fresh disjoint label. The original rank-two routine promotes the unique shared label within its nested child. From innermost parent to outermost the markers are (0,1,2,3,x,z,6,4,7,8). Successive promotions give the displayed order for any global palette order and any traversal of those enclosing siblings. Each candidate source label has an actual incidence inside K. The selectors control priority.

Only the two singleton holdings x and z change between the four full preparations. The code checks this directly on the original input masks. The central tree, source and receiver priors, all local ranks and the normalizer stay fixed. The hierarchy of overlaps is a designed input. Generating this hierarchy, the source alternatives, or the outermost invocation from prior information remains open.

## Subsequent use, persistence and controls

In the eight complete runs with W last, the first four changes at W's root after the central return are acquisition of 0, loss of x, acquisition of 10 and loss of z. The original operations remove x and z from the very fork and the respective leaves where they were stored. They proceed inside the same outer call. The stock routine handles those labels separately. Each group of four full runs with a common presentation eventually converges to an identical entire canonical state. The intermediate subfork record is the point at which all four histories are distinguishable.

A smaller preparation explains why it matters to check provenance. Its central palette has eight labels for only six required roles. In 2,304 matched-order active runs the width-four peer received both selected labels first. In 72 controls we removed one or both selected labels from the relevant source subtrees, leaving the central palette, receiver prior and measured ranks fixed. In all 72 controls the original worker recreated the missing role at W and reached the same complete central endpoint as the paired positive run. In 32 cases every individual edit inside W also agreed after removing steps spent elsewhere. In a separate changed-priority control the ultimate destination stayed W while the first exchange went to the other narrow branch. The ten-label construction above closes the missing-role route by capacity. Its direct first exchanges are verified separately.

## Replay and scope

| Check | Runs | Result |
|---|---:|---|
| Ten-label central calls | 1,152 | Every selected label first crossed to W. All four pair records decoded. Each physical subfork served as the record location 384 times. |
| Ten-label full enclosing calls | 24 | All four interventions at each of six central traversals. Every predicted central path matched the enclosing path frame for frame. The four complete endpoints agreed within each presentation. |
| Six-label intermediate control with widths 4,1,1 | 576 central and 12 full | Both possible assignments of the two singleton source roles gave direct first deliveries to W. |
| Eight-label preliminary family | 2,304 central and 96 full | Both selected roles first reached W in the prepared positive cases. The 72 source-removal controls are additional runs. |

The 1,152 central calls cross four payload choices, six central orders, and all 48 traversals of W. Source-subtree traversals also vary in the panel. The argument from disjoint slot ownership covers their independent permutations. Each trajectory passes the version's independent full-path verifier. The program, independent verifier and supporting files are pinned by Git blob identity. These are new prepared inputs to an archived operation. The serialized historical campaign event receipt, a persistent receiver log of that receipt, and a mechanism generating the starting tree are separate open questions. No fractal scaling or physical curvature is measured here.

[Main checker](paired_receiver_record.py) · [Main evidence](paired_receiver_record_results.json.gz) · [Control checker](two_source_delivery.py) · [Control evidence](two_source_delivery_results.json.gz) · [Prior width result](WIDTH_SELECTED_DESTINATION.md) · [Original producer](https://github.com/proteinfoldingengine/WetLabEngine/blob/7abbb1b85dc71110498c4a2998b8536c70770891/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py)

Run from the repository root with Python assertions enabled. Each command emits the uncompressed JSON evidence.

```sh
python ResearchHistory/UQCF-GEM/research/physical-bridge/archived_native_receiver_cycle/paired_receiver_record.py ResearchHistory/UQCF-GEM/demos
python ResearchHistory/UQCF-GEM/research/physical-bridge/archived_native_receiver_cycle/two_source_delivery.py ResearchHistory/UQCF-GEM/demos
```
