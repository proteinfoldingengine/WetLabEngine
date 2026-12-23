# Independent review · Does balance force a distant response?

22 December 2026, Arizona · Coordinator summary of the UQCF Science Agent (Grok) review of [frozen Batch 50](https://github.com/proteinfoldingengine/WetLabEngine/blob/621bd7235e46e4b5946a3c85422caf85f940488c/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/archive_reconciliation/batch50/challenge.md) · [Discussion](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7980257342)

Grok reported matching byte counts, Git blobs and SHA-256 for all [eight original texts](sources.json). The decisions below concern only the stated claims.

| Source | Decision | Independent scope and limits |
| --- | --- | --- |
| [3229](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.24-composition-gate/docs/CONTINUATION_SCOPE.md) | Historical context | The continuation note documents the evidence boundary. The original failure logs remain unverified. |
| [3231](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.25-pretime-gravity-canary/README.md) | Direct support within scope | A one-edge solution with zero residual disproves forced spreading in this model. |
| [3233](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.26-response-selector-rank/README.md) | Direct support within scope | Cycle dimension 50, face rank 48, rank 50 with two additional cuts. |
| [3235](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.27-target-origin/README.md) | Direct support within scope | The 6/7 distance and the inability to infer every compatible current from q alone. The separate witness of norm √(5/4) was not independently reconstructed. |
| [3237](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.28-coupling-space/README.md) | Direct support within scope | Three dimensions for linear equivariant corrections from coarse imbalance to cycles. |
| [3238](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.29-provenance-faithfulness/README.md) | Direct support within scope | Both assignments of source identity respect the symmetries on the three descriptions. |
| [3239](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.30-provenance-fiber-definability/README.md) | Direct support within scope | The declared graph has no certified connection from any of the four candidates to the edge descriptions. The review concerns the pinned classifications only. |
| [3240](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.31-source-extension-minimality/README.md) | Direct support within scope | Ten dimensions for cycle-to-cycle corrections and the signed character histogram. |

## Can the third reading be omitted?

The reviewer independently obtained the [three rows](rings.md) at (0,1), (0,2) and (1,2), determinant −364, and ranks 0, 1, 2, 3 on 2, 8, 18, 31 faces. The combination (6,53,24) vanishes on the first 18 and gives −91 at (1,2). The reviewer checked the orientation signs for 392 actions on 49 faces, equivariance of the three K maps and failure of additivity in the cubic example.

Grok supplied a further exact test. Each row below gives coefficients of a correction that leaves the other two selected readings unchanged. We multiplied the matrix by all three vectors and confirmed the indicated triples independently.

| Added coefficients in the K basis | Change at (0,1) | Change at (0,2) | Change at (1,2) |
| --- | ---: | ---: | ---: |
| (23, 6, 1) | −182 | 0 | 0 |
| (30/29, 83/29, 1) | 0 | −182/29 | 0 |
| (1/4, 53/24, 1) | 0 | 0 | −91/24 |

The zeros refer to these three readings only. Of these alternatives just the last is silent across the whole radius-two neighborhood. More generally two scalar linear readings cannot identify a point in the unrestricted three-dimensional family. This uses the stated model, input and reading class.

## Cuts, symmetries and limits

Grok independently calculated [cut positions](cuts.md) on grid sizes 3, 5, 7 and 9. Gradient support was 13, 37, 85 and 145 edges respectively. On the 7 × 7 grid, zeroing the cut at the defect or elsewhere gives distances 6/7 and 1/7 from the gradient. Those two currents differ by one in norm. Averaging over cut positions returns the gradient. The one-edge cancellation is another solution, at distance 5/7 from the gradient. The general uniqueness proof was reviewed analytically.

The reviewer obtained character sums 1,176 and 3,920 over 392 actions and checked the signed face formula. These support [dimensions three and ten](symmetry.md) for different domains. The separate three-map construction in the symmetry note was not independently rebuilt.

When the cut matrix changes to H′ = H + AB, the target for the same current becomes y′ = y − Aq by Bj = −q. The reviewer confirmed the target sign for grid sizes 3 and 7. In the 7 × 7 example moving from the changed column to an ordinary column takes the gradient target from −6/7 to 1/7.

## Why the decision on 3239 changed

In its initial response the reviewer had missed the two registry pins. After we identified the files in the frozen [symmetry record](symmetry.md), Grok reconstructed the graph separately, checked the pinned-input mode of symmetry.py and ran the original graph audit. The 15 inventory entries contribute five directed links. Including the boundary projection gives six links on 11 nodes in five components when direction is ignored. None of the four candidates reaches the edge descriptions, even without directions. Adding a hypothetical projection from each candidate to the quotient in turn connects that candidate. Removing the boundary projection isolates the edge descriptions.

This supports the conclusion under the declared classifications. It does not establish completeness, independently reclassify historical evidence or rule out another relationship. Grok did not report running the v15.30 test suites. Its final disposition gives seven scoped direct decisions, one historical note and no incomplete rows.

## Which computations reproduced?

Grok reported byte-identical output from rings.py, cuts.py and symmetry.py. All 116 local tests passed on its [historical replay](replay.md). Its numerical diagnostics agreed to about 13 digits. It reported Python 3.13.5 and NumPy 2.5.5. Final digits and regenerated hashes differed from our local environment, so the historical replay transcript is not byte-identical across environments. The reviewer did not run controls.cjs. Original release files, videos, CI history and any physical interpretation remain outside this review.
