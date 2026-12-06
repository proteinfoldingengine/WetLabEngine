# Preregistered: does canonical reordering deliver a source-bearing edge into an initially receiving row slot?

Date: 2026-12-05 America/Phoenix. Parent PR #229. This test is a **scope audit of actual historical operations**, not an adoption of row-slot locality as physical reality.

## Frozen question

Earlier proven result: the original M5 (4,6), h=3, k=10, q=6 noncyclic relocation writes new receiving-star edges (first E=014) into *donor-original row slots*. The whole current table identifies source4 transiently, and minimal uncolored information {023,123,014} suffices to identify it. However, the complete original `balance_route` *after relocation* performs canonical label renaming, replaces spare/pad rows, and invokes `Path.reorder` (which uses actual `Path.join` primitive membership edits). Could this inherited original stock step later put a new source-bearing triple into an **originally receiving** row slot, even though the relocation itself never does? If so, does the uncolored projection of the *fixed original receiving slots* ever identify source4, and is there a native consumer using that source identity?

## Immutable archive and object

- Original v16.54 `model.py` git blob `a4a6407990c36084ab3b6e8e7da9022a4f9d63a8`; `mechanisms.py` blob `ab3541cba29d5e1ebd4fe6c56128daf020c1a81f`; original independent `verifier.py` blob `e19999dfd46cd134d8191a59da7b8bf2cdb74b43`.
- One original stock noncyclic M5 `balance_route` with parameters `sizes=[4,6],h=3,k=10,q=6,form="module"`, starting with complete sorted triples on groups `S={0,1,2,3}`, `T={4,...,9}`, no pad rows. Mover 4 is selected by inherited `min(groups[i])`, which is **supplied presentation order**.
- "Originally receiving slots" means **the four fixed storage indices initially containing C3(S)**, not intrinsic physical ownership, independent receiver registers, or a derived location. That limitation is load-bearing.
- The observed projection at primitive frame t is the unordered multiset of the four current row contents at those original indices. The observer may test only full exact-3 rows with current visible label support (no before-state marker); it has no source/original identity input. Count/source-orbit probes are *external diagnostics*, not original consumers.

## Prospective tests and alternative outcomes

T1. Original completed relocation at primitive boundary 52 leaves **all four original receiving slots identical** to entry. The first source-bearing edge in those original slots must occur, if ever, in the *post-relocation canonicalization/reorder* suffix. If no source ever enters, report negative.
T2. For every frame of the full stock call, find the first primitive edit in one of the original receiver slots, the first appearance of mover 4 there, and the first primitive frame when all four fixed slots are exact size-3 and their uncolored contents uniquely identify source4 under **all permutations of their own current visible support**. If no such frame, report negative. Do not infer physical access from the outcome.
T3. Independently reconstruct *phase boundaries* by executing the unchanged `relocate` and canonicalization/reorder operations on an observational second run. Verify the second run's full primitive path is byte-for-byte identical to the unmodified `balance_route` path. A wrapper around `Path.reorder` may **log** before/after but may not change its behavior. Distinguish renaming, spare-row repair, and row reordering.
T4. The unmodified full stock run must pass the original independent `verifier.verify_record` on every primitive frame. Original source blobs are checked.
T5. Additional representation control: canonical label normalization and row-slot order are **supplied** operations. Even if row-slot projection carries the mover, check whether the subsequent original stock worker branches on the mover's uncolored incidence signature, or merely follows its prepared canonical ordering and target. Test does not add a new read or dispatch.
T6. Original stock M5 `modules`/v16.54 `native` are different supplied protocol-family dispatcher arms. A subsequent M9 receiver decision is not claimed to run from this M5 output unless an exact original inherited bridge is found; comparing numeric roles across families is not a derivation.

## Reproducibility, adverse controls, review

First register this contract, then implement exact original-worker executable check plus complete equal-path assertion and an independent permutation witness on restricted small row supports. Check and publish actual log and output (including false predictions). CI on the existing PR #229 branch, separate frozen stdout artifact, independent review request. Do not merge before independent science review, and don't claim physical event, quantum witness, spacetime, or endogenous clock.

Status: pre-execution registration. Full native bridge **NOT_DERIVED**.
