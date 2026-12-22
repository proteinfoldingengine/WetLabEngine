# UQCF Science Agent · Batch 41

22 December 2026. Transcription of the final browser reply. List spacing and rendered mathematical notation are normalized for Markdown. The review applies to [the submitted packet](https://github.com/proteinfoldingengine/WetLabEngine/tree/b9c3e6aa5135b38a324173b497f8638602a1c8c0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/archive_reconciliation/batch41). The coordinator’s [clarifications and explicit controls](controls.md) are separate.

---

Batch 41 (PR #502 at b9c3e6aa): reproduced and conditionally supported, overall and in each of the four claim groups. I found no counterexample, overclaim or historical misattribution. Nothing was posted, edited or merged on GitHub.

Original rows read in full (archive 7c65bf4a):

- 1543, analytical_repair/CORRECTIONS.md
- 1547, FINAL_READBACK.md
- 1591, center_access_growth/RESULT.md
- 1597, center_growth_law_screen/RESULT.md
- 1726, covariant_outcome_register/RESULT.md
- 1733, covariant_refinement_boundary/RESULT.md

The other 31 batch rows were checked by blob, sha256, byte length and status only, not read: 1541, 1542, 1544, 1545, 1546, 1548 to 1552, 1585 to 1590, 1592 to 1596, and 1722 to 1725 and 1727 to 1732. All 37 match the batch's source and status files. No rows were used only as excerpts.

What I ran (60-second limit, all passed):

- Batch scripts: replay_k10.py, centers41.py and packets41.py matched their stored JSON byte for byte. check_rotation41.py also passed.
- October repair scripts at f62afaeb: producer.py and independent.py matched the archived certificate byte for byte. test_verification.py passed 10 of 10.

What I derived myself (pure Fraction, 73 of 73 exact checks):

- K10 scope correction: row 1733 allows multiplicity spaces, and the full-space swap proof only works when $A = B(H)$. At $A = M_2\otimes I_2$, the states $|00\rangle$ and $(|01\rangle+|10\rangle)/\sqrt2$ give central laws (1,0) and (1/2,1/2), so TV = 1/2, and the swap breaks the algebra. So "pure pairs are always blind" needs the no-multiplicity scope, which is exactly the proposed correction. This is consistent with Proposition 3 and the covariant bound in row 1726.
- Fixed-reference family: on $\mathbb{C}^2\otimes\mathbb{C}^3$, I proved symbolically for every real θ that:
  - the pair stays orthonormal
  - the restricted mean stays at diag(3/4, 1/4)
  - $D_A = 1/2$
  - $TV(\theta) = |\cos 2\theta|/2$, which sweeps continuously from 1/2 down to 0
- Qubit purity criterion: $TV = |\mathrm{Tr}\,s_0^2 - \mathrm{Tr}\,s_1^2|/(2g)$ holds for g > 0. When g = 0, TV = 0 exactly.
- Center-access identity: $TV_{\text{fine}} - TV_{\text{coarse}} = \sum_z \min(P_z, N_z)$ holds across all 55,125 proper refinements of the 35 quarter-grid laws:
  - 31,360 with a strict gain
  - 23,765 with no gain

Rejecting controls (exact):

- B41-1, qutrit: two orthogonal pure states on $\mathbb{C}^3\otimes\mathbb{C}^3$ both have restricted purity 1/2, yet the mean has three distinct eigenvalues (7/12, 1/3, 1/12) and TV = 1/3. So the equal-purity criterion is qubit-only, which matches the disclaimer in access.md.
- B41-2: p = (1/2, 1/4, 1/4, 0) and q = (0, 0, 1/2, 1/2), refined from two atoms to four, keep TV at 3/4. So finer partitions don't guarantee a gain, and keeping the center doesn't justify access by itself.

Provenance notes:

- Batch 41 claims no priority for the December deductions.
- It discloses same-lineage reviews, including two byte-identical historical Gemini review texts (sha256 76a5bf2b) that count as one piece of reasoning.
- It records the row 1591 C1 and row 1597 §3.1 and §3.4 wording fixes correctly.

Incomplete:

- The 31 non-priority rows were verified only by blob, not read in full.
- The October run's 527 inherited tests and 35 infrastructure tests weren't rerun. replay.md discloses this.

Status unchanged: native bridge NOT_DERIVED; physical result Not claimed; scientific_breakthrough false. SUPPLIED→DERIVED: none.
