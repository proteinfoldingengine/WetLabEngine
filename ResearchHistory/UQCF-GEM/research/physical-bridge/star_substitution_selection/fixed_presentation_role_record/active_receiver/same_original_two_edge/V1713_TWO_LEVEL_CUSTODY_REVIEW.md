# Independent review receipt: the original V1713 two-level state handoff

Science `b860b3303f0a19750267d9a90ed9b46a146da0bc`; workflow `e297a49ebeec10fff0b97f1d870bb30c32a191fd`; [run 47704666341, attempt 1](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47704666341). Independent Gemini whole-argument review (`gemini-3.1-pro-preview`, **ACCEPTED**) and separate publication audit passed. Local replay reproduced the raw output byte-for-byte. Both ZIPs matched GitHub digests, all artifact members matched the audit manifest, and all science-source hashes, exact assembled prompt, captured request and raw response/model identity were independently reconstructed and checked.

The archive reuses the whole returned first-level patch in a later stage. It does not natively wait for the second stock P1 cut: both pre-loss inputs are prepared at the archive entry. The two numerical coordinate positions can be shared, but source-to-block identity, order, paired initialization and common slot convention remain supplied. The global exact distinction is for the complete final patch with a fixed admissible layout and nonzero g; it is not recoverability from printed diagnostic aggregates or from unspecified local accessibility. No native P1 writer or physical interpretation is established.

```json
{
  "identity": {
    "attempt": "1",
    "model": "gemini-3.1-pro-preview",
    "model_requested": "gemini-3.1-pro-preview",
    "prompt_sha256": "32c5e65daed15f92b1d69745592700ce22e5299577eece8529aafd0496ea1cac",
    "response_sha256": "473d831d599768371fe5e251d453d3f64160118946760dc021d3324df96598d0",
    "run_id": "47704666341",
    "science_sha": "b860b3303f0a19750267d9a90ed9b46a146da0bc",
    "verdict": "ACCEPTED",
    "workflow_git_oid": "e297a49ebeec10fff0b97f1d870bb30c32a191fd",
    "workflow_head": "e297a49ebeec10fff0b97f1d870bb30c32a191fd"
  },
  "source_sha256": {
    "Tmp/TOE/Einstein_13_V1720 retained_bridge_core/v1713_shape_rg.py": "aecfb108dd703e61db76f2516b66918b7a2651113e5c4ec1fc6dd4337d8d8a58",
    "ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/V1713_TWO_LEVEL_CUSTODY.md": "d37d699c8dafc9967ecb7e3b172fc551467b9794b6fa82dbfbe230076e976a01",
    "ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/V1713_P1_TWO_CUT_WITNESS.md": "94cf051633bb0fd29f7e0f9018e44c9d50fec2632d24c1aa7149ae4075337862",
    "ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/v1713_two_cut_witness.py": "91d6d2a5d2437883906b6bfb548ee4c43cd19b49df2009f9a8b87d8e18a37066",
    "ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/v1713_two_level_custody.py": "891b3da748cb36827f5886be50720a97da1268217de1b466f51c1d0a9a7bde5c",
    "ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/P1_CUT_RESIDUAL_PORT.md": "0e599b6b8c2f92290029194634989ab9b8ec1a446c2bda2f8f96c4bfc09c6fcf",
    "ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/p1_cut_residual_port.py": "e162d530106e8e000baae45641f0a5aa2a8298bdf28ccacca8049eb3417a913d",
    "ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/P1_LAST_WITNESS_CUT.md": "7a135151df3896585fb68c6125bb22573ffc0503c0d3d09a9b9d5eed7d1053c5",
    "ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/p1_last_witness_cut.py": "36cdcce34a1002c1b4a7fee01005c12fbc82cf046a81f20575b2234fa68b50f2",
    "ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/P1_GEOMETRY_POINT_REFERENCE_BOUNDARY.md": "3d9776b982f305e4905abd4ddd58062e09e67d85e7fe1236590463d833194ea2",
    "ResearchHistory/UQCF-GEM/demos/v16.23-overlap-descent/engine.py": "e8d777649a73d71f14f598a6b55a5e7b325cc86ac5e47130b5ed02b394a904ba",
    "ResearchHistory/UQCF-GEM/demos/v16.25-pruning-refinement-closure/engine.py": "6aaf8e7bc60642b468dba4d0e7d1f84f94d39084fb10f41c4d109507d077c652",
    "ResearchHistory/UQCF-GEM/demos/v16.26-consistency-increment-law/engine.py": "6502835186740c437b636cb08a63a446614b196df5dc1ca50a0c7ba07e4f6260",
    "ResearchHistory/UQCF-GEM/demos/v16.26-consistency-increment-law/verify.py": "8aa98fa05f473a10b81439e06aba4c20f5e97138262ae472dd191591d06fd670",
    "ResearchHistory/UQCF-GEM/demos/v16.22-response-selection-closure/engine.py": "3cde04bc56c94f63373a94ca5ff5370e92bd97b9fc3f329849a19c1126dc82e9",
    "ResearchHistory/UQCF-GEM/demos/v15.40-global-balance-geometry-specificity/response_geometry.py": "4f3114e04ccfc4fdf840d6271748fb80cb339882f730267068778d25fadfedf1",
    "ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py": "c134d1de7b9e16495a07ab2dc1e7a1ed3b4e7bc4661776ca20961e606732d4a8",
    "ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/verifier.py": "846cf7d286d48634ed869aef9ca94631b5c1ae54d62a6e5412e07add2be4e54a",
    "ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/coverage.py": "fc3b98a3ca9d2932bc08597bc200ad2aa2f0aea15da2a4f247683342f4827068",
    "ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/feasibility.py": "18c4757d7c01e610966f6f38babf1c555efd3d8b0579e655092d1eb9ad5fe015",
    "ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/cover.py": "f670588f01946b0d7ed8b00ada88a3f490c929128187b8ecd6f6ae712d3f8d81"
  },
  "member_sha256": {
    "identity.json": "5bfbcb7fbd9cddeb9a0f88c5ab96bc49ce2c95ce34eae692a5d778169ec613d0",
    "model_metadata.json": "17d64c787b64bfac601dc803c5dd3d3d678126f77707bd65126493b35bcd8438",
    "prompt.txt": "32c5e65daed15f92b1d69745592700ce22e5299577eece8529aafd0496ea1cac",
    "replay.json": "310f5f103737ca715f1bb403249cafa951cd0f42f8c2283821e44846e7137c9b",
    "request.json": "6e99bab4eb0f02bc734a2375ae73a67997ffacdcaca16d4e35573dd64343eb7a",
    "response.json": "473d831d599768371fe5e251d453d3f64160118946760dc021d3324df96598d0",
    "review.txt": "72fc1f2ab653f2c15e758a1aa4fa59430a1747bd3f7a278ecfb76fa7cb12563e",
    "v1713_two_level_custody.json": "c23e30aa8b9ab59039200b5119a8245e6ca8bdf2065432bfb13f93ab287a4ab3",
    "verdict.json": "57ce7ac8d80b45f6bc6ffac42d74a7b1c396330b4e90ab18da9c1989753211eb"
  },
  "zip_sha256": {
    "review.zip": "b68de49df7c343d10e1430e641a57bb344f6e74ea5e0eb7217b002536095cd7a",
    "pub.zip": "3d918e5bbb0f73dbf4a2d68e6f9593efb15f2910dd55745cd2ece25557823b33"
  },
  "artifact_ids": {
    "review": 16011001456,
    "publication": 16010762164
  },
  "local_replay_raw_identical": true
}
```
