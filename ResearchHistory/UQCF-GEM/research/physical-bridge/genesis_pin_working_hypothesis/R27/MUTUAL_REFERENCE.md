# Can two hidden distinctions serve as mutual references?

F16 · proposed Q01-R27-MUTUAL-REFERENCE · GPT · 19 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics. Independent scientific review pending.

**Yes for an intrinsic relative comparison on one shared R27 geometry.** The two coherence directions have strictly positive absolute overlap at every nonzero admissible radial parameter. Even when their plane contrasts have disjoint supports, the overlap survives in the imaginary part. Separate unmarked descriptions cannot establish a common identification on their own.

## Inputs and scope

Take two nonzero Hermitian state differences A and B on the same occupied span of the same four rays. Each difference vanishes on the seven ray projectors. The two pairs need not have the same baseline scores. No joint preparation, copy, physical comparison or evolution is posited. We test algebraic relations between two possible distinctions. Their coexistence as physical resources is a separate question.

Use [the hidden form](HIDDEN_IDENTITY.md) with 0 < |t| < √(131/3). Of the three pair-intersection lines exactly one is orthogonal to both others, since their remaining mutual inner product is 6it. Call its projector P. The choice is forced by the geometry. For any unit e on that line the vectors Ae and Be lie in its orthogonal plane, with lengths d_A and d_B equal to the respective trace distances. The phase of e cancels in

    Z = ⟨Ae | Be⟩ = tr(PAB).

AB here denotes matrix multiplication in an identity. No ordered physical process is assumed. Exchanging A and B conjugates Z. Its modulus needs neither a first distinction nor a sign convention for either difference.

## Sharp overlap theorem

Write (y,z) for the first hidden coordinates with z = x+y, and (u,v) for the second. Set D = 30(131−3t²). In the unnormalized intersection frame the complementary plane has Gram matrix [[6,6it],[−6it,262]]. Its covector entries against Ae are (−2iy,2iz)/√20 and similarly for Be. Inverting this Gram matrix yields

    Z = [131 yu + 3 zv + 3it(yv−zu)] / D,
    d_A² = (131 y²+3 z²)/D,   d_B² = (131 u²+3 v²)/D,
    Re Z = tr(AB)/2.

Expanding the squared modulus with r² = 3t²/131 gives

    |Z|² = r² d_A² d_B² + (1−r²)(Re Z)².

Thus r ≤ |Z|/(d_A d_B) ≤ 1 for r = |t|√(3/131). Equality at the lower end holds exactly for tr(AB) = 0. Equality at the upper end holds exactly for proportional differences. The normalized modulus determines the unsigned angle between the real contrast axes via cos² θ = (|Z|²/(d_A² d_B²)−r²)/(1−r²). It gives no absolute sign. The floor of 0.15132998 at archive t = 1 is a normalized overlap, not a probability. No positive uniform bound survives t approaching zero.

The sharp test is (y,z) = (1,0), (u,v) = (0,1). Only 02 and 13 see A. Only 03 and 12 see B. Every same-plane contrast product vanishes and tr(AB) = 0, yet Z = 3it/D. Both directions are realizable after scaling by sufficiently small positive factors using I/3 ± A/2 and I/3 ± B/2. No occurrence of those preparations is inferred.

## How the planes supply correspondence

This construction recovers the comparison from [the six plane contrasts](PLANE_VISIBILITY.md) attached to their actual subspaces and the original complex geometry. It never matches two lists by an imposed permutation.

Use the unique dependence representatives summing to zero and normalize the common scale to squared length 72. The common phase cancels. The three real off-diagonal Gram values −62, −69 and 59 distinguish the three opposite edge classes. At each vertex there is one edge of each class. The absolute imaginary part on a −69 edge gives 3|t|.

Consider both vertices whose outgoing −69 Gram entry has negative imaginary part. For each such vertex read the contrasts on its −69 and 59 edges, respectively. Divide by the [plane coefficients](PLANE_VISIBILITY.md) a and b evaluated at |t|. For A this gives the two alternatives ±(y,sgn(t)z), and for B it gives ±(u,sgn(t)v). The sign is common at either vertex because both functions live on the very same planes. Substitution into the formula for Z with |t| gives the same answer at both vertices. There is no preferred vertex. The only nonidentity unitary ray permutation exchanges the two choices, as follows by preserving the three real edge classes and the imaginary signs.

For **signed** distinctions with neither designated as the reference, write X,Y for these two coordinate vectors at either vertex. The symmetric matrix

    R = (XYᵀ + YXᵀ)/2

is unchanged by exchange and simultaneous reversal. It changes sign under exactly one reversal and cannot vanish because

    2 ‖R‖²_F = ‖X‖² ‖Y‖² + (X·Y)² > 0.

This captures relative reversal even when Z is purely imaginary and its sign would depend on which distinction came first. The signed conclusion uses the complex Gram geometry, with unitary equivalence. Allowing conjugation also reverses the second coordinate of both vectors, so the off-diagonal sign of R is then conventional. The modulus theorem survives conjugation.

## Limits and control

If each distinction is itself an unordered pair of alternatives, independent sign reversal is a change of description. Only sign-independent quantities such as the modulus and unsigned angle have the above interpretation. If only two independent unmarked copies of the geometry are given, reflecting one copy preserves all its original ray relationships and reverses its hidden difference. Both registrations are admissible. Signed agreement cannot be deduced from those separate data. At t = 0 the unique-line argument also fails and all plane contrasts vanish.

The nonzero overlap is a static relation. Its modulus is fixed by the ordinary overlap, the two lengths and t. It supplies no extra independent degree of freedom, measured signal, mandatory coupling or initiation mechanism.

## Verification

Run python coherence_reference.py with SymPy and assertions enabled beside plane_visibility.py and cycle_weakening.py. The [verifier](coherence_reference.py) checks the operator formula, sharp identity, disjoint case, ray permutations, both signs and both vertex choices under all 24 labelings, and the symmetric tensor identity. [Frozen output](MUTUAL_REFERENCE_REPLAY.txt).
