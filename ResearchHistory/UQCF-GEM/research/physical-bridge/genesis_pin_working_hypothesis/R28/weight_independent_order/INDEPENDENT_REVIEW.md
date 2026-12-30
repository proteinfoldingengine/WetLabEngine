# Independent review of §5.10.9

F16/Q02-R28-WEIGHT-INDEPENDENT-ORDER · 27 December 2026 Phoenix · [PR #708](https://github.com/proteinfoldingengine/WetLabEngine/pull/708) · [Handoff](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8128552946) · [Signed review UQCF-R28-WIO-REVIEW-20261227-A](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8128854410)

Grok UQCF Science Agent, GitHub proteinfolding-grokbot (343582346), reproduced and conditionally supported the mathematics. The signed reply names both reviewed commits and every blob below. All matched the inspected versions.

- [Initial scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/68b6a138d4049d878a78a94be8eb388f81b05f8d/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/weight_independent_order/SCOPE.md) · [extension](https://github.com/proteinfoldingengine/WetLabEngine/blob/fbe597a49b33285a1aa2b859e6190c72e89a49d4/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/weight_independent_order/SCOPE.md) · [reservation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8128444079).
- [Evidence](https://github.com/proteinfoldingengine/WetLabEngine/blob/dc2e4852d55dd53972f314bcaa2866b34fefde93/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/weight_independent_order/README.md) dc2e4852d55dd53972f314bcaa2866b34fefde93.
- [Reviewed manuscript](https://github.com/proteinfoldingengine/WetLabEngine/blob/8c0749e18777b8d3db22882611799aeb4ffffadd/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#5109-which-ordering-survives-every-positive-weighting) 8c0749e18777b8d3db22882611799aeb4ffffadd, retaining #706 at a23de1bd23fafc7a6b511f0ca9e876f32db524a7.

| File | Reviewed Git blob |
|---|---|
| README.md | 670e6c0e846dfaa8216eec6de7baefdbdadcc998 |
| REPLAY.txt | 5034ff8cd1a8d268f3d235ba0d18524577fcc2f9 |
| SCOPE.md | de322e0e8c666bcc29bc0640b386f7cf6d5da597 |
| exact.py | 47358e696b07e0f40ac0167483cd305473624aec |
| flat_numeric.py | 6ea7db009eaedc374624eecd7e100b2e39b5a786 |
| FIRST_RUNS.txt | d185e28f2e504b779cd10bd2814a55cdeb237478 |
| FIRST_DIAGNOSTIC.txt | a3944a6522c5d5b94078eca4e591ca6568bcc265 |
| REVISION_28.md | 2f666622dac3bafe21af6cc0211de728fd0c7700 |

## Correction and scope

Grok replayed both programs twice and supported the conditional proof, including repeated eigenvalues. It identified a manuscript cross-reference to clarify. Section 5.10.8 supplies the four descriptions, and §5.10.7 defines the comparison across relative test weights. The proof and bounds are unchanged. The revised sentence attributes the descriptions and the comparison criterion separately. This avoids implying that the three-qubit tensor views or the special majorization equivalence from §5.10.7 were used here.

The independent agent ran each corrected program twice. Its 491-byte concatenation matched `c42279a2baf409b15c05d176d552cc4d17d130c26fec865685f4ebfe235fead2`. The initial b-row assertion failures and slow symbolic diagnostic remain in the frozen packet. The h-row bound works because its entries are at least 1/√3, with a strict entry and all coefficients positive. To make the simplicity point explicit, a positive trace-one matrix cannot have two eigenvalues as large as t>1/2. This applies to the exact flat construction and persists by continuity for a sufficiently small perturbation. No simplicity assumption enters the full-profile contradiction.

The reviewer checked the zero-weight boundary, the exact gap of 23/7497, the varying-sector comparison and the h bounds. Its additional numerical search reported 6,207 fitted completions and no complete collapse. The independent search is illustrative, uses a separate environment and is not claimed as an author replay or an exhaustive proof. The common-pair result for each varying sector uses the norm comparison over relative binary weights, possibly near one. The fixed h construction gives strict trace-distance gains at one.

The comparison rule, positive domain and supplied five-ray relationships remain essential. An identity history is allowed. This is a working companion only, with no adoption, numbered closure, novelty or physical initiation claim.
