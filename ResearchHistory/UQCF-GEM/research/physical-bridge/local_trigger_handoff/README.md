# Local trigger survives the event receipt, but not global-increment attribution

**Status:** original-source executable audit; native bridge NOT_DERIVED. No Gemini, outside review, experiment or merger. Continues [PR #305](https://github.com/proteinfoldingengine/WetLabEngine/pull/305), and tests the source-review target in [comment 7644109609](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7644109609). This is a bounded audit of the actual interfaces, not a novel physical law.

## Original modules executed

Archive: `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`. All four files were copied byte-for-byte from the retrieved source, and their Git blob SHA-1 identities checked before import:

| File under demos/ | Git blob |
|---|---|
| v16.26-consistency-increment-law/engine.py | c10ac57f988a439144e21898bd2b33ece0838a9b |
| v16.26-consistency-increment-law/verify.py | 91cd1e507e955683e744fbdbb0745cac19d66cb3 |
| v16.27-increment-attribution-closure/engine.py | 48f132d141167d9cd85ff79ec41720b5dca4f8bb |
| v16.27-increment-attribution-closure/verify.py | f87d85f5882408af2e6725f0cc8802747e69a4a4 |

Original v16.26 atomic produces the full actual loss receipt and calculates local trigger and global delta_h. verify_atomic checks both, returning (delta_h,trigger). verify_factor calls that verifier but accumulates only delta_h and returns True. Original v16.27 paths consumes the supplied endpoint, generating atomic receipts; event_map projects each receipt to (index,leaf) -> delta_h. Its verify_path checks the chain and global increments, not the local trigger. This is appropriate to its stated global-increment path-verification scope. It is not a security vulnerability or a claim that its original certificates are invalid.

## Executed audit

Fixed parent array (-1,0,0,0,1,1), every covered ordered triple of original legal views, every admitted root-child loss at each source. For each genuine original atomic receipt, supply its exact raw endpoint to original factor and paths. Verify the one-step result in the original validators. Pass a diagnostic copy with inverted or omitted trigger to the original consumers. Also invert delta_h as a positive rejection control. Neither original source nor authentic receipt is modified.

All 11,571 original receipts were accepted, and both callers generated exactly one step containing that receipt. No nonsource receiver holdings changed in any case. The cover transition counts are 6,684 1->1, 2,721 1->2, 2,130 2->2, 36 2->3. Of the 2,721 1->2 events, 606 have unchanged global height (delta_h=0) despite the true local trigger.

All 11,571 trigger flips and omissions are rejected by the original atomic verifier; all 11,571 flipped triggers are rejected by the original factor verifier. Both trigger perturbations leave the output of event_map and verify_path unchanged in all 11,571 cases. All 11,571 flipped global increments are rejected by verify_path. These are field-consumption controls under the original narrower path contract, not evidence of fabricated original receipts.

## Authentic fixed contrast

| | Active | Quiet |
|---|---|---|
| Before | [1,23,47] | [5,23,43] |
| Source, lost child | 2, 2 | 0, 2 |
| After | [1,23,43] | [1,23,43] |
| Receiver1 holdings | 23 -> 23 | 23 -> 23 |
| Local cover | 1 -> 2 | 2 -> 2 |
| Verified trigger | true | false |
| Global increment | 0 | 0 |
| Factor steps | 1 | 1 |
| Factor verifier | true | true |

The scalar mapped increment agrees; the event-map keys differ because the source indices differ. The stronger matched-source and order-dependent observations in the shared thread remain separate. This audit establishes that the local trigger field is actually available at one original verifier boundary but is not consumed as a response or retained by the projected global increment map. A verified trigger is not a physical signal to the receiver.

## Physical-law consequence

For the tested interfaces the authentic loss alone is an admitted, completed episode **when its raw endpoint is supplied**. The local cover-rise event therefore does not require a compensating gain under this contract. This does not prove a naturally occurring system is idle, exclude other inherited callers, or establish a physical no-go. An additional state-dependent dynamics or a native occurrence-to-consumer binding must be derived, not merely a global verifier or externally added callback. The original coherent quantum quiet controls were not run or replaced.

**Next gate:** search for an unchanged consumer of an actual local trigger or operationally equivalent event-owned relation which makes a retained distinction available to a receiver on the same provenance object. Do not install an event listener or grant global state access to obtain a desired effect. A different physical interpretation or extra postulate would require independent justification. No fundamental clock, metric or force inferred.

## Reproduce

Copy [audit.py](audit.py) into a temporary directory. Place the four original files listed above in their two respective subdirectories (as named under demos/), and execute `python audit.py > result.json`. The script verifies the four exact pins before imports. Executed local script Git blob ce6410578719e9a1548810f1728c345b5100cfd5, local stdout Git blob 7b2b64188bda6e8c00907072489619597a77391d. [result.json](result.json) preserves the executed results. No claim of independently reviewed science or physical-stage closure.

native_bridge_status=NOT_DERIVED; complete_native_example_qualified=false.
