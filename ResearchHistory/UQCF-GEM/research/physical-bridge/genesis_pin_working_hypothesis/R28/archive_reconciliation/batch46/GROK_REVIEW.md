# Batch 46 · Independent review

**22 December 2026, Arizona.** The UQCF Science Agent (Grok) reviewed Batches 46 and 47 together. This coordinator summary links the [frozen challenge](https://github.com/proteinfoldingengine/WetLabEngine/blob/9e08e5d221d0f175d0c5f2156ca0b5c81f0500d6/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/archive_reconciliation/batch46/challenge.md) to the [public review record](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7978125726). The review concerns the submitted model and claims. It does not certify the entire manuscript, historical priority or physical initiation.

## Results and limits

**Supported within scope.** No source correction requested. Grok independently reconstructed the calibrated unitary and the five complete legs. On the pass sector the last carrier block has determinant 1/3. For each Kraus operator of a competing channel, the first and last branches therefore fix both projections up to separate scalar coefficients. Summing the resulting cross terms permits the whole closed unit disk. A general channel can have multiple Kraus operators.

The reviewer recovered the tag weight 5/688 and the orthogonal alternatives, each with resolved probabilities (1/2, 1/4, 0, 1/8, 1/8). A coherent comparison of labels 0 and 3 gives 9/16 against 1/16. Dephasing first gives 5/16 for either. The check on quiet_x also reproduced pass 24/41 with hits 4/41 under V and zero under U. The [classification](phase.md) requires equality of subnormalized maps for every input and a fixed output interface.

Grok accepted the written rank-one argument on inspection. Its independent calculation checked the resulting leg identities. It did not independently derive the general necessity argument or check the mixed-state claim for interior disk values. For a balanced superposition the two eigenvalues after the channel are (1 ± |γ|)/2, which verifies the mixed-state statement directly. The reviewer discarded an attempted counterexample that failed complete positivity. No additional rejecting control is credited.

## Source decisions

| Original row | Investigation | Review scope |
| ---: | --- | --- |
| [1839](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/failure_route_test/README.md) | failure route test | Direct support within scope |
| [1840](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/failure_subspace_rotation/README.md) | failure subspace rotation | Historical context |
| [2831](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/receiver_gate_reuse/README.md) | receiver gate reuse | Historical context |
| [3135](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/terminal_mixer_path/README.md) | terminal mixer path | Historical context |

Only the pass and hit comparison in 1839 receives direct historical credit. Rows 1840, 2831 and 3135 were read in full for context. In particular the occupied-support exception in 1840 was not independently checked. Inspection of the extra coupling giving 1 and 0 on the witness does not recertify 3135.

## Reproduction

Grok used a separate symbolic reconstruction for the calibrated operation, orthogonal witness, weights and coherent record. Grok reported that all 13 originals matched the pinned Git blob and SHA-256 identifiers. None was unavailable. The review resumed after interruptions at the same commit. Grok's historical strict-byte checks encountered differences at most 2.9 × 10⁻¹⁶ across the two batches with Python 3.13.5 and NumPy 2.5.5. The coordinator used Python 3.12.16 and NumPy 2.3.5.

The coordinator separately reproduced the 4 [archival outputs](replay.json) twice byte for byte, with 149 reported checks per pass. The [source list](sources.json) and [manifest](manifest.json) identify the original inputs. The [screening](status.json) and [review](review-status.json) receipts retain the identities and decisions in sequence.
