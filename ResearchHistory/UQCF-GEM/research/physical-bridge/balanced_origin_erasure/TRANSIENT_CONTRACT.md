# Preregistered transient source-witness test — 2026-12-05 (follow-up to PR #229)

## Why this is not a repetition of endpoint source erasure

[RESULT.md](RESULT.md) proves that a completely balanced unordered exact-hyperedge endpoint cannot distinguish its mover/source. In the **unchanged archived** M5 `relocate` and `Path.replace` implementation, however, the source-containing exact rows are rewritten one storage row at a time. The intermediate *actual* table might temporarily violate the endpoint symmetry and supply source information **without** an added record.

Prior knowledge: the pre/post endpoint Aut groups and old-edge single-marker result are already known; this is not a prospective rediscovery of them. The exact intermediate automorphism orbits have not yet been computed here.

## Frozen systems and test conditions

- M5 noncyclic complete-module balance with a **single** larger-to-smaller transfer, initial groups sizes (3,5), triple rank h=3, with original labels small={0,1,2}, large={3,4,5,6,7}; mover v=3, original row order the exact sorted complete cores and no extra rows.
- Control h=2 and initial sizes (2,4) on labels 0..5; source v=2.
- Use the actual archived algorithm's declared operations: `group_core` sorted exact combinations, `relocate` selects the original exact mover rows as slots, `Path.replace` adds new labels before removing old labels and appends every primitive toggle.
- Audit **every completed row replacement** between entry and completed relocation, not only favorable frames, including initial and final states. Enumerate every label permutation in S8 and S6. Compute automorphism group and exact mover orbit on the **full unordered row multiset** (allow full-palette rows and nonexact intermediate rows, though completed row replacements are expected to have only exact-h rows or full-palette rows).
- Additional audit every primitive intermediate state for whether a unique mover orbit occurs; if full S8 for every 27 steps is expensive, run it; explicit failure/no tractable run is acceptable and must be disclosed. Check the original `Path.replace` primitive edit count = 27 for (3,5), h=3 if the archive fixture matches.
- Do not give a rule access to the supplied before-frame small/large partition at readout; compute symmetry from the **single current unordered multiset alone**.
- Do not call the original M5 producer or its canonical-return logic unless they are available to rerun unmodified. A stand-alone independently reimplemented primitive trace must be labeled as that, not falsely as an original archived run.

## Predictions and alternatives

T1. At least one intermediate completed-row-replacement state has a singleton mover orbit (the source is intrinsically identifiable before the final erasure). Alternative: the mover remains indistinguishable at every intermediate state.

T2. The final completed relocation has full S4 wreath C2 mover orbit 8 and group symmetry 1152, as already established. If not, the intermediate model is not matching the endpoint and must be rejected.

T3. For some steps where the mover is unique, the mathematical structure still cannot prove that an **original M5 consumer** reads this local source witness. The native consumer status remains unproven regardless of T1.

T4. For the h=2 control, report the mover orbit at every completed row replacement, including if it is fixed only transiently; do NOT assume the h>=3 marker result applies.

T5. Source-containing original exact-h rows are completely overwritten at the completed relocation. Old-slot surplus count for (n−1,n+1) is C(n,h−1)−C(n−1,h−1)=C(n−1,h−2). Verify count and source-row records; full-palette pads do not by themselves assert provenance.

## Rejection criteria and verification

- Reject if any intermediate multiset omits an actual primitive `Path.replace` edit, or if an automorphism only preserves a hand-picked subset of rows.
- Reject a source selector that merely uses numerical label v, row index, or supplied original partition.
- Reject a positive physical/custody/readout claim based on only a temporary structural orbit.
- Reproduce deterministic outputs with an independent Python standard-library permutation check at the declared small systems, retaining negative controls and complete per-frame orbit counts.
- If T1 positive, identify the **first** and **last** actual primitive frames giving singleton orbit, and the earliest *completed-row-replacement* frame doing so; state whether stock M5 has a callback/consumer in that window.

STATUS: prospective registration, no new execution yet. This is a bounded conditional extension under PR #229; independent review required; native bridge NOT_DERIVED.
