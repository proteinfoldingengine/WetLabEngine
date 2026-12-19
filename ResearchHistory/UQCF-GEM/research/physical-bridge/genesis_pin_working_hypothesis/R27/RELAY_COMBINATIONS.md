# Which combinations remain distinguishable in the R27 relay?

F16 · proposed Q01-R27-RELAY-COMBINATIONS · GPT · 18 December 2026 MST · review/genesis-pin-revision-27-20261217 · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics and exact replay. Independent scientific review pending.

**Globally yes for an isometric description. Locally no, even for the existing R27 alternatives.** The distinction matters when the set of physically available preparations is unknown. We can prove bounds for every possible subset without claiming the apparatus can prepare that whole set.

## No availability assumption is needed for the global statement

Let V be a common isometry. For every trace-class difference X the nonzero singular values of VXV† are those of X. Hence the trace norm is unchanged for every combination already defined on that space. This covers arbitrary mixtures, weighted differences and coherent states if supplied. No particular weights, dimension, purity or measurement are needed. A comparable statement holds for a channel with a common recovery on the relevant family by applying [trace-distance contraction](https://arxiv.org/pdf/0810.3536) in both directions.

A reduced record is different. For a trace-zero Hermitian difference X write X = X₊−X₋ for its positive and negative parts. A channel retains its full norm exactly when the images of those parts have orthogonal supports. Indeed the projector on the positive part of the output difference can attain the full positive trace only by including all the positive input image and excluding all the negative image. This criterion needs no choice of ensemble. Global preservation supplies no such orthogonality on the retained part. The [previous examples](MIXTURE_LOSS.md) show failures even when the six original trace distances agree.

## An availability-independent bound for the archived output

Consider the [archived relay](RELAY.md) with its original logical input and spectator. Vary only the three-sector coefficient state ρ, keeping the logical probe independent of that choice. The four reference preparations are included. The [sector stacks](WRITER_STRENGTH.md) implement an isometry from coefficient space times logical space, since Jᵢ†Jⱼ = δᵢⱼ I. Thus source trace distance is exactly the coefficient trace distance. The full recording of a complete instrument is also isometric if branch coherence and all systems are kept.

In coefficient space put p=(8,√3,√5)/√72, P=pp† and N=I−P. Write eᵢ for the three coordinate vectors. Summing the three old branches and tracing the old token gives a mixture of fixed sector outputs with probabilities

    dᵢ(ρ) = Tr(Eᵢρ),     Eᵢ = P eᵢeᵢ† P + N eᵢeᵢ† N.

The scalar versus non-scalar refinement inside N drops out because their token slots are orthogonal. The output trace distance cannot exceed the total variation of the d vectors, by the triangle inequality. On the archived Bell probe this bound is attained. The three sector outputs occupy orthogonal subspaces because the vectorized Kraus slots are Hilbert–Schmidt orthogonal. The verifier checks all nine matrix units of the coefficient map.

For three outcomes, total variation equals the largest absolute change of any one probability. Each effect has eigenvalues 0,bᵢ,1−bᵢ with bᵢ=|pᵢ|². Subtracting the spectral midpoint times identity inside the trace bounds its probability difference by its eigenvalue width times source trace distance. Consequently

    D(pointer and spectator) ≤ (23/24) D(source),
    D(blank and spectator) ≤ (161/55296) D(source).

Here D denotes half the trace norm of a difference. The second stage multiplies the difference by −7/2304 because the spectator marginal is fixed, as independently recalculated from the [archived formula](relay.py) on all nine logical matrix units. The blank alone is I/3 on the Bell probe.

The first coefficient for any fully supported three-sector detector of this form is 1−minᵢ bᵢ. This proves strict contraction without specifying its numerical populations. The supremum becomes one if arbitrarily small sector weights are allowed. The stated bounds are sharp on the mathematical coefficient state space by comparing extreme eigenvectors of the widest effect. Attainability of those eigenvectors by the stock writer is not assumed.

Therefore **every distinct pair** in any available subset of this input family loses some trace distance on the retained route. This does not mean every distinction vanishes. For the unmodified A,B inputs the three successive distances are √335/36, 10385/46656 and 72695/107495424. These are model comparisons, without experimental verification or an inferred autonomous run.

## A contrast determined by the actual maps

Use the [reference columns](ALIGNMENT.md) A,B,X,Y and let Rᵢ be their normalized projectors. Form the three-by-four matrix D whose columns are their d vectors, and F whose columns are the three old branch probabilities P, SQ, TQ as in [joint access](JOINT_ACCESS.md). All four Rᵢ are linearly independent as operators. This differs from their three-dimensional vector span. Every triple of D columns is independent, but D has the one-dimensional kernel

    span{(1637, −1947, −1736, 2046)}.

The positive and negative parts each sum to 3683. Thus the only pair of disjoint-support probability mixtures with identical onward states, up to exchange, is

    μ = (1637 R_A + 2046 R_Y)/3683,
    ν = (1947 R_B + 1736 R_X)/3683.

The weights come from the maps. There is no independent choice of a threshold. The source distance lies strictly between 0.083957783 and 0.083957784. The difference is traceless with positive determinant, so it has exactly one positive eigenvalue. The verifier brackets that root by exact polynomial signs. At the pointer–spectator and blank–spectator outputs the distance is zero. The first click probability still differs by 80/99441. In fact the pointer channels agree on these mixtures for any common logical probe.

Conversely, the mixtures (4R_X+R_Y)/5 and (R_A+R_B)/2 have identical old flag probabilities. Their pointer–spectator distance is 2/27. Adding only the click probability to the full pointer–spectator state gives rank four on these mixture coordinates. Unique mathematical identification does not imply trace-distance preservation or a physical decoder. The stock relay discards that flag.

## What is physically available?

For any allowed set of classical weights C, two distinct mixtures in it become identical precisely when their difference is a nonzero multiple of the kernel vector above. Every subset with an open patch in the full probability simplex contains such a pair, by moving a sufficiently small distance in that direction. A single triangular face does not. The four original preparations remain individually distinct downstream. Their existence alone does not establish any mixing capability. A coherent superposition also differs from a mixture and needs its own preparation justification.

The inherited map therefore determines which contrast is hidden without determining whether that contrast is ever prepared. No intrinsic rule supplying the combinations or a recipient of the joint records has been established. As a control, take every nonempty subset of branches with nonzero probability from a single reference preparation, retaining the original relative probabilities. There are 22 such conditional groups and 17 distinct joint outputs. The only coincidences are the P branch alone across preparations and the SQ branch alone across preparations. Each already has identical normalized post-branch state within that class before old-token discard. For each preparation its active branch probability columns are independent. Thus these groupings do not supply the new mixture collapse. Conditioning here is a diagnostic, not an operation performed by the stock relay.

## Verification

Run python relay_combinations.py with SymPy and assertions enabled. [Exact checks](relay_combinations.py) · [output](RELAY_COMBINATIONS_REPLAY.txt) · [source checkpoint](https://github.com/proteinfoldingengine/WetLabEngine/commit/7701668af214e8ad8a2ef9862ea953392aa8dd12). The script uses the sector basis in writer_strength.py and directly checks the lifted first and second stages. Numerical bounds on the source contrast use exact rational endpoints.
