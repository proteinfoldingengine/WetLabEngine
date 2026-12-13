# Early retained-lineage producers: actual maps, callers, and the event-binding boundary

## Finding

**The original lineage branch contains a real producer of an ancestral relation and real consumers of its pushed grade. This source screen does not find a caller that binds the fixed accepted occurrence to those operations and adopts the result within the fixed quiet contract.**

The positive edge is specific: for an actual common-Genesis prefix pruning `Pruning(fine, coarse)`, original `Pruning.ancestor` derives the retained ancestor, and `Pruning.aggregate` uses it to construct the retained grade. An older original numerical caller goes further: it assigns the pushed grade to `Jc` and immediately supplies `Jc` to a coarse response solver. Those operations must not be described as missing or replaced by an invented response selector.

The precise missing edge is also specific. The inspected callers obtain their carrier endpoints from finite enumerators or literal fixtures. They do not consume the accepted v16.26 occurrence, or an original enclosing occurrence process, to identify the carrier change and the extensive-grade object being transported. The broader archive has not been excluded.

This is a **static source finding**, not a new numerical campaign or a completed physical example. No original scientific module was imported or executed. No new domain embedding, source weighting, dispatcher, response law, or quiet family was introduced.

## 1. Question, lead and corpus boundary

The accepted occurrence remains an input. An original active process with retained pending context is eligible; a serialized receipt argument is not required. The investigation asks whether earlier source supplies the relation and active consumer for that accepted occurrence, rather than merely exhibiting another operation once its relation is supplied.

Part 2 [comment 7635666128](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7635666128) narrows the parallel v16.39 lead: within an authenticated active exact-r path, a strict r-to-r+1 loss can determine the immediate alignment write from the receipt and retained holdings. Its reported enumeration is not independently executed in this source screen. Accordingly, this report does not insist that a new goal coordinate is always needed. It searches an earlier route to event typing and activation.

All retrieved original bodies are pinned to:

```text
0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8
```

The selected body corpus comprises **53 files, 53 distinct Git blobs, 37 Python files, and 203,432 source bytes**. It follows the v15.56 lineage/pruning branch, the v16.13F–15F foundation gates, the foundational closure package published as v16.21, and explicit provenance/typing documents. It is not an exhaustive body audit of everything numbered v16.01–21, nor a repeat audit of all v16.22–54 or the quantum cofactor route.

`EARLY_SOURCE_INVENTORY.json` records every retrieved original path, immutable source commit, byte count, SHA-256 and Git blob. `EARLY_REMOTE_INVENTORY.json` records directory lookup metadata; listing a name there does not mean its body was audited. `EARLY_CALLER_LEDGER.json` records the selected lexical call sites in the retrieved Python files. `EARLY_STATIC_VERIFICATION.json` confirms exact copied-source membership and hashes and parses the Python syntax without importing it. The source-manifest SHA-256 is `74390171b8cd8cfe69af0758670c2015f418ef66462600662e4e0d7dfdb40888`.

For a focused external review, `EARLY_SOURCE_APPENDIX_MANIFEST.json` selects just six original files: `pruning_response.py`, FCV `lineage.py`, `produce_certificates.py`, `TYPE_LEDGER.md`, `PROOFS.md`, and the complete `P1_NATIVE_PRUNING_TYPING.md`. These suffice to assess the positive push-to-response edge, its certificate/local-calculation adoption boundary, and the fixed-six carrier-typing comparison. The wider historical classifications in section 4 remain supported by the separately inventoried full static screen; the six-file appendix is not falsely presented as their entire evidence base.

## 2. The relation producer actually present

Original [FCV `lineage.py`](../source/foundational-closure-verification/lineage.py) defines two concrete types. `Carrier` validates a nonempty Genesis identifier, unique finite addresses, the root, and prefix closure. `Pruning` validates a common Genesis and literal retained inclusion. Its operative methods are:

```python
def ancestor(self, key):
    ...
    return max((p for p in self.coarse.keys if key[:len(p)] == p), key=len)

def aggregate(self, values):
    ...
    out = {k: Fraction(0) for k in self.coarse.keys}
    for k, x in zip(self.fine.keys, values):
        out[self.ancestor(k)] += x
    return tuple(out[k] for k in self.coarse.keys)
```

These are executable definitions, not just named existence claims. `ancestor` derives the output address from the actual retained subset. `aggregate` calls that producer for each input address, adopts each contribution in `out`, and returns the constructed grade in the native coarse-key order. The implementation also validates exact source length and integer/rational values.

Mathematically, for actual prefix-closed retained sets \(Y\subseteq X\),

\[
r_{XY}(u)=\text{longest prefix of }u\text{ retained in }Y,
\qquad
(P_{XY}J)(y)=\sum_{r_{XY}(u)=y}J(u).
\]

The ancestor exists because the root is retained and is unique because the prefixes of one address are linearly ordered by length. The fiber formula is the direct image of the same finitely additive extensive grade. It preserves the total and composes under nested retention. Original [FCV proofs P0–P2](../source/foundational-closure-verification/PROOFS.md) establish these facts and the source section supplied by actual inclusion.

This conditional typing matters: finite additivity does not independently establish that an arbitrary occurrence transports this particular physical grade by direct image. Once that occurrence and grade already have the native types, however, there is no additional freedom to choose a different fiber sum.

The existing [P1 native-pruning typing document](../source/research/physical-bridge/P1_NATIVE_PRUNING_TYPING.md), sections 3–6, already makes exactly this distinction. This report is identifying and checking its source implementation, not claiming a new uniqueness theorem.

## 3. Actual callers and result consumption

| Original caller chain | What is actually produced and consumed | Input and adoption boundary |
|---|---|---|
| FCV `build_instance` → `pruning_data` → `Pruning.ancestor` / `aggregate` | Retraction images, source map, inclusion, lost-source basis, and exact aggregated grade | Carriers are enumerated legal subsets. `pruning_data` supplies the synthetic vector `Fraction(i+1,i+2)`. Its return is stored in `maps` and certificate records. |
| v15.56 `pruning_response.run` → `push` → `solve(coarse, Jc)` | An ancestral fiber sum becomes the input to a coarse response calculation; `pc` is then consumed by a comparison | Four fine/coarse pairs are literal fixtures. `J[-1]=1.0` is supplied by the run. The result is adopted in local calculation and a returned diagnostic, not in an observed occurrence-handling state object. |
| v15.56 `pruning_measure_robustness.run` → `pr.push` → `pr.solve` | The same pushed-grade-to-response edge is used before comparisons with several fixed aggregation measures | Again the endpoints and point-source grade come from literal fixtures. |
| v16.15F `audit` → `chain(fine, coarse)` | `chain` derives a removable leaf from the current carrier and retained target, removes it, appends the changed carrier, and consumes `cur` in the next iteration | The retained target comes from `PC.CASES`. The complete chain is constructed before `audit` performs its stage-response calculations. This is real internal state adoption, without an accepted-event-to-response callback. |

The strongest response-consuming edge is visible directly in [original `pruning_response.py`](../source/demos/v15.56-response-selector-obstruction/pruning_response.py), especially functions `retract`, `push`, `solve`, and the assignments in `run`:

```python
pf = solve(fine, J)
Jc = push(J, fine, coarse)
pc = solve(coarse, Jc)
pa = aggregate(pf, fine, coarse)
```

`Jc` is genuinely used, rather than merely returned as a claimed witness. The same applies to the local `out` updates in the pushforward. Functional return and assignment are legitimate adoption; immutability of the carrier data class is not itself a defect.

The boundary is the source of the adopted inputs and the continuing domain. The original run has no accepted-occurrence caller establishing that its particular `fine`, `coarse`, and `J` are the current event's native objects. Its coarse solver is the already selected unweighted lineage-Laplacian response. The source does not thereby identify that response with the required joint quantum operation or the fixed receiver's response.

For the exact FCV caller, [producer lines 12–40](../source/foundational-closure-verification/produce_certificates.py) construct `Pruning`, aggregate the synthetic source values, and store returned map data. Later stage code consumes the map matrices to calculate retained sections and response decompositions. It does **not** feed the certificate's `fiber_output` field into a live occurrence consumer. These two forms of consumption must not be conflated.

The v16.15F chain deserves separate positive credit. In [its original `gate.py`](../source/demos/v16.15F-graded-obstruction-descent/gate.py), `victim=max(removable,key=lambda k:(len(k),k))` is state-derived, and `cur.remove(victim)` changes the next loop's state. But this operation only constructs the supplied-endpoint pruning chain. Its later matrix audit does not establish that a primitive occurrence awakens a receiver process.

## 4. Why literal status fields cannot supply the missing caller

Several earlier files are classifications encoded as dictionaries. For example, `source_pushforward.classify` reports `forced_by_finite_additivity=true`, and its original `test_source_pushforward.py` checks classification fields. Those tests do not themselves invoke `pushforward` on an occurring event. The separately inspected `pushforward` function and response caller above supply the actual algorithmic evidence.

Similarly, v16.13F and v16.14F `audit` bodies return predefined operation-status ledgers. They are useful historical type claims, not runtime event producers. `product_identity.classify` states the required fields `genesis_id`, `provenance_root`, `source_event`, and `full_lineage_address`, and explicitly qualifies localization on a source ledger record that already binds the address. It does not construct that binding or dispatch its consumer.

The earlier [source-lineage localization audit](../source/demos/v15.56-response-selector-obstruction/source_lineage_localization.py), [ledger/address distinction](../source/demos/v15.56-response-selector-obstruction/ledger_address_equivalence.py), and [product identity](../source/demos/v15.56-response-selector-obstruction/product_identity.py) prevent another false shortcut: an append-only hash commitment and a stable prefix address have different roles. The inspected product classification does not recover a full address from the hash or prove that an actual occurrence already carries their certified association.

This does not negate the source sections and response comparisons that the later FCV proof genuinely earns. In particular, its P2/P6/P7 correct the earlier broad missing-splitting interpretation. The bare-filtration no-go must not be promoted to the richer category containing actual retained atoms, inclusions and retractions.

## 5. Static admission check against the fixed occurrence

The fixed six-vertex source events remain:

```text
parents = (-1,0,0,0,1,1)
active: [1,23,47] -> [1,23,43], view 2 loses vertex 2
quiet:  [5,23,43] -> [1,23,43], view 0 loses vertex 2
```

No new replay of these cases was performed here. The following is a direct set/type observation about the fixed input.

**Union interpretation.** If the lineage carrier is the union of the retained vertex sets, the unchanged view with mask 23 still contains vertex 2 in both arms. The union carrier does not shrink. On that interpretation the alleged pruning is \(X\to X\), and the ancestral map and its direct image are identities. Calling this an event-induced strict carrier pruning would discard the actual changed membership relation.

**Changed-view interpretation.** If the changed source view is granted the appropriate common-Genesis prefix-carrier interpretation, its loss does give a genuine \(X\to Y\). The removed child has root 0 as its nearest retained ancestor. The inherited algorithm then constructs a grade on the surviving vertices of that source carrier. It does not, by that fact alone, identify or update a different indexed receiver or adopt a joint record–carrier operation. A further native association is still needed to establish that those grades are the actual source and receiver objects in the requested test.

These observations do not rule out another legitimate carrier or an original process retaining richer incidence data. They rule out silently treating the unchanged union as the changed native object, or treating a source-view grade output as proof of a different receiver's adoption. An occurrence-index carrier could be relevant only if the original system already supplies its identities, grade meaning and consuming operation; adding such an embedding in this audit would supply the missing premise.

The six-vertex quiet occurrence has not been replaced by an identity path, and no coherent nine-dimensional quantum quiet guarantee is established by these classical source-vector routines. The inherited linear diagnostic also does not certify physical preparation of every signed rational vector; the FCV type ledger states that limitation explicitly.

## 6. Result and next obligation

This source screen supports the following bounded answer:

> For an occurrence that already has the native meaning “retain this actual prefix subset and transport this same extensive grade,” `Pruning.ancestor` produces the relation and `Pruning.aggregate` realizes its fixed fiber action. Original response code really consumes that output. The inspected callers do not establish that the fixed accepted occurrence has and activates that complete native meaning.

The next useful source edge for this route is an existing event-handling or enclosing process that adopts the actual retained subset and the same grade, then calls and consumes the ancestral pushforward on the continuing native object. The fixed quiet guarantee must apply to that operation and its domain. This is an event-to-type-and-consumer question, not a demand for a fresh proof of fiber summation or for the ultimate origin of the accepted occurrence.

The alternative active-path route remains eligible. For the new strict-loss decoder, the remaining question is authentic binding to the actual active frame and its parent target, not necessarily acquisition of an additional goal coordinate. This earlier lineage screen does not supply that binding or disprove its existence elsewhere.

There is no new numerical execution to propose from the inspected caller closure alone: replaying fixture-driven aggregation would reconfirm the conditional operation while leaving the same input/adoption obligation untouched. The complete-source hashes and explicit caller boundaries are preserved so a later concrete producer can be checked without treating these already available operations as absent.
