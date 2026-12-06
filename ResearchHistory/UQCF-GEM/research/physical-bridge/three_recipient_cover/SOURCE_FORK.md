# Two original donors remain interchangeable before a native cut

The four-child transfer can remember its recipient even when the same physical state and the full history of every individual site admit two different original donors. This result is about the launch of the source deletion in #221. The previous midpoint comparison concerned the write that follows the deletion.

## A stock pair

Use the ten-site Q-first object and physical numbering from [the frozen study](RESULT.md). Sites 2–5 start with singleton labels (0,0,1,2). The Q palette is (0,1,2) in both calls. Present the four children as (4,5,2,3) or (4,5,3,2). After five stock edits their complete physical tables agree. The only edits thus far are additions. Every original unit, including the two original 0 units, is still at its starting owner under the ancestor lift with zero-grade insertion.

| Site | Initial holding | Signed local prefix in both runs | Holding before cut |
|---|---|---|---|
| 2 | {0} | +1, +2 | {0,1,2} |
| 3 | {0} | +1, +2 | {0,1,2} |
| 4 | {1} | none | {1} |
| 5 | {2} | +0 | {0,2} |

Every other site is unchanged in both prefixes. Site 5 gains 0 first. The first run then expands site 2 before site 3, and the second expands site 3 before site 2. In both calls site 4 is the only vacancy for 0. Edit 6 cuts 0 at site 2 in the first call and site 3 in the second. Edit 7 fills site 4 in both. Both cuts precede the same original silent anchor on the separately prepared ternary branch. The Q target rank is three and the allowed excursion is one. The full runs pass the unmodified verifier.

## Consequence for launch

Even with the active physical label and its recipient specified, no deterministic function of the original table, current table, origin-resolved original ownership, palette and all separate signed site prefixes reproduces both stock donor choices. Every listed input has exactly the same value in the two executions. The stock complementary worker computes its destination bin for the vacancy from a target built using the supplied presentation. The physical canonical endpoints differ in this pair. The global edit order also differs; separate local histories do not encode the interleaving.

There is a stronger symmetry statement for this state viewed without the supplied sibling presentation. Exchanging sites 2 and 3 preserves the entire rooted incidence structure and its per-site signed histories, with origin and current owner of each unit carried along by the exchange. Physical site names still allow us to compare the two actual calls. If the next single cut must remove an original 0, the only candidates are sites 2 and 3 and the exchange fixes neither. An equivariant deterministic choice among those candidates cannot exist on these data. This excludes that specific one-cut construction. It leaves open a different inherited operation, richer accessible provenance, or a preparation that genuinely breaks the symmetry. In particular, the archival routine's interleaving is observable to a log analyst and has no demonstrated native use for launch.

## Reproduction and limits

Run `python3 -B source_fork.py` in this directory and compare its JSON output with `source_fork.json`. Each of the 5,184 complete Q-first stock paths is accepted by the original path verifier and matched byte-for-byte by the existing independent physical reconstruction. The audit visits all 8,352 transfer entries. Group counts below restrict to the 5,184 entries that cut the donor's original label with its original unit still present. Every group fixes the initial and pre-cut physical tables, physical label, and unique prior vacancy. Only Q leaf rows vary; the six other sites are fixed throughout this part of the path.

| Additional data fixed | Groups | Groups with different stock donors |
|---|---:|---:|
| None | 2,232 | 360 |
| Palette | 5,040 | 144 |
| Palette and all per-site signed prefixes | 5,040 | 144 |
| Full global signed prefix | 4,464 | 0 |
| Physical endpoint | 5,040 | 144 |
| Physical endpoint and palette | 5,184 | 0 |
| Per-site signed prefixes and endpoint | 5,184 | 0 |

A separate same-endpoint witness changes palette order. No case retains the common endpoint and palette while changing the original donor. The two displayed runs have two unsettled labels at this entry. Restricting to a single unsettled label with the same palette and per-site histories gives zero mixed groups out of 3,744. The complete global prefix distinguishes donors in this bounded test; this does not derive a lawful reader or an endogenous starting operation. The per-site and endpoint intersections beyond the registered global-prefix test were supplemental.

[Prospective prediction](https://github.com/proteinfoldingengine/WetLabEngine/pull/221#issuecomment-7317542045) · [Prior midpoint ownership analysis](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7308362416)
