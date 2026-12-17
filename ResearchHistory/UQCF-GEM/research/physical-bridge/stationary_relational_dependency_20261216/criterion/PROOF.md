# Distinction, substitution and exact recovery

Use ordinary classical logic. Names and binary truth values are mathematical bookkeeping. Identity of a symbol in the proof does not establish physical identity across contexts. These models test a universal claim. They impose no fundamental size, probability, physical storage or dynamics.

## Without cross-context reference

Give each of two contexts an unordered pair of distinguishable alternatives. A rule identifying counterparts one-to-one must survive any relabeling preserving the facts. Swapping just one pair changes every candidate correspondence. Even without requiring a bijection, a cross-relation invariant under independent swaps must contain all cross-pairs or none, since any cross-pair can be carried into any other. All cross-pairs would collapse an internal distinction under transitivity. Keeping the contexts entirely separate is consistent. Thus a nontrivial common identification is unforced.

## With a common domain

Grant more information than the question requires. Let D be any symmetric, irreflexive predicate on a common domain. Write P(x,y) when some z distinguishes x and y by its relations, meaning exactly one of D(x,z) and D(y,z) holds. All positions are included, with no privileged reference.

* D implies P by taking z to be x.
* Failure of P means the two rows agree everywhere. This defines an equivalence relation by pointwise logic. It is the coarsest equivalence permitting replacement in every argument of D without changing any truth value. Necessity follows by replacing one argument at a time. Sufficiency follows from symmetry and row agreement. The equations from the previous investigation apply to this equivalence.
* P is cotransitive. Any witness separating x and y differs in its answer from at least one endpoint when compared with a third alternative. Thus P applied again gives P.
* Exact recovery holds precisely when D is cotransitive. If D(x,z) holds and D(y,z) fails, cotransitivity forces D(x,y), and likewise with endpoints exchanged. Conversely if D equals P then D inherits cotransitivity. This is also the classical contrapositive of transitivity of the complement of D. See the [apartness definition](https://unimath.github.io/agda-unimath/foundation.apartness-relations.html).

This criterion distinguishes individual substitutability from a simultaneous permutation. A and C in the single-edge example have different rows, yet swapping A and C together preserves the entire graph. Any invariant scalar assigned to an individual vertex must agree on these two. Different rows therefore need not yield individually identifiable physical roles.

## Collective necessity without an individually forced addition

Consider a separate relaxation in which D lists only required positive distinctions. Seek any cotransitive symmetric irreflexive extension retaining them. For each absent pair, group that pair together and leave every other item alone. Distinguishing different groups gives a valid extension omitting the chosen pair. Hence the intersection of all such extensions is exactly D, for any size. A least extension exists precisely when D is already cotransitive.

When D fails the test, every extension adds something, yet no particular missing distinction is compulsory. This quantifies over all extensions. Requiring a single symmetry-invariant selection would be stronger. On the three-item single-edge example, endpoint exchange swaps the two minimal extensions. The only invariant extension separates all three. A static set of admissible extensions does not imply a selection or an event.

## Reproduction details

The code computes rows as bit sets and checks cotransitivity by coverage of all alternatives by the endpoints of every edge. A subset transform intersects all valid supersets of each pattern. Integer dot products test orthogonality of three unnormalized vectors. Nonzero normalization factors preserve zero dot products. No sampling or threshold is used.
