# A closed comparison can be nontrivial while every density stays fixed

F16/Q02-R28-RECIPROCAL-COMPARISON-LOOP · analytical companion [195] · 29 December 2026 Arizona

## Question and boundary

Can an unordered family single out anything other than identity when a comparison returns to its starting subspace? **Yes for the algebraic comparison below. No physical departure follows.** Its squared return even has the same projective extension for every reciprocal rule restricted to the two endpoints. A rule using the whole family can make every return the identity instead. No map is postulated to occur.

Use the §4.11 example in [working §5.10.14.12](https://github.com/proteinfoldingengine/WetLabEngine/blob/2d04338a8ff7209a8ab40ffa18c0eba967a1d16c/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#5101412-what-can-two-disjoint-groups-agree-on). This takes up the last question in [#732](https://github.com/proteinfoldingengine/WetLabEngine/pull/732) without needing that paper's common-scalar theorem. This test concerns a product in one existing matrix family. Independent scalar agreement over a variable test sphere and reconstruction from pooled data are separate questions.

## 1. What is fixed by the input?

In proof coordinates let Bᵤ = 4ρᵤ − I = σᵤ ⊗ diag(p,−q), 0 < q ≤ p < 1, for the three orthogonal unit directions x,y,z and h = −(2x+3y+6z)/7. Here σᵤ is the Pauli matrix along u. The common complex carrier and quartet are supplied. No tensor decomposition or ordering is supplied to a comparison rule. Normalized trace products of B recover the real dot products, so h is the only member overlapping all three others after centering. The remaining triple is intrinsic. Take

    Sᵤ = sign(Bᵤ),     Pᵤ = (I + Sᵤ)/2,     Eᵤ = ran Pᵤ.

These are static matrix functions, without measurement or postselection. Each E has dimension two. In proof coordinates Sᵤ = σᵤ ⊗ Z. The anticommutator is 2(u·v)I. It gives Pᵤ Pᵥ Pᵤ = cᵤᵥ Pᵤ, cᵤᵥ = (1+u·v)/2 > 0. Thus Vᵤᵥ = Pᵤ Pᵥ / √cᵤᵥ maps Eᵥ isometrically onto Eᵤ and Vᵥᵤ = Vᵤᵥ†. These are partial isometries on the ambient space. Matrix products here have no temporal interpretation.

## 2. The intrinsic product

For any ordering a,b,c of the orthogonal triple set C = Sₐ Sᵦ S𝒸. In proof coordinates C = ±iD with D = I₂ ⊗ Z. It commutes with every ρ, C² = −I, and C† = −C. The sign depends on orientation. Expanding the middle projections and using anticommutation gives

    L = Vₐᵦ Vᵦ𝒸 V𝒸ₐ = 2√2 Pₐ Pᵦ P𝒸 Pₐ = Pₐ (I+C)/√2,
    L² = Pₐ C.

Indeed the single Sᵦ and S𝒸 terms vanish between the Pₐ factors and Sᵦ S𝒸 = Sₐ C. Each sector contributes one dimension to Eₐ. The eigenvalues of L there are exp(±iπ/4). The squared trace modulus of L is 2, while for any scalar unitary on that two-dimensional subspace it is 4. This order-independent difference is a property of the original projectors alone.

## 3. Is this an artifact of the chosen endpoint rule?

Consider any rule Jᵤᵥ from the two ordered density matrices alone, defined on their simultaneous unitary orbit. Require that it map Eᵥ isometrically onto Eᵤ, transform by conjugation under a common unitary, and satisfy Jᵥᵤ = Jᵤᵥ†. We extend each map by zero off its domain subspace. These are conditional mathematical requirements. They are not physical axioms. No smoothness, preferred basis, direction of travel or optimization is required.

For p > q the centered square determines the two sectors. Every independent scalar phase on each sector fixes the inputs. Hence Jᵤᵥ Vᵤᵥ† on Eᵤ must preserve its two sector lines, and acts by phases. For p = q the stabilizer of two orthogonal leaves is larger. In that case Bᵤ = p Sᵤ. The anticommuting involution Sᵥ identifies Eᵤ and its orthogonal complement. Any unitary on Eᵤ extends to the complement by conjugating it with Sᵥ. This extension commutes with both involutions. Thus Jᵤᵥ Vᵤᵥ† must be scalar on Eᵤ.

A half turn about u+v exchanges the two leaves and preserves sectors. Covariance transports the phases unchanged to the reverse edge. Reciprocity conjugates them. They must therefore be signs. Conversely the allowed signs times V are valid rules on this orbit. All ordered orthogonal pairs are related by proper rotations implemented on the first proof factor. Therefore a single endpoint rule uses the same signs on all three edges. Even allowing different signs on different edges would leave the following square unchanged.

**Conclusion.** For every such rule, the squared return on Eₐ is exactly Pₐ C. Its return has squared trace modulus 2, since inserting opposite signs changes the two eigenvalues from a relative phase of i to one of −i or vice versa. It cannot be scalar. At balance all edge phases must coincide across the two lines, so projective nontriviality survives even without reciprocity, although exact equality of the square can then acquire an overall phase.

## 4. Does the square extend to the whole carrier?

Among unitaries commuting with all four densities, its extension is unique. Commuting with the leaves implies commuting with their signs and hence with C, so the two sectors are preserved even at balance. On either sector the Pauli triple has only scalar commutant. Thus the full commutant consists exactly of the two sector scalars. Restriction to Eₐ fixes both, since it meets each sector in one line. Consequently the extension is C itself. Changing the starting leaf or reversing order leaves the same projective class [C] = [D]. This is the unique nonidentity element of order two in the projective unitary commutant, a circle of relative phases. It is not a unique choice among all nonidentity symmetries. This characterization uses no externally fixed coordinates.

## 5. Attempts to defeat the conclusion

* **Allow the whole family.** Put Gᵤᵥ = Vᵤₕ Vₕᵥ, with Vₕₕ = Pₕ. The intrinsically identified hub is available to this rule. It is reciprocal and covariant. But Gᵤᵥ Gᵥ𝓌 = Gᵤ𝓌 by cancellation, so every loop is flat. This uses the very same input family. Locality of each rule genuinely matters.
* **Drop reciprocity at p > q.** The square of one centered endpoint recovers D by ordering its distinct squared eigenvalues. Multiplying every directed leaf map by exp(−iπD/12) cancels the canonical return for C = iD. It fails reciprocity and fails to cancel the reversed loop. The correction is a matrix function, not a proposed generator.
* **Keep every density fixed.** Both I and C conjugate the original quartet, every product and every element of its generated algebra to itself. Both preserve all global information as simultaneous unitaries, far stronger than matching spectra. They differ algebraically as operators modulo phase. Their adjoint actions differ on off-sector coherences in the full ambient algebra, but no such coherence is supplied by the quartet. No observation of a past action can be inferred. The normalized projection product is defined algebraically even in a strictly static realization.

## 6. Could a finite unordered record reveal the symmetry?

A stronger negative conclusion follows. In any finite-dimensional matrix family, let U fix every input by conjugation. Suppose a rule assigns an unordered finite or countable set of matrices to the data and is equivariant under simultaneous unitary conjugation. **U must fix every output individually.** The rule need not be continuous.

To prove this, write U = Σⱼ exp(iθⱼ) Qⱼ with its distinct spectral projectors. Each Qⱼ is a polynomial in U and commutes with every input. The entire set of unitaries U(s) = Σⱼ exp(isθⱼ) Qⱼ, 0 ≤ s ≤ 1, fixes the data. For any output A, its conjugates by U(s) all belong to the same countable set. If UAU† differed from A, their continuous distances from A would include a nondegenerate interval, which is uncountable. This contradiction proves the assertion. The parameter proves connectedness and has no temporal role. The same argument applies to any output set with no nontrivial connected subset.

For this quartet the absolute overlaps also distinguish the three leaves individually. Even a setwise unitary symmetry fixes the quartet pointwise. Hence neither C nor any other symmetry can nontrivially permute a finite family of covariantly derived matrix records. The pointwise premise matters in general. On the unordered two-element family of orthogonal rank-one qubit projectors the rule returning that family is equivariant, and a swap permutes the outputs.

**Sharpness and next question.** At the level of cardinality one can take all Hermitian matrices A of Hilbert–Schmidt norm one satisfying CA = −AC. This test set is intrinsic because the sign of C cancels. It is nonempty by taking a normalized off-diagonal block plus its adjoint in proof coordinates. C sends each to its antipode, and phase variation gives a continuum of distinct witnesses. The orbit supplies no singled-out matrix or physical occurrence. Can the existing data determine one distinguished orbit of minimal dimension with no choice of an off-sector vector? Test whether several inequivalent orbits remain even after fixing both diagonal supports using the quartet. The identity realization remains admissible.

## Verification and status

See [scope](SCOPE.md), [verifier](verify.py), [replay](REPLAY.txt) and [initial sorting failure](CONTROL_FAILURE.txt). Run `python3 verify.py` with assertions, Python 3.12 and SymPy 1.14. The proof covers all positive parameters stated above. The tests are exact finite controls at two parameter pairs. The projective uniqueness and countable-output arguments were developed after the scope freeze. This is an analytical companion, not a numbered-stage closure, adoption or physical initiation claim. Independent review pending at freeze.
