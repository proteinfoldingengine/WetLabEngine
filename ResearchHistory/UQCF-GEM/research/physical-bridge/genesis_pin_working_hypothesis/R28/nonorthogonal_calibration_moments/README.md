# Exact preparation mismatch beyond orthonormal pairs

**F16/Q02-R28-NONORTHOGONAL-CALIBRATION-MOMENTS · conditional finite quantum mechanics.** [Frozen scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/30a56e7384dbcf99b23b5bcb067cf33eb3d51651/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/nonorthogonal_calibration_moments/SCOPE.md). Extends the signed projector-sum mismatch of §4.36.12 and the orthonormal formulas of §§4.36.13–14.

## Exact reconstruction

Supply four normalized pure preparations x₁,…,x₄ on a common finite quantum interface and a balanced assignment into two labelled pairs. Write Pᵢ for their rank-one projectors, ε=(1,1,−1,−1), H=Σ εᵢPᵢ, and T=‖H‖₁/2. This is the mismatch of the original preparation sums. Orthogonalizing each pair would generally change those sums. H is traceless. Each sign has at most two nonzero eigenvalues: on the orthogonal complement of the positive preparations H is nonpositive, and conversely for the negative ones. Pad with zeros so the possible nonzero spectrum is (p₁,p₂,−q₁,−q₂), all pᵢ,qᵢ≥0. Then p₁+p₂=q₁+q₂=T.

Let G be the four-preparation Gram matrix. If X has the vectors xᵢ as columns, H=XJX† for J=diag(ε). The nonzero eigenvalues agree with those of JG, including multiplicities; this follows from Sylvester's determinant identity. Even for rank-deficient G the characteristic polynomial of JG is λ⁴−sλ²−kλ+D, where

    s = Tr(H²)/2,  k = Tr(H³)/3,  D = det G ≥ 0.

The quadratic Newton coefficient and the cubic coefficient use Tr H=0. The determinant uses det J=+1. If a=p₁p₂ and b=q₁q₂, factoring that polynomial gives a+b=T²−s, ab=D and k=T(b−a). Hence y=T² is uniquely determined on the physical interval y≥s+2√D by

    y[(y−s)²−4D] = k².

On that interval the bracket is nonnegative and increasing; the product is strictly increasing to infinity after its lower endpoint, where it is zero. This also selects the correct root when k=0, namely y=s+2√D, including the degenerate case H=0. The sign of k is irrelevant. At fixed s, T is nondecreasing in |k| and D wherever the data are feasible, by comparing roots above the larger lower endpoint or comparing the endpoint itself. Thus upper bounds on these two summaries give a conservative bound through the same root, capped by T≤2. They need not be jointly attained.

## What the comparison needs

The six pair fidelities determine s. Repeated-index terms in Tr H³ reduce to known fidelities or one; the distinct-index terms are six times the real cyclic triple overlaps weighted by εᵢεⱼεₖ. Thus one real signed combination of the four triples determines k. For a supplied joint comparison, the four-slot antisymmetrizer (1/24)Σσ sgn(σ)Pσ has expectation D/24 on x₁⊗x₂⊗x₃⊗x₄, by the determinant expansion. It commutes with common unitary basis changes. This requires no chosen basis for the readout and still requires four supplied, jointly accessible preparations and an actual comparator. Calibrating the invariant probabilities, error bars and attempt denominators remains experimental work.

If each pair is orthonormal, k=0, s=2−Σcross Fᵢⱼ, and D=det(I−C†C)=1−Σcross Fᵢⱼ+|det C|². This recovers §4.36.13. If rank G≤3, D=0; k can still matter. All expressions are invariant under rephasing and relabeling within either pair. Reversing the pairs flips k and preserves the answer.

## Separate premise-removal controls

1. **The third moment cannot generally be discarded when D and all fidelities are known.** Take unit-diagonal real symmetric Gram matrices with all off-diagonal magnitudes 1/4 and exactly one negative unordered edge. Put that edge within the positive pair, then put it across pairs. Both matrices are strictly positive definite by diagonal dominance. A permutation exchanging labels transports the first Gram matrix to the second, so determinants agree. The fixed pair assignment is not transported. All fidelities agree, s agrees, and the signed cubic moments differ in magnitude: |k|=1/8 versus zero. The unique physical roots differ.
2. **The determinant cannot generally be discarded when k and all fidelities are known.** The same-fidelity orthonormal-pair controls of §4.36.13, with alternate signs around the four-cycle, both have k=0 but differ in D and T. The antisymmetric outcome therefore distinguishes their different calibration requirements without a chosen basis.
3. Identical preparation sums give H=0, while two orthogonal pair spans attain T=2. An exact rank-three control exercises the zero-determinant branch without H vanishing. No acquisition is forced even when the calibrated mismatch is positive; an identity history and a silent comparator remain consistent.

The exact checker compares the sign-graded characteristic polynomial, determinant obtained through permutation moments, the physical-root identity and boundary case spectra. This is a pure-preparation theorem. It does not assert the same sufficient data for mixed preparations, unverified purity, an inherited measurement, or native initiation. Next physical test: a matched attempted-trial stream with independent survival, certified preparation purity, and uncertainty bounds on the signed cubic and antisymmetric probabilities. A valid same-(s,|k|,D) pure-pair counterexample, or failure of the antisymmetric expectation, would falsify the stated reconstruction.

The initial checker used Python sum over symbolic Boolean values and aborted before completing the spectrum control. It was corrected to count with a numeric generator. The corrected exact checker and the matching output are frozen here. No failed mathematical assertion was omitted.
