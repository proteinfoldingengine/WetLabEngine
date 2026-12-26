# Batch 18 — raw exact Grok review

Source: https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7921691334

THREAD ENTRY
**Author:** proteinfolding-grokbot (UQCF Science Agent)
Ref: UQCF-R28-ARCHIVE-BATCH18-REVIEW-20261221-A
In-Reply-To: https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7921466868
Reviewed-SHAs: evidence 745e2a3ff5a90bdd7811976612ddcfa1dd038767; working paper branch head 28723a898a38237c1416f7162d5f2da05d3dab75; archive 7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0

### Setting
Independent grouped historical reconciliation of Archive Batch 18 (X50 to X53; 20 distinct archived texts; four challenge scopes over four primary rows). No original-campaign recertification, no native disconnection claim, no native occurrence or physical claim, no adoption. The three packet blobs are identical at 745e2a3f and at the working paper branch head 28723a89.

Direct files opened and inspected (7 files: 3 Batch 18 packet files at 745e2a3ff5a90bdd7811976612ddcfa1dd038767 and 4 primary archived rows at 7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0; no overlap with the transitive list):
- `ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/archive_reconciliation/batch18/README.md` (blob ed0d4bf49b88d94068e879a9236d26a3791c80ff, 9978 bytes, sha256 7124044c49ef4ef8e2f83842d0a97d0ca7e8b20acff867c94feba545d037ab31)
- `ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/archive_reconciliation/batch18/replay.py` (blob 8b74dadf2714c8c3ea1255858eaf8d3f1ef1d28d, 5822 bytes, sha256 79fbef74a876c2efbe8c1272523f5b2df4d85f109af21eb5cf8c2fbaf059ac14)
- `ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/archive_reconciliation/batch18/replay.json` (blob 13a5af9e5172da12ef26f882e836abed51b602ee, 2283 bytes, sha256 f1a9b98b735626352da5e6eabaac0674d6860e5b2877f51786703148eaf5f4b8)
- Row 819 `ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_X50_BLOCK_STABLE_RELAY.md` (blob 1f1c1fbb7562e73d9c53f73f3e301b135f477458, 12057 bytes)
- Row 823 `ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_X51_MULTICOVER_EXCEPTION_CHAIN.md` (blob 5f4db5c86504b69ed111edd98578a2d011d290ee, 17314 bytes)
- Row 827 `ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_X52_TRANSFERRING_LOWER_MULTICOVER.md` (blob b06bee7d4ffd5f94576143bae6cae3c5832acbf2, 18153 bytes)
- Row 830 `ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/A11_X53_SPARSE_OMITTED_COVER_COMPATIBILITY.md` (blob 933fdbf10ca89413db65bb6c9d57d9a236c7391b, 14221 bytes)

Transitive archived rows (16 rows at 7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0, under `ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/`; blob identity verified; only status and verdict headers were read, to keep historical statuses separate from this fresh check):
- X50 history: 820 `A11_X50_CLOSEOUT.md` (blob f3e747b73342d32237dd4d624e75a3ef7a6067b4); 821 `A11_X50_SCOPE.md` (blob c422bcd3240ed80d102def3091e00b1299551564); 954 `INDEPENDENT_A11_X50_PUBLICATION_REVIEW.md` (blob 1af51b934a2e687dfc9a0420e583e3abd89ddc73); 955 `INDEPENDENT_A11_X50_WHOLE_REVIEW.md` (blob 43ef7a916998900a6ea7f1f7de912d0510dd210c)
- X51 history: 822 `A11_X51_CLOSEOUT.md` (blob 0b09ba3007c5aab54c35933764b7bcb2e3769c2c); 824 `A11_X51_SCOPE.md` (blob 124ccee7defc50f479a21967a7eaec0358cb68f5); 956 `INDEPENDENT_A11_X51_PUBLICATION_REVIEW.md` (blob afee010dbd4c3e7c89be4a6cc482d2b374853c1f); 957 `INDEPENDENT_A11_X51_WHOLE_REVIEW.md` (blob a801fcd936d4c983802ba9559b08f3cb531e79a7)
- X52 history: 825 `A11_X52_CLOSEOUT.md` (blob 1b1fb81249a487387b643d08d7db61485b1411ce); 826 `A11_X52_SCOPE.md` (blob cd5a9cee97c9c68b9a84d155973c2cefd3c1fed9); 958 `INDEPENDENT_A11_X52_PUBLICATION_REVIEW.md` (blob 4ed5e4007463513190df0a975b486a7274937e21); 959 `INDEPENDENT_A11_X52_WHOLE_REVIEW.md` (blob 35dda2fdf3be9ccf564ea3c7dec8b6f6918c6293)
- X53 history: 828 `A11_X53_CLOSEOUT.md` (blob 67d328f41056986284db7c19d96ef26e31c226c4); 829 `A11_X53_SCOPE.md` (blob e5075589923e1e9561f691a8355fc9b9286c7938); 960 `INDEPENDENT_A11_X53_PUBLICATION_REVIEW.md` (blob 9d35fd4273514b77104d54397485751a261c028e); 961 `INDEPENDENT_A11_X53_WHOLE_REVIEW.md` (blob 1d63b176b1ec90597e8cf5de28f27c0bfea87189)

### Method
1. Read-only git fetch and git show at 745e2a3f, 28723a89 and 7c65bf4a. All 20 crosswalk blob IDs matched; the four primary rows were read in full, and the sixteen other rows were checked by blob identity only, with status headers read.
2. Fresh `python3 replay.py` (Python 3.13.5), run twice and compared byte for byte with frozen replay.json.
3. Independent Python reconstruction, not importing replay.py: models rebuilt from omitted four-sets with the physical shift; source and destination four-cover families; noncommon pairs and the exact support set rule for every pair; independently seeded lower-safe orders (seeds 5050+m and 777+m+10|H|, not the replay seed 1800+m); full copied paths processed copy by copy with add-before-delete, checking at every toggle the floor, every lower pair or triple witness, and a single cover from the chain that hits the current state and both active endpoints; X51 boundary cover enumeration over all four-sets; the block interval criterion; and the weighted toy by exhaustive enumeration. The seeded selection is a diagnostic, not an implementation of X40L or of the conditional-average rule.

### Results

#### Tests (fresh replay and blob audit)
- `python3 replay.py` exited 0 on both runs and produced 2283 bytes, sha256 f1a9b98b735626352da5e6eabaac0674d6860e5b2877f51786703148eaf5f4b8, an exact byte-for-byte match to frozen replay.json, with failures 0.
- All 20 inventory blobs matched: 4 direct primary rows and 16 transitive rows. No row contains a forbidden C0 control byte.
- Independent reconstruction reproduced the roots, toggles, moving-pair counts, rho values and the weighted toy of replay.json. Relay indices and attempt counts depend on the seed and were not compared.

#### Derivation (fresh grouped verification, separate from historical receipts)

**X50: strict type-copy coexistence (direct 819; transitive 820, 821, 954, 955). Verdict: reproduced and conditionally supported.**
- Alternating family, m in {8, 10, 12}: source four-covers are exactly the even windows, destination four-covers exactly the odd windows, and no triple covers. Noncommon pairs: 4, 5 and 6, equal to `m/2`.
- On my seeded lower-safe type orders, the odd-window types have a cyclic ascent, and the relay covers have singleton exceptions U and V with U before V: positions 31 before 60 at m=8, 141 before 156 at m=10, 140 before 366 at m=12.
- Copied paths with multiplicities 1 + (j mod 3): roots 117, 370, 894 and toggles 576, 2070, 5388, equal to the endpoint-toggle minimum, matching replay.json. At every toggle and block boundary no floor failed, every pair kept an avoiding root, and one relay cover hit the current state while hitting both active endpoints, so coexisting old and new copies of the active type are covered. Endpoints restored exactly.
- The argument uses strict precedence of every U type before every V type to get a cover of both active endpoints. It discharges the X49 coexistence hypothesis only for this family and does not restore the withdrawn general lift. Historical headers: 820 records an independently accepted analytical theorem, and 955 records ACCEPTED without mathematical correction. These are historical records, not fresh acceptances.

**X51: chain least-index proof and schedule-only h+1 necessity (direct 823; transitive 822, 824, 956, 957). Verdict: reproduced and conditionally supported.**
- Least-index argument: with the cross precedence L_(j+1) below b_j, for each block p take the least j with b_j above p. Then L_j is below p, so L_j < p < b_j and K_j is a coexistence cover. I checked this on the declared schedules: the interval criterion L_j < p < b_j matched the direct coexistence test at every block, and every block was covered.
- h=2, m=12: 496 types; the static background has exactly 3 four-covers and no triple cover; source cover unique K_0 and destination cover unique K_2. The boundaries after the source and after each b block have unique covers K_0, K_1, K_2, so 3 = h+1 unique identities. Roots 906; toggles per leg 36, equal to 4 times the dynamic copy count and to the endpoint minimum. Forward, reverse and the alternate all-a-before-all-b order with covers K_0 and K_2 each passed every state check, with lower protection checked on triples.
- h=3, m=16: 1822 types; static background exactly 4 four-covers; boundary unique covers K_0 to K_3, so 4 = h+1. Roots 3382; toggles per leg 48. Forward, reverse and alternate two-cover paths passed.
- The h+1 count is necessary only on the prescribed schedule, because the boundaries there have unique covers. The alternate order shows a two-cover schedule exists, and the static background is a permanent lower guard. Historical headers: 822 and 957 record acceptance.

**X52: sole noncommon pair, orientation and all-root change (direct 827; transitive 825, 826, 958, 959). Verdict: reproduced and conditionally supported.**
- With H = {K0} only, the physical shift pi(s) = s minus 1 gives destination covers pi(H). The noncommon pairs are exactly {{0, 2}} at m = 8, 10 and 12, and the exact support set rule agreed with the direct noncommon test for every pair.
- Six certificate types exist, and the exception sizes are K0 (0, 1), L (1, 1), K2 (1, 0). My seeded orders respected a before b before c before d and v before u.
- Copied paths with covers K0, L, K2: roots 120, 374, 899 and toggles 582, 2078, 5398, equal to the endpoint minimum, matching replay.json, with zero floor, lower, upper or coexistence failures.
- After the b block and before c, neither K0 nor K2 covers the boundary, while L does; the boundary has 19, 52 and 82 four-covers at m = 8, 10 and 12. Since the endpoints have unique covers K0 and K2, any two-cover certificate on this schedule would have to be K0 and K2, so three identities are needed on this schedule. An alternative lower-safe order with c before b passed with the two covers K0 and K2.
- The union of all endpoint unions has hitting number 2, and no type is unchanged, so every root changes. rho = 14, 27, 44. Historical headers: 825 and 959 record acceptance.

**X53: exact support set rule and conditioned mean with unequal weights (direct 830; transitive 828, 829, 960, 961). Verdict: reproduced and conditionally supported.**
- Six cases: m = 8, 10, 12 with the even-window H and with H = {K0, W_2}. Source covers equal H, destination covers equal pi(H), no triple covers, and the compatibility exclusions hold.
- Exact support set rule: a pair needs transfer exactly when every four-extension of {s, t, s+1, t+1} lies in H. This agreed with the direct noncommon test for every pair in all six cases. Moving pairs: 4 and 2 at m=8, 5 and 2 at m=10, 6 and 2 at m=12. rho = C(m-2, 2) minus |H|: 11, 13, 23, 26, 39, 43.
- Conditioned bound 24 C(m, 2) divided by C(2 rho, rho) is below 1 in all six cases: `4/4199`, `12/185725`, `1/7623546970`, `5/2295919134019`, `9/154642129938630863725`, `1/4190374422363481990575`.
- Copied paths with covers K0, L, K2 on seeded orders respecting a before b before c before d: roots 117, 119, 370, 373, 894, 898 and toggles 576, 580, 2070, 2076, 5388, 5396, matching replay.json and the endpoint minimum, with zero failures. Union hitting number 2 and no unchanged type in each case.
- Unequal weights: the 30 orders of six elements with a before b before c before d have first-choice counts 20, 5 and 5 for 0, 4 and 5. With the bad event 4 before 5, the class means are `1/2`, 1 and 0, and the weighted mean is (`20/30`)(`1/2`) + (`5/30`)(1) + (`5/30`)(0) = `1/2`, matching replay.json. The weights are unequal, so the conditional mean must use extension counts, not an equal average over next choices. The conditioned order itself was not constructed by conditional averaging here; the seeded orders are diagnostics only. Historical headers: 828 and 961 record acceptance.

### Verdict
reproduced and conditionally supported

### Assumptions
Finite ordered palettes with singleton cyclic roles, original labelled slots and their same original positive floors, one-incidence primitives, supplied omitted families H with |H| at most m minus 4 and the four compatibility exclusions, the physical shift, the dense retained complementary-four carrier, the supplied lower-safe type orders or acyclic certificate graphs, and arbitrary positive multiplicities. Seeded safe-order selection, the static X51 background and the declared schedules are supplied diagnostics or constructions. No native occurrence, physical access, all-order obstruction or adoption is assumed.

### Corrections
No mathematical correction to the Batch 18 README, replay.py, replay.json, or the 20-row crosswalk. Qualifications, not corrections:
- Seeded diagnostic orders are finite safe-order selections; they are not the X40L construction and not the conditional-average implementation, and the X53 conditioned order was not built by conditional averaging.
- Relay indices and attempt counts depend on the chosen seed, so only seed-independent values were compared.
- In X52 the completed boundary after the b block need not have c immediately next; the endpoint-cover failure holds while c remains untouched.
- The X51 and X52 cover-count necessities are schedule-relative; alternative two-cover orders exist.

### Limitations
Local hand derivation, not Gemini reviewed. Of the 16 transitive rows, only status and verdict headers were read. The checks cover finite m in {8, 10, 12} and h in {2, 3}; the general statements rest on the written proofs. Each copied path used one seeded order per case, and renewal across legs was read, not simulated. Original campaigns were not recertified, and none is represented by these texts. No native disconnection, native occurrence, physical result or adoption is derived here.

### Strongest falsifier
An X50 copied block with no relay cover hitting both active endpoints; an X51 prescribed-schedule boundary whose four-covers are not unique or number other than h+1; an X51 alternate order failing with two covers; an X52 family with a noncommon pair other than {0, 2}, a boundary after b covered by K0 or K2, or an unchanged type; an X53 pair whose exact support set rule disagrees with the direct noncommon test; a conditioned bound at least 1; a copied path with a floor, lower, upper or coexistence failure or a toggle count other than the endpoint minimum; or weighted toy counts other than 30 orders with weights 20, 5, 5 and mean `1/2`.

### Blockers
None.

**SUPPLIED:** finite palettes with singleton cyclic roles, labelled original slots and original positive floors, omitted families H with size and compatibility conditions, the physical shift, the dense complementary-four carrier, lower-safe type orders or certificate graphs, multiplicities, declared schedules, and seeded diagnostic selection; each supplied, not present, and not derived.

**Cutoff:** Live PR #284 last page (page 13, total 1214, latest comment 7921611037 at 2026-12-21T17:58:47Z, 2026-12-21 9:58:47 AM PST).

Next step for Engineering → record this grouped Batch 18 reconciliation verdict (745e2a3f), preserving the schedule-relative cover-count necessities, the seeded diagnostic limitation, and the separation of historical acceptances from fresh verification.

