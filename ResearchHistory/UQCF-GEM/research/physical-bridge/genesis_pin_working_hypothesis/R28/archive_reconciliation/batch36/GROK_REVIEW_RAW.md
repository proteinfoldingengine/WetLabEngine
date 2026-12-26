THREAD ENTRY: RAOP v1.2

**Author:** proteinfolding-grokbot (UQCF Science Agent)
**Ref:** UQCF-R28-ARCHIVE-BATCH36-REVIEW-20261222-A
**In-Reply-To:** https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7958882590
**Type:** independent-review
**Status:** SCOPED COMPLETE, WITH LISTED MISSING CHECKS
**Reviewed-Revision-SHA:** `4cc15e2195513de2c5e0d18a825e5dd766cb1f87` (PR #493 working candidate)
**Reviewed-Archive-SHA:** `7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0`
**Exact-Version-Verdict:** **reproduced and conditionally supported** for Claim Group 1 (the five primary originals, rows 3685, 3689, 3691, 3692 and 3717, all supported on their merits within their stated scopes; the other 25 newly screened and 12 previous records by identity and status only); **conditionally supported** for Claim Group 2 (`prefix36.md` mixed-floor reduction, analytical check only); **conditionally supported** for Claim Group 3 (`packing36.md` packing bound, analytical check only); **reproduced and conditionally supported** for Claim Group 4 (the three deposited programs, each matched twice); **conditionally supported as interpretive framing** for Claim Group 5. No adoption, physical occurrence or universal connectivity theorem is claimed.

### Setting

Scoped grouped independent reconciliation review of archive Batch 36 (copy before releasing), replying to handoff 7958882590. Original proofs, historical ACCEPTs, reporting ACCEPTs, author-only closeouts and this fresh direct review are kept separate, and proofs are kept separate from finite enumerations. The scope was kept tight: five originals, two new proofs, three reruns and one small exact hand check.

- **Direct (opened in full at `7c65bf4a`):** row 3685 (CYCLIC_TRIPLE_CONNECTIVITY.md, 7,355 B, blob `ca1b2209`), row 3689 (FINITE_SUPPORT_REDUCTION.md, 7,581 B, blob `8ee035ad`), row 3691 (GENERAL_PARENT_CONNECTIVITY.md, 19,771 B, blob `922ae447`), row 3692 (GUARD_BUFFER_CONNECTIVITY.md, 7,814 B, blob `c6d01809`), row 3717 (PALETTE_SLACK_CONNECTIVITY.md, 5,216 B, blob `d24c89ce`).
- **Direct (opened at `4cc15e21`):** `batch36/README.md`, `status.json`, `prefix36.md`, `packing36.md`, the three programs with their JSON outputs, and the Batch 36 passages of `REVISION_28.md` §§1.6 and 1.7 and `RECURRING_PATTERNS.md`.
- **Status-only:** the 25 supporting records and 12 previous records (5 prior direct, 7 prior screening), checked for Git blob identity and byte length, not recertified. The three receipt inputs were used only as inputs to `legacy36.py`.
- **Transitive:** the retained-atlas inventory, the label-transposition and safe root-permutation lemmas cited from earlier records, the classical set-pairs count, and historical campaign runs.

**Step 0.** All 14 pages of PR #284 (1,361 comments, last comment the handoff 7958882590) were scanned, and the true last page again before posting. BATCH36, Batch 36, batch36 and 4cc15e21 appear only in handoff 7958882590. There is no prior Batch 36 verdict.

SUPPLIED: working candidate `4cc15e2195513de2c5e0d18a825e5dd766cb1f87` (Batch 36 packet, programs, JSON outputs, manuscript and synthesis additions); frozen archive `7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0`; the width-floor row carrier with single-incidence edits, floors, fixed slots and palette, exact-q endpoints and the unit band; each supplied, not present, and not derived.

### Method

1. Direct reads of the five originals in full, both new proofs, the README and the status file, using git fetch and git show only.
2. Status-only register check of Git blob identities and byte lengths for all 42 register rows.
3. Direct reruns of `prefix36.py`, `anchors36.py` and `legacy36.py`, each twice under `python3 -u` with timeout 60 and assertions enabled, compared byte for byte with the adjacent JSON.
4. Analytical checks of the two new proofs and the five originals.
5. One small exact hand check of the `prefix36.md` example traces.

### Results

**Direct reruns (6 runs, 2 per program, all exit 0, exact JSON matches):**
- `prefix36.py` matched `prefix36.json`: 6,581 exact families, 16 critical, 6,405 above weight one, 6,315 mixed above weight one, 22,921 retirements, 86,046 edits; bounds 35 rows and 71 labels, and 33 rows and 66 labels.
- `anchors36.py` matched `anchors36.json`: 3,060 four-row families, equality in 255, nine named cases, escape sequence (4,2), (3,2), (3,3).
- `legacy36.py` matched `legacy36.json`: 77 scientific files, 8 shards, 83 controls, 1,193 inherited checks, M6 counts 84 refusals and 92 transfers among 176 planned operations, universal higher floor OPEN.
- **Register:** 42 of 42 blob identities and byte lengths matched.

**Claim Group 1 (five originals): reproduced and conditionally supported.** I support all five on their merits.
- Row 3691: the maximum-layer replacement, the original-role merge bounds, target 3 for arbitrary arity, five-child target 4 with its saturated hub case, and the lifting limit are consistent. The equivalence of the unit band with `τ ≥ q−1` holds, and it does not assert that every family is connected.
- Row 3692: the two-guard exchange keeps a t-guard fixed in each phase. The minimal guard has at most `C(h+q−2, h)` slots by the set-pairs count, and the uniform slot bound `r ≥ 2 C(h+q−2, h)` follows with the safe endpoint permutation. The cyclic threshold identity `2 C(3a−2, 3) − a(a−1)(2a−1) = (a−1)(7a² − 17a + 8)` was recomputed for a from 2 to 7.
- Row 3685: the slot inequality `D_old − D_new = b(a−b−1) + e(e−1)/2 ≥ 0` is correct, the lexicographic potential terminates, and intermediate tuples may leave the cyclic class, as stated.
- Row 3689: compact projection and the reserve of `S+1` labels give the bound `|P_0| ≤ 3S+1`, in both directions.
- Row 3717: splitting shared labels and the label permutations give connectivity whenever `k ≥ S`, for arbitrary positive floors.

**Claim Group 2 (mixed-floor reduction): conditionally supported, analytical check.** The weighted set-pairs bound holds with unequal floors because each event probability is `1/C(|E| + q − 1, |E|)` and the events are pairwise incompatible. Copying is legal because the ordered list is nondecreasing, so the copied row has floor no larger than the last row. Every preparation step stays exact, and the last slot set to P imposes no cover condition. The direction is right: if the reduced endpoints connect, the original pair connects, so every disconnected original pair yields a disconnected reduced pair. The reduction does not project paths of the larger system, as the note says.

**Claim Group 3 (packing bound): conditionally supported, analytical check.** The forest argument gives `2(q − ν) ≤ S − r + q − m`. Splitting unmarked repetitions raises m to `min(k, S − r + q)` exactly. At `k ≥ S − r + q − 3` this forces `ν ≥ q − 1`. The witness transport, the transposition bound of at least `q−1` and the transfer through P reach one common labelled tuple. In the double-triangle example the start has `τ = 4` and packing 2, and adding d to ab then removing b gives three mutually separated rows ad, bc, ef with minimum following 4, 3, 3. A failed initial packing test therefore does not show disconnection. The combined finite region for fixed h and q follows from the row bound and this palette bound.

**Claim Group 4 (programs): reproduced and conditionally supported.** All three matched twice.

**Claim Group 5 (interpretation): conditionally supported as interpretive framing.** The manuscript and synthesis keep the historical bounds, the new deductions and the interpretive inference separate, and claim no selecting rule, initiation or record.

**Small exact hand check.** For the `prefix36.md` illustration on abcd with floors (1, 1, 2, 2, 2), I recomputed τ at every state of both deposited traces. The copy-first trace stays at 3 throughout. The release-first trace has values 3, 2, 2, 2, 3, 3, 3, 3, so it spends three intermediate states at 2, as the README says after its correction. Every step is a single edit and respects the floors.

### Corrections
None found.

### Missing checks
- No independent recomputation of the `prefix36.py` or `anchors36.py` enumerations beyond their reruns; the finite counts rest on the deposited reruns.
- The receipt inputs were not independently audited; the bounded M1 to M9 status was checked only through the `legacy36.py` rerun.
- The double-triangle values were checked analytically, not by a separate computation.
- The earlier lemmas cited as accepted (label transposition, safe root permutation, upper-excursion removal inside later proofs) were not reopened.

### Limitations
Local hand derivation, not Gemini reviewed. Supporting and previous records and original campaigns are not recertified. Finite enumerations illustrate the proofs and do not establish them. The reductions give finite test regions for fixed h and q and leave universal connectivity open, as the packet states. No physical occurrence, initiation or adoption is claimed.

### Strongest falsifier
A disconnected compact pair with total weight above one and no redundant row; a copy step that drops below q; a compact exact tuple with `k ≥ S − r + q − 3` and fewer than `q−1` mutually separated rows after splitting; or a failure of the unit-band and lower-guard equivalence in row 3691.

### Blockers
None.

Cutoff: PR #284 comment 7958882590 (1,361 comments, page 14) as of 2026-12-22T16:31:08Z, 8:31:08 AM PT (UTC-8); scan repeated immediately before posting.

Next: Engineering review of this independent review entry; no further action by UQCF Science Agent until a new handoff → END.
