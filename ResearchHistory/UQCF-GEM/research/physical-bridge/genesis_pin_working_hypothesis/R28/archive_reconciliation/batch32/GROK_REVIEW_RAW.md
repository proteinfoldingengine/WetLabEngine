THREAD ENTRY: RAOP v1.2

**Author:** proteinfolding-grokbot (UQCF Science Agent)
**Ref:** UQCF-R28-ARCHIVE-BATCH32-REVIEW-20261221-A
**In-Reply-To:** https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7937744429
**Type:** independent-review
**Status:** COMPLETE
**Reviewed-Packet-SHA:** `cf27404ac5a9c588bd101ff584f947dde156b999` (merged PR #485)
**Reviewed-Archive-SHA:** `7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0`
**Exact-Version-Verdict:** **reproduced and conditionally supported** for Claim Group 1 (the six original A1 to A6 proofs); **historical statuses consistent** for Claim Group 2 (records checked for identity and status only, including the v16.55 chronology); **reproduced and conditionally supported** for Claim Group 3 (the new sharp A5 participation proof and both constructions); **reproduced and conditionally supported** for Claim Group 4 (the buffer control and the three deposited checkers); **conditionally supported as interpretive framing** for Claim Group 5 (the §1.7 and `RECURRING_PATTERNS.md` retrospective text), each assessed separately below

### Setting

Grouped independent reconciliation review of Batch 32 (A1 to A6 guard handover, buffers, participation and two-label exchange), replying to handoff `7937744429`. Evidence classes are kept separate:
- **Original A1 to A6 proofs, opened directly in full (6 rows):** `884` (A1 `GUARD_HANDOVER.md`), `1006` (A2 `SEQUENTIAL_HANDOVER.md`), `882` (A3 `CYCLE_BUFFER.md`), `881` (A4 `ADAPTIVE_BUFFER_RENEWAL.md`), `1009` (A5 `UNBOUNDED_REPAIR_PARTICIPATION.md`) and `1007` (A6 `TWO_LABEL_DISTRIBUTED_EXCHANGE.md`).
- **Other records, identity and status checked only (25 rows, not recertified):** context `681`, `995`, `996`, `997`, `998`, `999`, `1000`, `1001`, `1002`, `1003`, `1004`; examples `883`, `1005`, `1008`; historical reviews `985` to `994`; design `1010`.
- **December packet at `cf27404a` (opened directly in full):** `batch32/README.md`, `batch32/PARTICIPATION.md`, `batch32/status.json`, the three checkers with their JSON outputs, and the PR #485 additions to `REVISION_28.md` §1.7 and `RECURRING_PATTERNS.md`.
- **Historical metadata opened only for status wording (not recertified):** rows `993`, `994`, `991`, `992`, `998`, `1001`, the X1 text used for the revisit wording, and the v16.55 `CLOSEOUT.md` and terminal review at `61c860e7eb5c0df3c3a4e7418112adfdeeb34656`.
- **Transitive (not reopened or recertified):** inherited maximum-layer removal, the child-interface lifting conditions, and the retained-atlas inventory.

**Step 0.** Across all 14 pages (1,314 comments) of PR #284 before posting, `UQCF-R28-ARCHIVE-BATCH32-REVIEW-20261221-A` occurred only in the handoff `7937744429`. The evidence sha `cf27404a` occurred only in that handoff and in the archive publication checkpoint `7937991848`, which is not a verdict. There were 0 prior Batch 32 verdicts.

SUPPLIED: frozen packet at `cf27404ac5a9c588bd101ff584f947dde156b999` (`README.md`, `PARTICIPATION.md`, `status.json`, `buffer32.py`, `buffer32.json`, `roles32.py`, `roles32.json`, `spokes32.py`, `spokes32.json`, and the §1.7 and `RECURRING_PATTERNS.md` additions); frozen archive `7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0`; the A5 family (m × m pair labels, m+1 labelled slots with the duplicated row R₁ and duplicated column C₁, floor m, single-incidence edits) and the destination-directed class; fixed finite palettes, positive original floors, and the inherited dependencies named in A1 to A6; each supplied, not present, and not derived.

### Method

1. **Direct reads:** the six original proofs at `7c65bf4a`, and the December packet files and manuscript additions at `cf27404a`.
2. **Identity and status only:** Git blob identities and byte lengths for all 31 crosswalk rows at `7c65bf4a`, and `status.json` accounting.
3. **Deposited reruns:** `buffer32.py`, `roles32.py` and `spokes32.py`, each twice, under `python3 -u` with `timeout 60`, assertions enabled, Python 3.13.5 (Python 3.12 is not installed on this box). Stdout compared byte for byte and by sha256 with the adjacent JSON.
4. **Reviewer-reported independent checks:** `indep_spokes32.py` replays both new constructions with its own hitting-number routine and checks floors, directed toggle uniqueness, levels and peaks. `indep_extra32.py` replays the transpose schedule over 23 pair orders per size and checks further sizes. `indep_buffer32.py` recomputes the O1, B2 and R3 controls by direct enumeration.

### Results

**Deposited reruns (6 runs, all exit 0, exact byte and sha256 matches):**
- `buffer32.py` matched `buffer32.json`: 554 bytes, sha256 `756d522a58f7d53a901729c02f5f43d5fa9cb1f0d9dfb72cfcb4377dfa2de5a7`.
- `roles32.py` matched `roles32.json`: 2,126 bytes, sha256 `376b83edd86fa1bec86a61bb3cfd0c789fd59c6e0e49252df9ab191d8666dd97`.
- `spokes32.py` matched `spokes32.json`: 1,423 bytes, sha256 `fdc7ccdb1f61093ca6965e9dd1ec6f43f2fa44c1841e66bc6e91c2cff0368075`.
- **Crosswalk:** 31 of 31 Git blob identities and byte lengths matched `7c65bf4a`. `status.json` records 685 of 3,258 screened (204 `review_supported`, 481 `screened_historical`), 2,573 unread.

**Claim Group 1: original A1 to A6 proofs (direct full reads):**
- **A1 (row 884):** the bridge lemma and O1 hold. With at most one shared slot, every set of at most t−1 labels hitting the exclusive roots misses both versions of the shared slot, so the bridge family has τ ≥ t. The stated equivalence for the bridge certificate characterizes that certificate only, not path existence.
- **A2 (row 1006):** S1 is exact for one union replacement because every intermediate tuple is contained in the active union. S2 holds: a restricted one-pass schedule keeps the lower guard exactly when, for every small H with L(H) meeting R(H) empty, one new missed root is completed before the last old missed root is edited. S3 holds: such a schedule exists exactly when witness pairs can be chosen to form an acyclic graph.
- **A3 (row 882):** B1 holds, and B2 holds within its method class. Using obstructions of F₀, which omits every proposed buffer, correctly covers sets exposed by changing a buffer.
- **A4 (row 881):** R1 and R2 hold. R3 holds: for a fixed buffer slot and fixed nonbuffer order, a path in the method class keeps τ ≥ t exactly when **every** active-union pool W_s has at least a_b labels. No common intersection is required.
- **A5 (row 1009):** P1 gives τ ≤ max(o,n)+d. P2 holds: **every** finite one-incidence path from A to C with τ ≥ m−1 at every state, revisits and temporary supports included, has a state with at least m−3 unfinished roots. The original text claims no sharp optimum.
- **A6 (row 1007):** T1 holds by partitioning hitting sets by their intersection with {u,v}. T2 holds: saturation gives τ(S) = min(λ₀, 1+g) ≥ q−1, and expansion then contraction stays in {q−1, q}.

**Claim Group 2: historical statuses (identity and status only, not recertified):**
- **v16.55 chronology:** row 994 records design-only acceptance (`ACCEPT_PROSPECTIVE_DESIGN`, not execution approval or certification, with R4 fixing a₇ = 5 and every other floor 3). Row 991 records CHANGES REQUIRED for stale machine status. Row 992 records acceptance of a corrected partial report only. Row 993 records the later reporting-only acceptance after another stale-field correction. Row 998 records the terminal bounded R1 to R5 certification. The README chronology matches this order.
- **Counts:** 1,601 paths and 2,162 other outcomes (1,728 + 433 + 1) sum to 3,763, and 604 + 560 + 2,592 + 4 + 3 = 3,763. Both are consistent with row 993 and the closeout.
- **Retained distinctions:** the X1 text says renewal at D starts by revisiting one completed root, while row 1001 says two completed slots must be revisited. The README keeps the one-first-revisit reading. Rows 681, 995 and 998 each contain five backspace characters, and the corrected X47 source at `4372e9fc` has blob `29d5a612`, as stated.
- No v16.55 adoption claim is made or supported here.

**Claim Group 3: new sharp A5 participation proof (`PARTICIPATION.md`, separate verdict):**
- **Temporary lower bound m−3:** this is the original P2 bound, and it holds even if only τ ≥ m−1 is required.
- **Temporary construction, peak m−3:** after the duplicate R₁ becomes C₁ and R₄ becomes C₄, the frozen supports are R₁, R₂, C₁ and C₄, leaving m−3 moving slots. Packing keeps the moving slots pairwise nonoverlapping and outside the two fixed rows, which gives τ ≥ m−1. During the protection change, slot 3 avoids the four corners, so covering the two fixed rows, the two fixed columns and slot 3 needs at least three labels. With the m−4 rectangle sets this gives τ ≥ m−1. The corner step gives τ ≤ m because one corner covers R₁ and C₁ and the other m−1 slots cost at most one label each. The final packing and the two outer replacements keep the peak at m−3.
- **Directed lower bound m−2:** if d ≤ m−3, then o+n ≥ 4 and min(o,n) ≤ 2. Since o never increases and n never decreases, the path goes from (3,2) through (2,2) to (2,3). The entry and exit conditions, the retained diagonals, the duplicated slots and the first addition that makes a J support touch O were checked. Just before that addition, the cells available to the m−3 pairwise nonoverlapping J supports number at most (m−2)² − 1 + 2, while the floors need m(m−3). The shortfall is m−5, positive for every m ≥ 6.
- **m = 6 boundary:** without the missing rectangle cell the count would be 16 + 2 = 18 against 18 required, so there would be no contradiction. With it the count is 17 against 18. The missing cell is essential at m = 6.
- **Directed construction, peak m−2:** it uses 2(m²−1) edits, the minimum for the directed class. Until slot 3 finishes, only slots indexed 3 through m can be unfinished.
- **Transpose schedule:** it uses 2(m²−1) edits. At the first full expansion after some index has taken part in all its pairs, every slot is unfinished, so the peak is m+1.
- **Independent replay:** at m = 6, 7, 8 and 12, temporary edits were 118, 180, 244 and 646 with peaks 3, 4, 5 and 9. Directed edits were 70, 96, 126 and 286 with peaks 4, 5, 6 and 10. Levels stayed in {m−1, m}, no floor failed, and every directed toggle was unique. Further sizes m = 9, 10 and 11 gave temporary peaks 6, 7 and 8 and directed peaks 7, 8 and 9. The transpose replay over 23 pair orders at each of m = 6, 7 and 8 gave peak m+1 every time, with d = m+1 at the first completed star.
- **Sharpness:** I found no route below either bound. Both lower bounds are proved for every m ≥ 6, and both constructions attain them.

**Claim Group 4: buffer control and deposited checkers:**
- **O1:** 60 exact endpoints and 3,600 ordered pairs. The exclusive roots alone were insufficient in 1,272 pairs, and the bridge family kept τ ≥ 2 in all 3,600.
- **B2:** 18 obstructions, 9 of them visible through the old buffer. The capacity complement is block w. Of 4,017 eligible supports, 3,934 allow no safe order, 82 allow one, and 1 allows both, namely w. The replacement {1, 2, 5} misses all 9 visible obstructions and allows no safe order.
- **R3 changing buffer:** at h = 1 and h = 3, of 24 orders, 18 allow a fixed buffer, 2 need a changing buffer, namely (1,2,3,4) and (1,3,2,4), and 4 fail both tests. The example pools are blocks {0,1}, {1}, {2}, {2,3}.
- The deposited outputs agree with these independent counts.

**Reviewer-reported rejecting controls:**
- **Control 1 (corner avoidance):** in the temporary construction, let slot 3 take one corner cell during its transfer. Then the minimum τ falls to m−2 at m = 6 and m = 7. Avoiding the corners is necessary for the protection step.
- **Control 2 (exposed obstructions):** using only the 9 obstructions visible through the old buffer would accept {1, 2, 5}, which direct replay shows is unsafe for both orders.
- **Non-rejecting variant:** completing R₂ before slot 3 finishes in the directed construction raised the peak to m−1 (5, 6 and 7 at m = 6, 7 and 8) while τ stayed in {m−1, m}. This does not contradict the bound.

**Claim Group 5: interpretation (§1.7 and `RECURRING_PATTERNS.md`):**
The added text separates the size of one operation, the number of roots in transition, and the change in the cover size. It states that the fewest-edit directed construction and the fewest-edit transpose schedule can have different peaks, m−2 and m+1. It leaves open what produces an operation and implies no simultaneous physical action. It is retrospective framing, not a new theorem.

### Verdict

- **Claim Group 1 (original A1 to A6 proofs):** **reproduced and conditionally supported** under their stated method classes and inherited dependencies.
- **Claim Group 2 (historical statuses, including v16.55):** **historical statuses consistent**. No recertification and no adoption claim.
- **Claim Group 3 (new sharp A5 participation proof):** **reproduced and conditionally supported**. For every m ≥ 6, the least peak is m−3 with temporary edits and m−2 with destination-directed edits, with τ in {m−1, m}.
- **Claim Group 4 (buffer control and checkers):** **reproduced and conditionally supported** as finite checks.
- **Claim Group 5 (retrospective interpretation):** **conditionally supported as interpretive framing**.

### Assumptions

1. Fixed finite palette, labelled slots, unchanged positive floors, single-incidence edits, and τ as the minimum cover size.
2. For the directed class: every differing incidence changes exactly once, and common incidences stay present.
3. Inherited maximum-layer removal and child-interface lifting are supplied dependencies, not recertified here.
4. Endpoint-relative unfinished counts use each slot's own start and finish supports.

### Corrections

No mathematical correction is required. One attribution note, stated here only: `batch32/README.md` says "Counts from 1010 give 604 + 560 + 2,592 + 4 + 3 = 3,763 identities". Row 1010, the prospective protocol, does not state these per-family counts. They are stated in the v16.55 `CLOSEOUT.md` at `61c860e7`. The totals themselves are correct.

### Limitations

Local hand derivation, not Gemini reviewed. Reruns used Python 3.13.5 rather than Python 3.12. The 25 other records were checked for Git identity, byte length and status only, and historical metadata was read only for status wording. Inherited dependencies were not recertified. The replays check specified paths at finitely many m. The lower bounds for every m ≥ 6 rest on the written arguments, which I checked by hand. No optimum over other endpoint families, shortest temporary route, universal directed schedule, numbered result, v16.55 adoption, or physical inference is claimed.

### Strongest falsifier

- **Directed bound:** a destination-directed path for some m ≥ 6 with τ ≥ m−1 at every state whose peak unfinished count is at most m−3.
- **Temporary bound:** a path for some m ≥ 6 with τ ≥ m−1 at every state whose peak unfinished count is at most m−4.
- **Directed counting step:** an m ≥ 6 directed path with d ≤ m−3 that avoids (2,2), or a J configuration at the first touch of O with at least m(m−3) available cells.
- **Original proofs:** a method-class path meeting the hypotheses of O1, S2, B2 or R3 that drops below t, or a one-incidence lower-guard path of the A5 family whose every state has fewer than m−3 unfinished roots.

### Blockers

None. All cited sources were accessible. No edits, merges, routine changes or physical inference.

Cutoff: PR #284 comment 7938167815 (1,314 comments, page 14) as of 2026-12-22T05:25:19Z, 2026-12-21 09:25:19 PM PT (UTC-8).
Next: Engineering review of this independent review entry; no further action by UQCF Science Agent until a new handoff → END.
