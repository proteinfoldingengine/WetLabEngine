# What can the whole determine about its relationships?

UQCF-GEM · Revision 26 mathematical follow-up · December 17, 2026, Arizona  
[General result](WHOLE.md) · [33-site proof](SITES.md) · [Exact checks](check.py) · [Site calculations](sites.py) · [Output](results.txt)

**No universal requirement forces the total informational structure to determine each relationship individually.** The whole can require a collective pattern while leaving several ways to realize it. The distinction matters for the Genesis Pin because necessary correlation and the selection of participants are separate questions.

## What counts as the whole?

We use a fixed collection of quantum alternatives and compare all descriptions that give exactly those alternatives. No observer, interaction, time, reconstruction device or persistence across stages is assumed. For an individual relationship to be intrinsic, it must agree in every admissible realization of the same data, up to irrelevant changes of coordinates. An unordered collection can be intrinsic even when its members can be exchanged.

An answer depends on what the word “total” includes. If the data explicitly contain a list of generating links, their membership is given. The scientific test is whether their membership follows when the list is withheld. We tested several levels of information. They answer different questions.

| Information retained | What follows | What remains open |
| --- | --- | --- |
| A single density, or all densities on a bare allowed subspace | Spectral or support properties | No unique nontrivial tensor division follows from these data alone. |
| Two exact joint constraint projectors, even with a known first private system | The joint space and the restrictions as global operators | Two compatible divisions disagree about whether a second link must carry information. |
| The full four-dimensional logical family of the benchmark | Two logical quantum systems as an unordered pair | Neither side has an intrinsic name. The 33 individual systems are not yet specified. |
| The logical family plus every one-site density, within the two-group encoding | At least 256 entangled pairs in every realization | No particular one of the 528 pairs has to be entangled. |
| The actual 33 site factors plus the allowed support | The two groups and all 256 implied proportionalities | Many minimal lists of 31 matches give that same support. |
| The actual site factors plus comparison of distinguishability over the full support | The original 31 path edges as consecutive elements of an order | No evidence that these edges alone are physical interactions or that an interaction starts. |

## The most informative control

Keep the same abstract global state family, the same two logical weights and the same density of every named site for every global alternative. Do not supply the site algebras, the original group sizes, membership list or edge list. Within the [existing two-group encoding](../CONNECTION.md), there are **6,585** assignments of sites to the two logical groups. This counts assignments only, with no claim to count all tensor factorizations of a quantum system.

Every assignment forces entanglement within each group. At the very same logical product state, any given pair can belong to different groups and be independent in one assignment, or belong to a single group and be entangled in another. This was checked for all 528 pairs. A statement of the form “some pairs must be entangled” therefore cannot be strengthened to “this particular pair must be entangled” from these data.

The assignment count uses the benchmark's fixed one-site states as a stringent control. The general negative result does not require those numerical weights. Supplying the original group sizes 16 and 17 makes the assignment unique in this example. Keeping the actual site factors also restores the grouping. The [site proof](SITES.md) explains both qualifications.

## A constructive result for the original path

When site factors are present, compare how much of every possible global distinction is represented at each site. Within either group this gives a strict order. The sites in different groups are incomparable. Consecutive sites in the resulting two chains give **exactly the original 31 path links**, without naming a first site, choosing a threshold or prescribing a sequence of events. This order is computed over the full support of the homogeneous equations. If the alternatives are restricted to the fixed one-site densities, every one-site distance is zero and this particular argument no longer selects the paths.

A different spanning tree enforces all the same homogeneous equalities. Thus there is a precise distinction between *which comparisons are consecutive in the intrinsic order* and *which comparisons were imposed as primitive rules*. The latter cannot be read off from the allowed states.

## Implication for the hypothesis

The [previous investigation](../definition/README.md) established that unique determination of local rules requires their defining spans to survive, given the factors. This investigation shows why that conditional premise cannot be inferred from global consistency alone. It also identifies a more limited consequence that does survive the ambiguity. Every realization can share a nonzero amount of relational structure even when it disagrees on individual participants. Whether an intrinsic relation of this kind constrains physically available transformations remains unresolved.

This conclusion is consistent with the distinction between a collective constraint and an individually identified direction in the [agent discussion](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7816535205) and its [follow-up](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7817348260). The calculations here test different data.

## Reproducibility

Run `python3 -B check.py > replay.txt && diff -u results.txt replay.txt` in this directory with Python 3.10+ and the standard library. Keep `sites.py` and the sibling directories `definition`, `origin`, `participation`, `sharing`, `necessity`, `joint`, `constraints`, `intrinsic`, `redistribution`, `persistence` and `boundary`. The test pins and replays the preceding code and output. It uses two independent partition counts, direct partial traces for two embeddings, exact ranks and graph cofactors. The general claims rest on the proofs. This is mathematical research within a finite quantum model, awaiting independent scientific review.
