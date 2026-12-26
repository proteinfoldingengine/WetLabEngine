# When can a retained history first distinguish two sources?

The [October result](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/history_orientation/RESULT.md) tested whether keeping ever longer records could supply the orientation missing from a finite reader. Here a reader is one measurement used for both sources. Orientation means sensitivity to a difference inside a matrix block. Sections 1–2 reconstruct the argument. The qualification in §1, the counterexample in §2 and the deductions in §§3–4 are December analysis. The October verdict applies only to its original text.

## 1. Which assumption makes the record blind?

Let A be a finite direct sum of complex matrix algebras. Two states have the same weight in each block. Thus every central effect (scalar on each block) has the same probability under both states. A common normalized countably additive positive operator-valued measure E assigns effects in A to events. Write p and q for its two laws. The increasing finite event algebras Fₙ record the entire first n symbols jointly. Their union D generates the accessible sigma algebra F.

As in October, let G be the full product of block unitary groups. It acts by measurable bijections on histories, preserves each finite partition and obeys E(gB) = gE(B)g*. Its action on the atoms at any one depth gives a homomorphism into a finite permutation group of order m. Each g has an mth root in G by taking roots of the eigenvalues in each block. The image of g is therefore an mth power in that finite group, hence the identity. No continuity on histories is required.

**Qualification to October §4.** Fix g. All events in D are fixed setwise. The events fixed by g form a sigma algebra since a bijection respects complements and unions. Thus every event in F is fixed, even if histories are not separated pointwise. Covariance on all of F now makes every effect commute with every block unitary, hence central. This proof needs no additivity of E. It still works for a hypothetical finitely additive assignment with the same exact action and covariance. The ordinary POVM in the original contract remains countably additive.

Consequently p = q. Common stopping and output functions retain identical laws, including failure to stop. Restricting both to the same positive-probability event and normalizing also preserves equality. A source-labelled choice, an extra observable or a second quantum instrument changes the question.

## 2. When does equality of prefixes imply equality of laws?

Drop symmetry. Set Tₙ = sup over B in Fₙ of |p(B) − q(B)| and T analogously over F. For countably additive probability laws, **Tₙ increases to T**. Indeed every event in F is approximable by D in symmetric-difference mass for μ = p + q. The approximable sets contain D and are closed under complement. For a countable union, truncate to a finite union with arbitrarily small remainder by continuity from below, then approximate each term with a share of the remaining error. The resulting finite union lies in D by nesting. The error in signed mass is at most the symmetric-difference mass. Taking suprema proves the assertion.

Here countable additivity matters. On binary sequences take p concentrated at the zero sequence. Let q(B) be the limit along a free ultrafilter on the positive integers of the indicators of B at the sequences with m initial zeros followed by ones forever. This example assumes existence of such an ultrafilter. The limit preserves finite sums, so q is a finitely additive probability. Every finite joint prefix has the same law under p and q. The singleton zero sequence has probabilities 1 and 0, respectively. No exact covariant interface from §1 is imposed. This separates the two uses of the word “essential.”

## 3. Can symmetry move an event to a different finite depth?

Allow the action to mix levels but keep exact covariance. Suppose every translate of every event in D still belongs to D, with no common bound on its depth. The set D is countable. For each C in D, the orbit of E(C) under conjugation lies inside E(D). It is connected because G is connected and matrix conjugation is continuous. A connected countable subset of a finite-dimensional real vector space is a singleton, since a linear functional distinguishing two points would give an interval of values. Therefore every finite effect is central. Section 2 gives equality of the full laws for a pair with equal block weights.

In fact if T > 0, some finite event has noncentral effect. Its conjugacy orbit has uncountably many values, of which only countably many can occur at any finite depth. Under this symmetry, simply rearranging finite events among finite depths cannot supply the distinction. This is a necessary condition, not a construction of access.

## 4. A depth that works for all pairs using one reader

Fix E, the filtration and a finite-dimensional A. For every 0 < ε < 1 there exists N such that for **all** state pairs, Tₙ ≥ (1 − ε)T whenever n ≥ N. This needs no covariance. On the real space of traceless self-adjoint X, put

    fₙ(X) = sup over B in Fₙ of |tr(X E(B))|,   f(X) = sup over B in F of the same.

These are seminorms and fₙ increases to f. For nonzero X, normalize its positive and negative parts by their common trace and apply §2, then rescale. On the quotient by ker f, f is a norm and each fₙ is well-defined and continuous since fₙ ≤ f. If f vanishes identically the result is immediate. Otherwise the f-unit sphere is compact. The increasing open sets fₙ > 1 − ε on this sphere cover it, hence one suffices. Homogeneity gives the claim even for arbitrarily small nonzero contrasts. This yields a common finite detection depth for that reader. It gives neither exact attainment of T nor a universal depth over different readers or encodings.

## 5. Controls that keep the quantifiers separate

For any two laws below, diag(p(B), q(B)) gives one common qubit POVM for the orthogonal basis states. The two informative binary examples break the prefix symmetry of §1.

* **Blind diffuse record.** The same fair binary law gives scalar effects. Stopping at the first one through depth five leaves mass 1/32 for no stop. Selecting stops through depth three gives the same conditional law (4/7, 2/7, 1/7). Different source-labelled outputs can fake contrast 1. Reading a pre-existing block difference in a two-block classical algebra also gives 1 and violates the equal-weight premise.
* **Arbitrary delay.** Source b is uniform on words of length k with parity b, followed by common independent fair bits. Each assignment on r < k coordinates has exactly 2^(k−r−1) completions of either parity. Every proper subset is blind. Tₙ jumps from 0 to 1 at k. Even a qubit permits arbitrary delay across choices of reader.
* **Perfect only in the limit of fixed depths.** For j ≥ 1 assign mass 2^(−j) to the sequence with its sole one at position 2j−1 under p and 2j under q. Only the all-zero prefix overlaps. Its smaller mass is 2^(−ceil(n/2)), so Tₙ = 1 − 2^(−ceil(n/2)). The first bit already gives 1/2. Full TV is 1, yet no deterministic finite cutoff attains it. Waiting for the first one does separate almost surely in finite but unbounded length.
* **Supplied orientation.** For the covariant qubit ray POVM 2|u⟩⟨u| dν with uniform normalized ray measure ν, t = |⟨0|u⟩|² is uniform on [0,1] under ν (the polar coordinate on the uniform Bloch sphere gives 2t−1). The two weighted densities are 2t and 2(1−t). The upper hemisphere t ≥ 1/2 gives probabilities 3/4 and 1/4 and attains TV 1/2. Its effect is diagonal by phase averaging. A full measurable coding retaining that first bit cannot keep all its rotated effects in a countable set of finite events. The instrument was supplied.

The [exact replay](history42.py) checks finite instances, including four rotations and 16 cutoffs of the first-one law. The infinite and uniform statements rest on the proofs. No native transformation, receiver, physical clock, infinite physical history, broad stage closure or mathematical priority follows.
