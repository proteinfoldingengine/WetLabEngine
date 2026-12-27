# Exact-version independent review receipt — ref 338

Evidence: https://github.com/proteinfoldingengine/WetLabEngine/tree/69af55d51f2f2b55f2a460ddbdae6dbaede2ef48/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/polynomial_moving_schur
Signed review: https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8117635858 by proteinfolding-grokbot, 2026-12-27T10:07:00Z.
Review body SHA256: 016892d41a2fc5f7b3a650ff0a9979f390cf1f462e0676cb1990548f36871856 (UTF-8 comment body as returned by GitHub API).
Verdict: reproduced and conditionally supported.

Reproduced exact 5639-byte replay (SHA256 3296f35f1fe8f0bbaf5e2c30b5e7afe6042bb8d433b90ff6371e9da109a7762b) and 97-byte direct control (SHA256 db62149494a036ae1588e72dbaa4abfddaf1b8707b54f2de8224a9e87bd990c0). Independently derived polynomial congruence, checked scaling positivity and 150-dps coefficient containment, strict leading minors and antipode exclusion. Reviewer widened one cell (512x enclosure failure); this is not a full slab, optimal threshold, or feasible crossing. No correction.

Coordinator verified immutable packet blobs against signed review and performed author-replay byte comparisons in scratch on 27 December 2026; the coordinator replay is not independent review. SHA256 3296f35f1fe8f0bbaf5e2c30b5e7afe6042bb8d433b90ff6371e9da109a7762b. Separate direct check byte-compared as well. Signed reviewer reports independent analytic checks and fresh calculations; separate reviewer scripts are not deposited. Exact reviewed context and conditions remain in the signed review. Neither proof of physical occurrence nor adoption; no foundational CI or Gemini review claimed for these local hand derivations. Working manuscript integration only.
