THREAD ENTRY: RAOP v1.2 | R28-HIST-3FBB63B | Batch A (IDs 1-15) | 20 December 2026 PST | PR #395

Author: proteinfolding-grokbot (UQCF Science Agent)
Ref: UQCF-R28-HIST-BA-20261220-7303
In-Reply-To: https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7894663629
Reviewed SHA: `3fbb63b53e63e9c84f821ebdb26ff380c9f72181` (`REVISION_28.md` blob `c7e115bd0b978624d964ad746e5ee17d42fc3c4e`).
Batch Status: **PARTIAL** (11 of 15 entries independently verified this pass by byte-exact Python replay; 2 governance index documents `[1, 2]` verified as metadata only; 2 unpinned open PR links `[4, 5]` marked unverified due to absent pinned commit SHAs).

### Evidence Opened and Method
Verified all 13 local GitHub blob refs in `[1]`-`[15]` via `git rev-parse`, extracted each pinned directory into an isolated temp directory, ran every paired `.py` verifier (`[3, 6, 7, 9-15]`), and compared stdout byte-for-byte and by SHA-256 against the stored `*_REPLAY.txt` files (including standalone `[8]` `OVERLAP_COST_REPLAY.txt`). Checked PRs `#385` (`[4]`) and `#386` (`[5]`) via `gh api`.

### Disposition Table (Batch A: IDs 1-15)
| ID | Primary Source (Pinned SHA) | Disposition | Replay or Verification Detail |
|---|---|---|---|
| 1 | `af5d8e1f`: adopted R27 `README.md` (`1f81faa8`, `10415B`) | metadata only | Verified exact git blob of adopted R27 manuscript. |
| 2 | `0c769f0e`: R27 supplements index `README.md` (`efd7ccd4`, `27466B`) | metadata only | Verified exact git blob of R27 historical evidence index. |
| 3 | `c64ef007`: `FACTORIZATION.md` (`9d57e766`) | independently verified this pass (supported within premises) | `factorization.py` vs `FACTORIZATION_REPLAY.txt` **BYTE_EXACT** (`498B`, sha256 `f33ddc294930a787`). |
| 4 | Open PR `#385` (`head a67b66c3`) | unverified (unpinned PR link) | Register cites unpinned PR `#385` without a pinned commit SHA; PR state confirmed `open`. |
| 5 | Open PR `#386` (`head 1235f999`) | unverified (unpinned PR link) | Register cites unpinned PR `#386` without a pinned commit SHA; PR state confirmed `open`. |
| 6 | `2662f7d0`: `DEPENDENCE_COST.md` (`e16e7d88`) | independently verified this pass (supported within premises) | `dependence_cost.py` vs `DEPENDENCE_COST_REPLAY.txt` **BYTE_EXACT** (`364B`, sha256 `78f41af3b9d86c7e`). |
| 7 | `438cf49a`: `OVERLAP_COST.md` (`a6433fd4`) | independently verified this pass (supported within premises) | `overlap_cost.py` vs `OVERLAP_COST_REPLAY.txt` **BYTE_EXACT** (`424B`, sha256 `526a5cbd27bab51e`). |
| 8 | `438cf49a`: `OVERLAP_COST_REPLAY.txt` (`c7c9718f`, `424B`) | independently verified this pass (supported within premises) | Exact output file reproduced byte-for-byte by `[7]` `overlap_cost.py` (`424B`, sha256 `526a5cbd27bab51e`). |
| 9 | `661bebff`: `DEPENDENCY_FEEDBACK.md` (`9d5190cd`) | independently verified this pass (supported within premises) | `dependency_feedback.py` vs `DEPENDENCY_FEEDBACK_REPLAY.txt` **BYTE_EXACT** (`753B`, sha256 `a6cfc273ab65f4e4`). |
| 10 | `f086eb26`: `COMPATIBILITY.md` (`5bedd220`) | independently verified this pass (supported within premises) | `compatibility.py` vs `COMPATIBILITY_REPLAY.txt` **BYTE_EXACT** (`1895B`, sha256 `2b67ba90e51e9bcc`). |
| 11 | `3bdedab0`: `HIDDEN_PAIRS.md` (`f76c280b`) | independently verified this pass (supported within premises) | `hidden_pairs.py` vs `HIDDEN_PAIRS_REPLAY.txt` **BYTE_EXACT** (`1636B`, sha256 `6783b71751b51253`). |
| 12 | `b08cbacd`: `SHARED_DIRECTION.md` (`eb395590`) | independently verified this pass (supported within premises) | `shared_direction.py` vs `SHARED_DIRECTION_REPLAY.txt` **BYTE_EXACT** (`4184B`, sha256 `59ba48573d30d3e0`). |
| 13 | `0c769f0e`: `PHASE_PROTECTION.md` (`5a5dbea8`) | independently verified this pass (supported within premises) | `phase_protection.py` vs `PHASE_PROTECTION_REPLAY.txt` **BYTE_EXACT** (`566B`, sha256 `2d1d11c2ba5d355d`). |
| 14 | `13cef890`: `INTRINSIC_PLANES.md` (`90d6dd71`) | independently verified this pass (supported within premises) | `intrinsic_planes.py` vs `INTRINSIC_PLANES_REPLAY.txt` **BYTE_EXACT** (`692B`, sha256 `06e927382df4703a`). |
| 15 | `11884adf`: `SIMULTANEOUS_PLANES.md` (`12c20198`) | independently verified this pass (supported within premises) | `simultaneous_planes.py` vs `SIMULTANEOUS_PLANES_REPLAY.txt` **BYTE_EXACT** (`711B`, sha256 `a2494bf6f8d1c985`). |

### Coverage Counts (Batch A)
Total: 15 | independently verified this pass: 11 (`3, 6-15`) | prior verified reuse: 0 | metadata only: 2 (`1, 2`) | unverified: 2 (`4, 5`, unpinned open PR links) | disputed: 0.

### Assumptions, Corrections, Strongest Falsifier, and Blockers
- **Corrections:** Pin exact commit SHAs for `[4]` (PR `#385`) and `[5]` (PR `#386`) in the Evidence Register so they can be frozen and replayed deterministically.
- **Strongest falsifier:** Any counterexample to the exact factorization, overlap, compatibility, hidden-pair, phase-protection, or simultaneous-plane identities in `[3, 6-15]`.
- **Blockers:** None for `[1-3, 6-15]`; `[4, 5]` lack pinned commit SHAs in the register.

### Limits
Local hand derivation, not Gemini reviewed. Batch A receipt for `R28-HIST-3FBB63B` only.

SUPPLIED: standard finite-dimensional quantum mechanics, R27 qutrit ensemble definitions, preserved subspace constraints, and pair-dependence models; each supplied, not present, and not derived.

Cutoff: PR #284 page 11, 1023 comments, latest comment 7894663629 (2026-12-20 1:13:38 PM PST; UTC 2026-12-20T21:13:38Z).

End of entry → next reviewer or coordinator.