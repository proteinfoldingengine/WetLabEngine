# Relational identification without a numbered writer

15 December 2026 · unreviewed finite result · physical bridge NOT_DERIVED

For the [repeated three-source family](https://github.com/proteinfoldingengine/WetLabEngine/blob/66a31a3384fd28ba18847aa2260341d010dacd8d/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_chart_model_tests_2026-12/04_labeled_lift/RESULT.md), treat all chart and leaf names as arbitrary. The input consists of present incidences. The comparison keeps the source triple fixed between arms. No writer, preferred axis, history, receiver index or leaf ordering enters the diagnostic. We assume access to the full incidence relation including equality of a leaf across charts. That is a substantive restriction on the conclusion.

## What can be identified?

[The atlas](https://github.com/proteinfoldingengine/WetLabEngine/blob/a8aaadeb234c4b0b23a97a28dc784b6e9cfe9ca5/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/orbit_probe.py#L40-L51) has 484 distinct sets of 25 holders, each originally duplicated. A swap of identical copies fixes the input. Any deterministic rule respecting relabeling must return an output fixed by that swap, so it cannot pick exactly one of those copies. After an edit, the roles of shortened copy and intact copy are distinguishable. The original names remain arbitrary.

The [checked construction](https://github.com/proteinfoldingengine/WetLabEngine/blob/a8aaadeb234c4b0b23a97a28dc784b6e9cfe9ca5/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/classes.py) edits 12 different types once each. Each 24-holder set has a unique 25-holder superset in the current atlas. Two different supersets would differ in at most two positions, contradicting minimum distance eight. Their set difference identifies exactly one source. Thus the current state identifies twelve pairs and their missing incidences. Before withdrawal there are no such pairs. This recovers a structural difference, without proving which causal history produced it outside this family.

## What would another legal withdrawal do?

Consider removing the intact mate at its inferred source i. Each of the twelve candidate moves leaves 24 other holders, so the [atomic union condition](https://github.com/proteinfoldingengine/WetLabEngine/blob/a8aaadeb234c4b0b23a97a28dc784b6e9cfe9ca5/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/atomic.py#L23-L27) holds. We examine these moves because the pairs are intrinsic. The rules also permit many other moves.

The inherited [work function](https://github.com/proteinfoldingengine/WetLabEngine/blob/a8aaadeb234c4b0b23a97a28dc784b6e9cfe9ca5/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/pr169_replay.py#L35-L38) is four times the symmetric difference of rows. An incident pair (i,j) changes by +4 for another holder j and −4 otherwise. Each candidate therefore has 24 increases and 96 decreases. The change in the sum over unordered pairs is **−288** for every candidate. A scalar descent test cannot break the tie. No assumption that this sum is a physical energy is needed.

For each increasing edge record the other endpoint's population, its prior work with i and the unordered pair of prior work values with the other two inferred sources. Keep the multiset of these 24 records. This describes where the changes occur. Sorting represents a multiset and selects no action. The analyst supplies this diagnostic. The archived code does not require participants to compute it.

## Exhaustive classification

[Output](output.txt) from [check.py](check.py), 2,380 translation classes and both arms. Translating a whole instance only permutes names.

* All 4,760 inputs have twelve distinct candidate profiles. Every automorphism fixes each candidate incidence individually because the profile transforms with the candidate. There is no symmetry obstruction to distinguishing these roles in the global data.
* In 2,310 classes the two arms share zero profiles despite identical initial pairwise work matrices. This proves non-isomorphism. Classification is relative to the compared alternatives. No universal arm label follows.
* In 70 classes all twelve profiles agree. For each such case the script explicitly reflects x to −x and translates the charts, then verifies equality of the complete multiset of holder columns. Equal multiplicities supply a leaf bijection. Every scalar invariant under both relabelings must agree in these cases. This does not exclude anchored participants or identity-bearing records.

The full-atlas test is a counterfactual computation. It provides neither a physical observation of future outcomes nor any law forcing a move. Matching leaf identity across rows is stronger than seeing pairwise counts. If only those initial counts are available the two arms agree everywhere.

## Smaller operational check

Restrict the same union-preserving rule to the three inferred source rows as their own family. The number of legal withdrawals equals twice the sum of their pair intersections minus three times the triple intersection. Each leaf held twice contributes two, each held three times contributes three. The degree differs in 370 classes. For sources {0,3,28} the original atomic code directly accepts 220 versus 223 withdrawals. The restriction to this subfamily is a test choice. Global legality has a different union and these counts do not apply there.

## Reproduction and limits

Run python3 check.py from this folder with Python 3.10+ and assertions enabled. The sibling [input directory](https://github.com/proteinfoldingengine/WetLabEngine/blob/a8aaadeb234c4b0b23a97a28dc784b6e9cfe9ca5/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/README.md) and its seven pinned source files are included at the parent commit. The script verifies the pins and uses the previous combinatorial checks without a Run 4 JSONL argument. The initial lines in output.txt come from that dependency. All classes are checked, with direct work-change and shuffled-name controls every hundredth class. The atomic replay uses the first unequal degree case. There is no Hilbert-space lift or physical derivation of KL protection here.

Next isolate whether an inherited participant can use holder coincidence through actual permitted records. Hold fixed its local data and all pairwise work. Require a retained consequence without giving it the global table, a chosen trial move or a ranking of profiles.
