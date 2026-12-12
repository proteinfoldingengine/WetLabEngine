# Event-local readiness and conditional quantum effect

**Status:** exploratory, GPT-only source-formula reconstruction and executed numerical audit. Native bridge NOT_DERIVED. No Gemini, independent review, CI, or physical experiment. Continues [PR #313](https://github.com/proteinfoldingengine/WetLabEngine/pull/313), under Aaron's explicit objective: identify the smallest inherited operation that consumes an actual informational event and changes another entity's accessible relationships without rewriting the event or requiring a future endpoint.

## Source and prior evidence

Immutable source archive 0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8:
- [v15.14 adaptive.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v15.14-record-dependencies/adaptive.py), blob 44a87e4cc5bcf531ef7798aadab5d9dbba3482cb.
- [v15.13 vendored source](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v15.14-record-dependencies/vendor/v1513.py), blob 95d0303d617422d74e61ae017f0354233ec9454b.
- Prior [record consumer trace](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/research/physical-bridge/record_consumer_trace/TRACE.md), blob 19605ddf5a91c6607c9621796daffcbaf3d31978.
- Prior [selective record consumer](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/research/physical-bridge/selective_record_consumer/RESULT.md), blob e18e03efff4cec2ec4f65cfef6f12915f0de5d7c.

The prior work already traces the record consumer and proves a correlated-preparation response. This audit does not claim those results as new. Its narrower extension is direct traversal of current-prefix states, using the historical initial fixture, isolating the distinction between readiness and choice of receiver effect, and a matched marginal product diagnostic.

Original source inspected, full modules NOT imported. The numerical audit independently reconstructs the original formulas, including the four-qubit seed, event matrices, binary projectors, selected updates, and READS mapping. It uses the original fixed controller extent. No new physical primitive or data-dependent fit is introduced.

## Minimal conditional mechanism

Original advance(frame,event,outcome) checks that the event is not yet committed and all declared reads exist, uses those realized values to resolve the current instrument, selects the supplied positive-weight outcome, retains the resulting state and outcome record, and checks consistency with all retained records. It does not inspect a future endpoint. The original immutable Snapshot retains prior event values. The original enabled(frame) exposes which next event types are permitted by the fixed READS map.

B2 requires A1 and B1. If B1 has been realized and A1 has not, B2 is unavailable. Committing A1 (either outcome) makes B2 available. The occurrence bit (record presence) controls readiness; the value of A1 controls the later instrument, via the already-declared rotation exp[-i 0.6 (-1)^h Y_B2]. Both A1 outcomes open the operation, so this is not an active-versus-quiet response to the P1 fixed control. Calling B2 and providing its actual outcome remain separate operations.

The effect on the remaining B2 qubit in a fixed B1 sector is E_h = U_2† R_h† |0><0| R_h U_2. The spectral norm of E_0-E_1 is exactly |sin(1.2)|, by unitary invariance of norm and the two-dimensional rank-one projector difference. This is the maximum change of the B2=0 probability across a common normalized B2 input for the two specified instruments. It measures a supplied conditional operation, not a probability of physical initiation.

## Executed audit

Traverse all currently enabled branches from the original numerical initial-state formula, with no future schedule, sampling rule, or final outcome script. Enumerate both outcomes of each ready event; the audit checks positive branch weights, consistency of record support, and agreement of state/mass when different orders reach the same retained record context. 45 distinct contexts, 72 event-outcome edges, 16 terminal contexts, 16 edges opening B2 (4 A1 edges and 12 B1 edges). Every opening is exactly the acquisition of the missing prerequisite. These context totals agree with the older v15.22 audit; they are not new discovery counts.

For each fixed prior B1 outcome, append A1=0 and A1=1 separately. Both branches have positive weight. The inherited effect difference has norm 0.9320390859672253 for either B1 sector. Historical-fixture conditional B2=0 probabilities:
- B1=0: 0.14998398860947115 versus 0.7351792225199492.
- B1=1: 0.19589367303900249 versus 0.7313309373468673.

The unconditioned B density operator remains unchanged after the source-local A1 operation when averaging both outcomes (trace distance below 9e-16). Conditional B states can differ through the existing correlations; this is not independent delivery of the record.

Matched product diagnostic: replace the historical B1 prefix joint state by the product of its A and B marginal states, keeping the same B1 record. This is a supplied preparation, not a native history. The two A1 branches then leave the full B state identical within floating-point tolerance (trace distance below 4e-16). Nevertheless the existing record-dependent B2 effect differs; conditional B2=0 probabilities are 0.10546884989141363 vs 0.7290090700095446 for B1=0 and 0.12473264725060992 vs 0.7178272296989191 for B1=1. This isolates the effect change from conditional steering. Without the predeclared A1-to-B2 record connection the calculation cannot be interpreted as a new local observable. No signalling claim is made.

## Provenance and readback

Execute `python audit.py` with NumPy. First local executed script Git blob fe4b47bca6a8716dee184a365879addcd7440e6f. Published script blob 6f39b584fe5d6d7bb07538ad6695e059c15b043a differs only by removal of a blank line between marginalB and marginalA. The published-byte variant was separately executed, and its stdout is byte-identical to the first run, Git blob 292b3da30167739a82426ad8e2fb30aabf426a62. Compact summary is transcribed, not complete stdout. The published script is an independent reconstruction, not the original modules.

## Disposition and exact next gate

The inherited quantum code already demonstrates an event-local record-to-readiness-to-instrument mechanism under a supplied connection. It is closer to the target than retrospective clip. The record is committed in the continuing Snapshot, rather than inferred from a hypothetical future path. The test does not derive the actual physical source outcome, the receiver's ownership/access to A1, or a native rule requiring B2 to occur. In particular the predeclared READS map, generator, factorization, actual event and outcome typing remain supplied. The record alone does not derive the relationship that reads it.

No correspondence between v16.26/P1 named contractions and this quantum Snapshot/record is established; the authentic six-vertex active/quiet and coherent quantum quiet milestone controls are not passed or replaced. Do not treat both outcomes being ready as a selective trigger pass. Do not install another READS entry or map the source labels by name. Next target: derive the occurrence-to-access association from an already inherited same-provenance relation, or prove precisely why it is absent in the inspected class. A justified nontrivial conditional consequence suffices; no future endpoint or compulsory progression needed. No Gemini, CI or independent review. Native bridge NOT_DERIVED; complete native example false; draft/unmerged.
