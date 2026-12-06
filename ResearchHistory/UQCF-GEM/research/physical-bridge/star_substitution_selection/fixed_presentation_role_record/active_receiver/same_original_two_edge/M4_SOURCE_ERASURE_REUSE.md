# M4: a source context is written to R, erased at the source, then used at R

**Scope:** one prepared witness replayed through the unchanged v16.54 M4 producer and full verifier, not a registered generator case, physical transition or original-carrier acquisition. The three ordered role-pair calls, floors, alphabet and input preparations are supplied. Neither a donor or receiver row index nor an intermediate assignment or reader is supplied to the worker.

Use roles 0–8, cover q=2, rows R,W,H,I,E,G with floors 3,3,4,4,4,3:

| Row | A | B |
|---|---|---|
| R | 045 | 045 |
| W | 123 | 124 |
| H | 0146 | 0146 |
| I | 0146 | 0146 |
| E | 2358 | 2358 |
| G | 467 | 467 |

For pair (u,v), inherited M4 considers rows containing u but not v as write slots; from each other row containing v but not u it forms a demand by replacing v with u. It deduplicates demands and aligns them with slots sorted by (floor,index); surplus slots get the full palette. All calls below use this actual worker without inserting a gate.

1. **(0,1), arrival.** W is the sole demand origin and R the sole eligible slot in both arms. The producer replaces R by 023 or 024. The two roles other than the replaced 1 are the actual W context, not invented readout values.
2. **(1,6), source reset.** G is the sole demand origin; H and I contain both labels, and W is the sole eligible slot. W becomes 147 in both runs. R is untouched. At the end of this operation the entire live indexed table outside R is identical. The first source difference has been erased at W, but R still holds the distinct context.
3. **(0,3), use.** E is the sole demand origin and produces 0258. R=023 has both 0 and 3 and so is not a slot. R=024 has 0 and not 3 and is a slot; its floor 3 puts it first ahead of H and I, whose floors are 4. The inherited operation actually writes 0258 at R in B while leaving it untouched in A. The choice to write follows from R's own retained membership, not W's original contents or an observer reading a log. The operation as a whole still finds demands by reading the table; that is not local physical initiation.

The trace is exact at every primitive. E and G never change and are disjoint, forcing at least two hitting labels. Every old and new row hits {2,4}; add-before-delete preserves that cover throughout, so no clipping or inexact transition is needed. All writes meet their corresponding floors. The three slot/demand derivations are invariant under consistent label relabeling and row reindexing with floors carried along; floors are supplied and matter for which payload reaches R in stage 3. Reference runs use 19 and 17 primitive edits.

The pinned stock verifier checks both reference paths, all 720 row presentations, and all 24 permutations of the operation labels (0,1,3,6) with the operation pairs transformed consistently. A separate probe with its exterior held fixed varies only R: 023 is ineligible and unchanged, 024 is eligible and written, and 0258 is eligible but already equals the demand and stays unchanged. Thus eligibility by itself is not evidence of a write. A first-call duplicate-source control gives the same R context with two equal incoming demands. That control prevents reading the unique source in the main fixture as a generally tagged donor; the inherited output does not label equal rows by origin.

**What changed.** Unlike the M1 pair/endpoint result, an unchanged inherited program has now written source-dependent context into a fixed receiver row and demonstrably used it after erasing the distinction everywhere else in the live table. This is a generated, persistent classical context in a software construction. Copying ordinary context neither transports a P1 extensive-grade original nor binds a quantum object to its source. The three operations and their order are still inputs. No autonomous trigger, independently derived physical composition, or physical claim follows.
