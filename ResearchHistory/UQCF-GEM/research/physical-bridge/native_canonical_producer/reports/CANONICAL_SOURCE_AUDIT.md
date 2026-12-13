# Native constructors of retained relations: static source findings

## Status and answer

This is a **source analysis and hand derivation**, not an executed scientific result. No scientific module was imported, no original producer or verifier was run, and no existing research packet was modified for this analysis. All original source identities refer to `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`.

The strongest new positive is an original **state → profile → canonical target → inherited path** chain in v16.43. Its public producer does not receive a destination endpoint. It enumerates each admitted star state, obtains that state's attained profile, and invokes a normalizer. In the fully packed branch the normalizer constructs the canonical destination itself, then invokes the inherited `graph.proof_path`. That consumer derives a donor from its current state and adopts each membership change before choosing later actions. An authentic strict loss followed by another native gain can be hand-derived inside this original enclosing frame.

The target's origin is explicit numerical indexing. The same normalizer sends every fully packed presentation to one fixed indexed destination. It is therefore not equivariant under view relabeling: a nonidentity presentation of its quiet canonical state is changed. This is consistent with its declared indexed normalization theorem, but it does not establish a presentation-independent physical association or the unchanged six-vertex quiet requirement.

For the fixed six-vertex source event, the most directly relevant original state-profile normalizer is v16.44. A phase-specific source argument excludes the exact nominated active loss from its normalization path on that ordered tree. The generic v16.52/v16.53 ternary normalizer supplies a complementary warning: it can contain the exact quiet loss as an internally generated trimming event, but then continues writing. Neither result is an archive-wide impossibility claim.

## 1. Source boundary and current discussion

`CANONICAL_SOURCE_INVENTORY.json` identifies **64 original paths** with commit, Git blob, SHA-256, and byte count. Fifty-seven are exact copies of the previously frozen v16.42–v16.53 source-screen corpus; all were checked locally against its recorded hashes and blobs. Seven additional primary files were retrieved at the same pin and checked against the pinned GitHub directory blob identities:

| Newly retrieved primary source | Git blob |
|---|---|
| `v16.43-star-fiber-classification/verifier.py` | `80a47f10231a086af161c4999c582fa038d064c7` |
| `v16.43-star-fiber-classification/graph_verifier.py` | `ff8af4ecf743507d0d601daffa9b054441b85fd1` |
| `v16.43-star-fiber-classification/THEOREM.md` | `b9b1c97ab2f6b504868aceab368763eccf5a78f7` |
| `v16.44-two-branch-unit-barrier/THEOREM.md` | `01b2163a613b271ac939d87df6c9be7da7be90b1` |
| `v16.52-recursive-ternary-composition/verifier.py` | `93fb1a7f40e304fc8fd05767a086b912cf4288a6` |
| `v16.52-recursive-ternary-composition/INTERFACE_LEMMA.md` | `7f85ca3e9a7ca727ca2b03766872d0befe97a084` |
| `v16.52-recursive-ternary-composition/coverage.py` | `973244d0eb8a48bcb2464870377139cf4e9870c6` |

The final source-manifest SHA-256 is `76fcb6318c6d60862ffecf9290a35eabb010762332a3e7bb4dcb5e2fa446bbc0`. Original source retrieval and inventory are complete; no additional source fetch is required for the proposed bounded v16.43 replay or the generic v16.52 quiet diagnostic.

The semantic screen follows the twelve producer entrypoints, their original campaign callers, the state/goal constructors and transport routines relevant below, and the original v16.43 verifier chain. The inventory also retains copied wrapper and helper context. Its size is not a claim that every repository client, test, publication script, or historical version was newly audited. In particular, this analysis does not reopen the already blocked four-child `cover.reconfigure` route.

The two new Part 2 entries were read directly from GitHub: [same-goal active/quiet control](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7635562418) and [reciprocal strict-loss decoder](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7635666128). They explicitly describe exploratory additions outside PR287's external verdict. Their reported executions are not reclassified here as newly independently checked results. The present search concerns the earlier producer of the enclosing relation, and accepts a genuinely retained native pending frame without requiring a serialized receipt parameter.

## 2. The v16.43 original caller derives its destination

The original `producer.py` has no endpoint argument in `produce(domain=DOMAIN)` or `normalize(state,m,k,q)`. Its source chain is:

| Original step | Source evidence | What is actually supplied or derived |
|---|---|---|
| Complete admitted graph | `graph_producer.py`, lines 47–64 | Enumerates nonempty nested supports, sorts states, computes each state's profile and profile ID. |
| Original normalization caller | `producer.py`, lines 42–50 | Iterates **every graph state**, obtains q from that state's attained profile, and passes state, m, k, q. |
| Retained minimum cover | `producer.py`, lines 12–16 | Derives an ordered minimum cover H from current holdings, then contracts each leaf to a chosen member. |
| Palette and ordering relation | `producer.py`, lines 17–40 | Selects canonical labels by integer order; in the packed case constructs the destination vector itself. |
| Original donor selection and mutation | `graph_producer.py`, lines 26–45 | Reads the target label, finds its current donor leaf, derives both ancestry chains, writes each step into `state`, then continues consuming that state. |
| Returned result consumption | `producer.py`, lines 45–51; `run_campaign.py`, lines 11–19 | Converts the returned states to graph IDs, writes a certificate, and passes the certificate to the original verifier. |

[Original normalizer and complete caller](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.43-star-fiber-classification/producer.py#L5-L51). [Inherited donor and state consumer](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.43-star-fiber-classification/graph_producer.py#L26-L64). [Original campaign consumption](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.43-star-fiber-classification/run_campaign.py#L7-L20).

The original verifier independently defines the canonical destination at lines 6–9: leaf i uses label i for i<q, and each remaining leaf uses label 0. Lines 33–37 require a normalization for every graph-state identity, bind its q to the graph profile, reconstruct the canonical endpoint, and check the complete path. The graph verifier separately reconstructs admitted states, covers, primitive edges, components, and component-pair identities. [Original normalization verifier](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.43-star-fiber-classification/verifier.py#L6-L37). [Original graph verifier](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.43-star-fiber-classification/graph_verifier.py#L61-L124).

This is a real original producer of a retained relation. There is still an invocation premise: the campaign is iterating its admitted-state corpus. It is not a deployed event listener, and the outer campaign consumes paths as certificates rather than adopting their last state as an external physical system. Within the inherited `proof_path`, however, the current state is genuinely mutated and used in subsequent selections. An internally generated occurrence in that actual frame is eligible evidence; merely reconstructing the same event later with a standalone primitive would not inherit the frame.

## 3. A concrete hand-derived strict-loss continuation

Use the three-leaf star `p=(-1,0,0,0)`, three indexed views, and starting state `[9,3,5]`. Its leaves have singleton holders `(1,2,0)`, so its root covering number is three. This state necessarily belongs to the original complete `(m,k)=(3,3)` corpus. There are `(2^3-1)^3=343` admitted states, including the six fully packed leaf-label bijections. The public `produce(domain=((3,3),))` would retain the complete 343-state graph and all its normalization records; it need not filter to this example.

For this start the contraction and palette-alignment phases make no change. Since m=k=q=3, lines 39–40 generate the canonical target `[3,5,9]` and call the inherited path constructor. Its source gives the following route by direct substitution:

| State | Change arriving here | Root cover |
|---|---|---:|
| `[9,3,5]` | Initial state | 3 |
| `[9,11,5]` | View 1 gains node 3 | 2 |
| `[11,11,5]` | View 0 gains node 1 | 2 |
| `[11,9,5]` | View 1 loses node 1 | 2 |
| `[3,9,5]` | **View 0 loses node 3** | **3** |
| `[3,9,13]` | **View 2 gains node 3** | **2** |
| `[3,13,13]` | View 1 gains node 2 | 2 |
| `[3,13,9]` | View 2 loses node 2 | 2 |
| `[3,5,9]` | View 1 loses node 3 | 3 |

The nominated source event is the complete transition `[11,9,5] → [3,9,5]`, source view 0, child 3, parent 0. Before that deletion the child supports are `{0}`, `{2}`, `{0,1}`. Their unique minimum cover is `{0,2}`. The deletion destroys that cover, leaving three distinct singleton holders. It is therefore a genuine strict 2→3 loss by the accepted minimum-cover criterion, rather than the preceding quiet 2→2 loss in the same swap. Direct original atomic-receipt extraction and independent replay remain prospective.

The complete receiver view 2 is mask 5 on both sides of this loss. The next original operation makes it 13. The parent retained its canonical destination, its loop position, and the current state. At the next leaf the destination label is 1, the current label is 2, and the existing donor search finds node 3. The resulting gain is selected by the original code. No endpoint, callback, donor, or receiver is inserted between the loss and this gain.

This is the packed-transposition phase: the loss restores cover from the temporary value q−1 to q. It is **not** the v16.39 palette-alignment case where a loss raises cover from the retained endpoint value r to r+1. The reciprocal decoder from Part 2 cannot be transferred to this phase merely because both receipts have a true strict-rise flag. The source's own theorem describes the packed swap and its q/q−1 cover sequence. [Packed source theorem](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.43-star-fiber-classification/THEOREM.md#L23-L26).

## 4. Presentation control identifies the source of the relation

Let N denote the original normalization path with fixed integer-label conventions, and let `C=[3,5,9]`. The source gives `N(C)=[C]`: its canonical state is quiet.

Now swap view labels 0 and 1. The relabeled state is `[5,3,9]`. The unchanged source still targets C, and the hand-derived path is:

`[5,3,9] → [5,7,9] → [7,7,9] → [7,5,9] → [3,5,9]`.

Transporting the original identity path instead gives the singleton path `[[5,3,9]]`. Thus `N(πC) ≠ πN(C)`, even at the endpoint. More generally, the six view permutations of C are six distinct packed states, and the unchanged original normalizer sends each to C. Only the identity presentation has a singleton path; the five other presentations require a nonidentity path. This conclusion follows from the endpoint formula and the source's endpoint check, independently of any future numerical run.

This is not a bug in the original theorem: it explicitly describes indexed leaves and indexed labels and proves connection to an indexed canonical representative. It does identify an additional premise for the physical interpretation. The relation is chosen using the inherited numerical ordering, not recovered as a coordinate-free relation from the occurrence. The API has no palette-order argument with which to transport that convention. Introducing such an argument or conjugating the routine would be a new operation unless separately found in original source.

This control must not be substituted for the fixed six-vertex quiet family. It is a presentation audit of the proposed canonical-parent candidate. The earlier coherent quantum family is likewise unchanged.

## 5. The exact six-vertex state-profile route: v16.44

The original v16.44 caller builds each complete two-internal-vertex graph, obtains q from a graph-profile record, and calls `normalize` on each exact component's first state. It derives `desired` from r,s and the side-leaf arrangement; it does not receive a destination endpoint. Unlike v16.43, it selects component representatives rather than every graph state. [Original v16.44 constructor and caller](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.44-two-branch-unit-barrier/producer.py#L7-L48).

Its `a=3,b=2,k=3` domain contains exactly the fixed six-vertex shape. The source uses depth-first numbering. Transporting original vertices by `0→0, 1→1, 2→4, 3→5, 4→2, 5→3` gives:

| Fixed state | Original numbering | v16.44 depth-first numbering |
|---|---|---|
| Active A | `[1,23,47]` | `[1,23,59]` |
| Quiet Q | `[5,23,43]` | `[17,23,43]` |
| Common Z | `[1,23,43]` | `[1,23,43]` |

The nominated event loses original node 2, the **first** side leaf. The active A→Z transition raises both the root cover and the side-leaf cover from one to two. This exact active transition cannot occur in the normalizer on the ordered fixed shape:

1. The first phase normalizes the two side leaves with their actual cover t and three labels. Here m=2 and k=3, so the packed exception m=k=q is impossible. The inherited star normalization preserves side cover throughout. It therefore cannot contain the side-cover rise A→Z.
2. The only later writes to side leaves are at line 33. Its condition can hold here only with r=2, and the edited position is `side[r−1]=side[1]`, the **second** side leaf, original node 3. It cannot perform the nominated node-2 loss. This positional conclusion survives all permutations of the three view labels.
3. The remaining phases change the internal child or its descendants, not the nominated first side leaf.

The argument uses the original star theorem's exactness outside the packed exception, not an unexecuted assertion that a search found no path. [Side-star invariant and later exceptional side edit](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.44-two-branch-unit-barrier/THEOREM.md#L6-L22). The internal child is expanded and subsequently contracted before the later side edit; it would be incorrect to base this exclusion on its support still being full at that point.

There is also an immediate caller distinction. In the displayed view order, A is not a selected exact-component representative: deleting its redundant view-1 first-side incidence gives the lexicographically smaller `[1,7,59]` in the same profile and component. Q is not a representative either: its authentic quiet loss reaches the smaller Z in the same profile and component. Thus directly invoking the public normalizer on A or Q would already be a separate API experiment. The phase argument above is stronger: it excludes the exact active event anywhere inside this particular normalization routine on the fixed ordered shape, even if some earlier caller state were different. It does not exclude graph paths, different original algorithms, or later versions.

## 6. A native quiet occurrence that still does not meet quietness

The generic recursive ternary normalizers in v16.52 and v16.53 derive a shared anchor from the current root-child supports and construct desired child palettes from q, widths, and ordered P. Their `_normalize` routines retain these choices and mutate a local current state. The v16.53 route adds `require_exact_parent` before recursion. The ordinary campaign q values in these versions mostly originate in frozen specifications, not an external accepted receipt. The v16.53 R family is a genuine exception: it derives q from the enumerated four-leaf star's state before calling normalization, but that family has a different tree.

For the generic public API on the fixed shape, take q=(2,2), P=(0,1,2), and start at the actual quiet Q. This is a hand substitution, not a claim that the original frozen campaign selects this six-vertex input:

- The first shared root-child pair is the internal child and original node 2. Their first common label is 1, so the retained anchor is 1.
- The internal child's two leaves already have the two required singleton labels 1 and 2; its normalization makes no change.
- At original node 2, the ordered labels become `[1,0]`. Width one retains 1 and trims 0. This is exactly the original quiet occurrence `Q=[5,23,43] → Z=[1,23,43]`, with cover 2→2.
- The remaining side child retains label 2. The collected roles are `[[1,2],[1],[2]]`, whereas the internally constructed desired palettes are `[[0,1],[0],[1]]`.
- The following transport begins replacing the first internal role 1 by 0. Its first gain adds original node 1 to view 0: `Z → [3,23,43]`.

The first post-loss gain changes view 0, rather than the nominated receiver view 1. The nominated receiver first changes two primitives after that gain: after view 0 also gains original node 4, view 1 loses original node 4, changing its complete mask from 23 to 7. Thus both full pathwise quietness and the nominated receiver's pathwise quietness fail. The full hand-derived path in the original vertex numbering is:

```text
[5,23,43]
[1,23,43]   exact quiet occurrence Q→Z
[3,23,43]   first post-loss gain: view 0, node 1
[19,23,43]
[19,7,43]   first receiver-1 change: loses node 4
[19,5,43]
[19,7,43]
[19,39,43]
[19,39,11]
[19,39,9]
[23,39,9]
[23,35,9]
[23,43,9]
[23,43,1]
```

The expected exact profile is (2,2) throughout this identity-order route. Its original generic path check should therefore return peaks `[0,0,0]`; this is a prospective prediction, not a recorded verifier result.

This is a real internal pending-context mechanism in the source, and the exact quiet occurrence is preserved. Nevertheless the quiet arm continues writing. It therefore cannot be promoted to a solution for the fixed quiet family. Transport constructs a local copied route and the enclosing routine subsequently adopts its steps; that boundary should be traced if this control is ever executed. [v16.52 anchor, trimming, target derivation and adoption](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.52-recursive-ternary-composition/producer.py#L81-L150). [v16.53 corresponding route and exact-parent guard](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py#L127-L210).

### Exact generic API and transported order

Use the hashable nested tuple `t=(((),()),(),())`, k=3, internal target list `[2,2]`, and source depth-first numbering. Apply the stated vertex map to every full state, every source-node identity, and any independently checked primitive. For the identity view presentation, the source input is `[17,23,43]` and its canonical endpoint is `[23,43,1]`. The complete path above must be vertex-transported before passing it to the original verifier.

Unlike the v16.43 normalizer, v16.52 has an existing `order` argument. Its original interface lemma explicitly promises covariance under **simultaneous transport of labels and palette order**, and explicitly distinguishes that from resetting numerical sort. For a view permutation π defined by `(πS)[π(j)]=S[j]`, the same enclosing frame must therefore use `order=[π(0),π(1),π(2)]`. All six such paths are transported copies of the identity route; all six contain the exact transported Q→Z loss first, and their corresponding receiver π(1) first changes by losing original node 4 three primitives later. [Original order-equivariance statement](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.52-recursive-ternary-composition/INTERFACE_LEMMA.md#L5-L18). [Explicit ordering qualification](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.52-recursive-ternary-composition/INTERFACE_LEMMA.md#L62-L68).

Resetting `order=[0,1,2]` after each state relabeling is a separate context experiment. Hand analysis predicts that the exact quiet loss still occurs first in all six cases, but π=(2,0,1) then stops at its numerically canonical endpoint. The nominated receiver is pathwise unchanged in the two cases π(1)=0 and changes in the other four. Those different counts must not be combined with the simultaneously transported frame as if they tested the same retained order.

The original verifier's public `profile_check(tree,k,raw)` and `path_check(tree,k,target,path,start,end)` accept this generic tree. The latter independently checks initial/final exact profiles, all state admission conditions, every primitive, and the total excursion bound. It accepts an expected endpoint argument; it does not independently derive a transported canonical endpoint inside that function. That endpoint must be reconstructed independently from the original canonical rule and the frozen transported order. The verifier's `model` reconstructs the default-order canonical endpoint. Full `verify(doc)` instead enforces the original entire campaign universe and must not be used to imply that this new generic fixture was an original campaign case. Its sole nonstandard import is the copied original sibling `coverage.py`. [Original generic checks and campaign boundary](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.52-recursive-ternary-composition/verifier.py#L76-L118).

The inspected fixed `TREES`/`TEMPLATES` in v16.51–v16.53 do not include this six-vertex tree as a top-level campaign case. A generalized public constructor's acceptance domain is not itself an original caller selecting that input. Conversely, this limitation is not based on an absent receipt argument: the internally generated trimming occurrence is explicitly credited.

## 7. Other screened constructor families

| Original family | Real source of relation or pending state | Limit for the present fixed event |
|---|---|---|
| v16.42 overlapping core | Current two-label core support determines a normal form; side exchanges additionally use the paired endpoint. | Its declared overlapping-core shape is not the fixed root-three/internal-binary shape. |
| v16.45 binary fork | Current graph profile determines two desired branch palettes. | Its native tree has two internal children of a binary root. |
| v16.46–v16.47 nested chains | Current graph profile, current side support, and retained inner roles determine repair/transport. | Frozen callers use three internal chain vertices, not the fixed two-internal tree. |
| v16.48 recursive chain | Complete-graph callers derive q from state; directed corpus callers construct initial states from supplied profile specifications. | Frozen graph and directed domains use longer chains. A generalized API call is a separate admission question. |
| v16.49 fork of chains | Current component profile plus current branch roles determine canonical transport. | Its frozen caller and tree have a binary interface around two internal chains. |
| v16.50 binary composition | `data(t,q)` and indexed P determine canonical child palettes; current supports determine roles. | Native domain is full binary trees; q is generated by the specifications before the constructed starting state. |
| v16.51–v16.52 ternary composition | Current overlap supplies an anchor; q, widths and indexed P supply target palettes. | Original campaign specifications supply q and construct the start; generic fixed-Q control above continues writing. |
| v16.53 four-child boundary | R-family q is computed from the enumerated state; N-family q comes from specifications. Existing lift/clearance genuinely derive donors from current state. | The R family is a four-leaf star; N/M templates are different fixed trees. Previously rejected cover-helper routes are not reopened here. |

These are positive source distinctions, not a field-absence census. The original `run_campaign.py` files invoke their producers, save certificates, and invoke verifiers. The source reached here does not supply a newly discovered runtime handler binding the unchanged six-vertex active event to a quiet-preserving receiver operation.

## 8. Concrete next bounded replay

If prospectively authorized, the smallest useful next replay is the **complete** original v16.43 `(3,3)` producer domain and its original verifier, with independent reconstruction of all 343 state identities and all normalizations. Within that complete result, extract every genuine loss and label its actual phase and receipt; specifically inspect the hand-derived canonical-parent route above. Keep original graph pair paths separate from each state's normalization path so two distinct caller routes are not conflated.

The critical negative control is already determined before execution: the six packed presentations must all end at fixed C, with exactly one identity path. Record the failure of `N(πS)=πN(S)` rather than selecting a favorable presentation or supplying a transported endpoint. A standalone primitive control can preserve the nominated strict loss and test whether it alone obtains the enclosing continuation, but it must not be described as a replay of the already active normalizer.

The fixed six-vertex active/quiet receipts and original quiet family must remain visible as separate controls. A successful canonical-parent replay would establish an original producer of an internal relation and its consumer on its own domain. It would not by itself establish the required physical rule for the fixed occurrence, remove the numerical-order premise, or turn the saved path certificate into an externally adopted physical transition.
