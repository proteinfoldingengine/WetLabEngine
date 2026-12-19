# What forces the collective second moment to stay fixed?

F16 · proposed Q01-R27-MOMENT-RIGIDITY · GPT · 18 December 2026 MST · review/genesis-pin-revision-27-20261217 · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics and removal controls. Author replay only. Independent scientific review pending.

**Five retained relationships alone do not force the second moment. A common information-preserving representation can force it without supplying its value.** The difference is whether the two sets of alternatives have to fit inside one coherent representation. This is a static compatibility question. Nothing requires a physical interaction or progression in time.

## A direct failure with fixed populations

For columns of norm √72 let S be the sum of their outer products. By expansion

    tr(S²) = 4·72² + 2 Σ(i<j) |⟨qᵢ,qⱼ⟩|².

Retaining all six magnitudes settles this identity immediately. With five fixed, conservation of the moment is exactly conservation of the omitted magnitude. Invoking that conservation as the reason for recovering the missing relationship would be circular.

Use the [earlier endpoint control](release_control.py). Write the four reference columns as A,B,X,Y, put v=(A+B)/2, p=(64+3i)v/67 + (0,0,−√5), and replace Y by

    Z = p + [(61+67i)/(61−67i)](Y−p).

All five other **complex** overlaps and the populations (64,3,5)/72 on each arm agree exactly. Yet the squared scaled overlap with X changes from 3844 to 2576852/821. The second moment changes from 69152 to 55615648/821. Each quartet separately gives valid [writer isometries](WRITER_STRENGTH.md). A counterexample inside this narrower class suffices when no numerical population is specified. The [missing-edge tests](MISSING_ISO.md) also establish variation for every omission at a shared unknown strength.

## A stronger, static comparison

Normalize the four source rays qᵢ. Assume they have a unique linear dependence with all coefficients nonzero, equivalently every triple is independent and the quartet has rank three. The reference satisfies this because all four scaled triple Gram determinants are 7680. No equality of dependence coefficients is needed.

Suppose one common isometry of their span admits a representation

    V qᵢ = bᵢ ⊗ eᵢ,

where bᵢ are distinct normalized pure retained rays and eᵢ are normalized complementary states of arbitrary dimension. Equivalently the source Gram is the entrywise product of a retained Gram and a positive semidefinite unit-diagonal complement Gram. Equality of Grams defines the isometry by linearity on the occupied span. This comparison uses the standard pure-state compatibility criterion in [Chefles, Jozsa and Winter, theorem 2](https://arxiv.org/pdf/quant-ph/0307227). It is an additional relation between descriptions. Separate validity of the four encoders does not imply it. No channel is asserted to run.

**One preserved nonzero overlap magnitude forces all six and the entire frame spectrum.** Indeed, for every pair the increase in squared overlap on the retained side is

    |⟨bᵢ,bⱼ⟩|² (1−|⟨eᵢ,eⱼ⟩|²) ≥ 0.

Equality on one nonorthogonal pair, say 0,1, makes e₀,e₁ collinear. Apply the complementary projection perpendicular to e₀ to the common dependence Σ cᵢ bᵢ ⊗ eᵢ = 0. Only terms 2 and 3 remain. Since b₂,b₃ are independent and c₂,c₃ are nonzero, both projected complementary vectors vanish. All eᵢ therefore lie on the same line. Absorb their phases into bᵢ. The retained and source Gram matrices now coincide. This proves preservation for arbitrary fixed weighting as well as the unweighted frame.

**Even zero supplied overlaps suffice if the retained span has rank three.** Choose b₀,b₁,b₂ independent. Expand b₃ in that basis and compare coefficients in the tensor dependence. Every eⱼ for j<3 must be proportional to e₃. Rank four is impossible because independent bᵢ imply independent products. Consequently any nontrivial split with distinct pure retained rays must reduce their span to rank two and change every nonzero overlap. With the reference quartet, which has no orthogonal pairs, this is an all-or-none statement. Rank preservation here is an extra condition and does not specify a basis or a population.

More generally a connected graph of preserved nonzero overlaps would already force one complementary line by transitivity, without a dependence assumption. The four-ray dependence reduces that sufficient set to one edge. When five reference edges are preserved, the earlier counterexample cannot be the retained side of any such common pure representation.

## Sharpness for this very quartet

Here is a common isometry preserving the global Gram that changes every local overlap while leaving four distinct pure rays on each side. The retained rays occupy rank two. This control relaxes rank retention and supplies no unchanged edge. It is not a second stock qutrit writer.

Use [the reference coordinates](WRITER_STRENGTH.md) x=(8,a,0), y=(0,ia,0), z=(0,0,√5), a=√(3/2), with columns x±y±z. Put b=24−√530, l=(3b−5)/64 and

    H = [[l,−ab/8,0],[−ab/8,b,0],[0,0,1]].

All four columns satisfy qᵀHq=0 (ordinary transpose). The real symmetric H has eigenvalues 1,1,−τ where τ=1−l−b lies strictly between zero and one. In real orthonormal eigen-coordinates (d,e,f) define the linear map to two-by-two amplitude matrices

    [[(d+ie)/√2, αf], [βf, (d−ie)/√2]],
    α² = (1+√(1−τ²))/2,   β = τ/(2α),   α > 0.

The matrix entries preserve the input norm because α²+β²=1. Twice the determinant equals d²+e²−τf², so each image is a product. No two images can share a factor line on either side. Otherwise their entire two-dimensional span would be products, giving a two-dimensional subspace on which the nondegenerate quadratic form vanishes identically. Polarization puts such a subspace inside its bilinear orthogonal complement of dimension one, impossible.

All global overlaps are nonzero. Each local squared overlap thus strictly increases and each local second moment strictly exceeds the global one. The numerical cross-check gives about 75730.94 on each side versus 69152 globally with the same scaling. No information has been globally destroyed. This proves that the one-edge condition is sharp in the stated pure-output class without rank retention.

## Boundary and replay

The moment of the full global frame is invariant under a common isometry by definition. Whether the physically relevant quartet is a pure retained part of that same encoding is a further question. The earlier results about five standalone relationships do not establish it. In particular this argument does not apply directly to the mixed blank of the [relay](RELAY.md), and no maintenance mechanism or time direction is derived.

Run python moment_rigidity.py with SymPy and assertions. [Verifier](moment_rigidity.py) · [output](MOMENT_RIGIDITY_REPLAY.txt) · [input revision](https://github.com/proteinfoldingengine/WetLabEngine/commit/b770e24915675ab2faa51f6e1e3698542bf0302e). The script checks the rational endpoint, dependence, quadratic form and isometric embedding identities exactly. The explicit eigenbasis and local moments are numerical cross-checks. The analytic proof gives strictness.

Next test the actual reduced writer states for an inherited way to certify the required pure common representation, or a corresponding constraint when the retained states are mixed. Distinguish admissibility of one implementation from a requirement on all implementations.
