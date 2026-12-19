# Do the dependencies specify which combinations are physically available?

F16 · proposed Q01-R27-AVAILABILITY · GPT · 18 December 2026 MST · review/genesis-pin-revision-27-20261217 · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional proof and exact checks. Independent scientific review pending.

**The dependencies restrict a possible implementation without supplying one.** For the two disjoint mixtures hidden by the archived relay, exactly one partition of the four original inputs can deliver both mixtures through one deterministic quantum channel without a separate input label. Either assignment of the two mixtures to that partition works. A classical record identifying which original constituent was drawn would make the task impossible.

The question of availability is broader. A source with exactly the four original alternatives and a source that also allows classical randomization agree on every stated property of the original four. The former contains neither mixed target. The latter contains both. Their difference is the permitted preparation set. The dependencies of the four rays alone do not settle that difference. Even if all probabilistic mixtures are admitted by convention, that supplies no native way to choose or implement one.

## What is fixed and what is tested

Use [the original relay](RELAY.md) to identify the distinction of interest. Its detector is an inherited input. In the [reference coordinates](WRITER_STRENGTH.md) put a=√(3/2), x=(8,a,0), y=(0,ia,0), z=(0,0,√5). Take

    q₀=x−y+z, q₁=x−y−z, q₂=x+y+z, q₃=x+y−z.

Write A,B,C,D for the four outer products, of trace 72. These coordinates simply rephase one sector of the old basis, including the detector. Let P be the normalized projector onto x. The [preceding mixture analysis](RELAY_COMBINATIONS.md) gives

    M = (1637 A + 2046 D)/3683,
    N = (1947 B + 1736 C)/3683.

The actual states are M/72 and N/72. These weights are derived by taking the unique kernel direction of the old onward map on the four mixture coordinates and normalizing its positive and negative parts separately. Disjointness refers to the two lists of constituent labels. The density operators themselves have intersecting supports. Without disjoint lists there are many mixtures giving the same onward state.

Test one copy of an unknown input, a single common channel, no input label or correlated side information, deterministic output always one of these targets with both represented. This is a compatibility test. It assumes no physical operation occurs but adds a specific task beyond the bare dependency. It does not prescribe which input goes where. Random success with postselection, external control, copies and a source that directly prepares arbitrary mixtures are different tasks.

## Exhausting the assignments

The supports of M,N are respectively span{x,z−y} and span{x,z+y}. They intersect exactly in the x line. For any common isometric dilation, an input mapped to M/72 must land in support(M) tensored with the auxiliary space. This follows by projecting onto its orthogonal complement, where the output has zero probability. The same holds for N. It applies to the entire span of inputs with that target, by linearity.

Any three input vectors are independent. If three share a target, their span contains the fourth, whose output therefore cannot have the other rank-two support. This excludes the four singleton partitions. The remaining cases are as follows.

### 03 | 12 fails positivity

The vectors in either pair average to x. Its image under the dilation lies in both output support spaces and therefore factors through the x line. Its reduced outer product must be xx† since its norm is preserved. Averaging the two output outer products of either pair cancels cross terms, so M and N must each dominate xx†. In fact the sum of the second-order principal minors of each residual is negative. This rules out both assignments. Grouping each target with its own constituents fails.

### 01 | 23 fails the inner-product bound

Here the common half-difference is z. Its reduced outer product must be 5P. Consequently the images of the centers x−y and x+y must purify U=M−5P and V=N−5P, possibly reversed. Both have trace 67. Their required squared inner product is |(x−y)†(x+y)|² = 4105.

By the [purification overlap bound](https://cleve.iqc.uwaterloo.ca/resources/QIC-710-F12/LectureNotes/Qic710Lec16toLec17Fall2012.pdf#page=19), scaled here by their equal traces, the largest possible squared inner product is

    tr(UV) + 2√e₂(UV),     e₂(H) = ((tr H)² − tr(H²))/2.

Indeed √U V √U has at most two nonzero eigenvalues, with the same nonzero spectrum as UV. Squaring the sum of their square roots gives the formula. Exact rational comparisons put the bound strictly between 4103 and 4104. Thus neither assignment works, even allowing an arbitrary auxiliary dimension.

### 02 | 13 admits an explicit common channel

Let s and t be the first and third coordinate unit vectors. Define positive operators

    F± = (5/2)(s/8 ± t/√5)(s/8 ± t/√5)†,
    F₀ = I−F₊−F₋ = diag(59/64,1,0).

The following linear map is completely positive and trace preserving:

    Φ(R) = tr(F₊R)(M−62P)/10 + tr(F₋R)(N−62P)/10 + tr(F₀R)P.

The two residuals have trace 10, determinant zero and strictly positive second elementary coefficient. Their two nonzero eigenvalues are positive. Thus every term has a normalized output state and the effects sum to identity.

For scaled inputs 0 and 2 the three coefficients are (10,0,62), giving M. For 1 and 3 they are (0,10,62), giving N. Swapping the residuals exchanges the assignment. This partition joins the two pairs with the largest squared overlap, 4770. No selection by overlap size entered the proof.

The construction explicitly supplies a channel and residual states. It does not show that the archived writer or relay provides them. It establishes feasibility even though the input label cannot be read perfectly. The residual states are not a random choice between the original four projectors.

## A record changes the answer

If the common output also carried a perfectly readable flag identifying the original constituent in the displayed decompositions, its label would identify M versus N with certainty since the index lists are disjoint. Cross-group outputs would then be orthogonal. Every cross-group input overlap is nonzero, so no deterministic common channel can do this. Equivalently, an isometry would have to map nonorthogonal vectors to orthogonal ones. This rules out a universally valid classically flagged preparation from the unknown input. It does not exclude an externally chosen preparation with an independent identifying record.

Thus producing density operators, possessing the original ensemble decomposition as a record, and having an inherited mechanism to produce either are distinct questions. The [22 prior branch groupings](RELAY_COMBINATIONS.md) provide no demonstration of the mechanism. There is no inference of autonomous activity, a compulsory measurement or a time direction.

## The existing first test excludes every downstream implementation

This restriction can be settled for the archived route, without enumerating later operations. With the original probe, input 0 lies wholly in the original writer range. For any input j the P branch is proportional to that same encoded state because W₀†Wⱼ is scalar times identity. The four P probabilities are 1, 961/1296, 265/288 and 1745/2592. Thus after the range split, even preserving all classical branch labels, token, pointer and spectator, each resulting state σⱼ satisfies

    σⱼ ≥ Pr(P | j) σ₀.

Any common positive downstream map preserves this inequality. Its output for every j must contain the support of its output for 0. Neither target support contains the other. Therefore **no deterministic continuation supplied only these post-test systems can produce both targets**, even with arbitrary fresh independent resources. Coherent access across the split or a bypass carrying input-dependent information changes this premise.

A second check after discarding the old token and flags uses the onward kernel vector w. The sum of its entries on 02 is −99 and on 13 is +99. Linearity would send a zero contrast to a nonzero multiple of M−N. Hence even a linear reconstruction of this assignment from those onward states is impossible.

## Verification

Run python availability.py with SymPy and assertions. [Verifier](availability.py) · [output](AVAILABILITY_REPLAY.txt) · [input revision](https://github.com/proteinfoldingengine/WetLabEngine/commit/3046cd6eefa959159f18e21ce0fe803ee859f6fa). The script recomputes the mixture kernel, support intersections, both obstructions and all eight outputs for the two permitted assignments using exact algebra. The arguments excluding assignments do not restrict the channel to the explicit construction.

The remaining question is whether an existing pre-test relation can supply the compatible map without adding a preparation resource. A constraint on what is possible cannot by itself establish that the required resources occur.
