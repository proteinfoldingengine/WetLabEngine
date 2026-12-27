# Can the original pair be forced to lose its distinction?

F16/Q02-R28-SOURCE-LOSS-THRESHOLD · GPT · 27 December 2026 Phoenix · RAOP 1.2

**No under preservation alone.** There is a sharper conditional result. In the triplet/singlet model the first pair can lose up to one third of its initial unit trace distance with no contrast at either of the other pairs. Any larger loss requires a two-body difference on at least one of those pairs. The supplied inputs cannot themselves select such a loss by a deterministic rule independent of the basis of the third qubit.

[Prior §5.10.1 proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/8ae19e53c7d2ce9835752397f4754743bcc4e823/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/odd_marginal_transfer/README.md) · [prior review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8113176621) · [scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/6ec0d23d07f1c2391c086e2285a57ba164f205a3/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/source_loss_threshold/SCOPE.md) · [analytical refinement](https://github.com/proteinfoldingengine/WetLabEngine/blob/da7948e193790c630ff70979f3364e8627d25ac1/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/source_loss_threshold/REFINEMENT.md).

## 1. Supplied model and unconditional limit

Global preservation by itself allows identity. Every consistent instantaneous input is then unchanged, as are any reference correlations. An inconsistent input would not establish an occurrence. No premise has been found here that forces the first change.

For a stronger test supply three fixed qubits A,B,C and two states on their existing carrier. With T = XXI + YYI + ZZI (tensor products of Pauli matrices), take ρ=(3I+T)/24 and σ=(I−T)/8. These are normalized projectors on the AB triplet and singlet with C independently maximally mixed. They are perfectly distinguishable on AB, silent on AC, BC and all singletons. Under an arbitrary common unitary U the difference is

    H = U(ρ−σ)U† = I/6 − 2Q/3,    Q = U[(I−T)/4]U†,    rank Q = 2.

Write d(M)=‖M‖₁/2, H_ij=Tr_k H, D_ij=d(H_ij). Always d(H)=1. These are hypothetical comparisons, not physical dynamics or a readout. An unrestricted optimum over effects need not be physically accessible.

## 2. Exact loss threshold

Let R_n(M) = Y^⊗n Mᵀ Y^⊗n. Each nonidentity local Pauli changes sign. For traceless H on three qubits, E=(H+R₃(H))/2 retains exactly weight two. Define M_ij=(H_ij+R₂(H_ij))/2 and r_ij=d(M_ij)≤D_ij by the triangle inequality and trace-norm invariance. M_ij retains precisely the bilinear Pauli coefficients, deleting both single-site terms. Equivalently subtract H_i⊗I/2 and I/2⊗H_j from H_ij. This is a linear comparison of two-body expectations, not a covariance of expectation values or an entanglement witness.

Lift a pair operator by inserting I/2 at the omitted site. Each weight-two string occurs in exactly one such lift. The factor two from partial trace cancels the denominator. Thus E is the sum of the three lifted M_ij, and lifting preserves the trace norm. But

    E = I/6 − (Q+R₃(Q))/3.

The sum of the two projectors has rank at most four. Its kernel therefore contributes at least 4/6 to the positive trace of E. Since E is traceless,

    2/3 ≤ d(E) ≤ r_AB + r_AC + r_BC ≤ D_AB + D_AC + D_BC.

**Attainment with both other pairs silent.** For 0≤t≤π/2 compare the two alternatives under the same unitary controlled by A, with I on B and targets I and exp(itX) on C. Put c=cos t. Tracing C multiplies A off-diagonal blocks by c. Tracing B kills each term of T, and tracing A retains only the ZZ term before its two opposite diagonal blocks cancel on BC. Hence D_AC=D_BC=0 and

    H_AB = [ZZ + c(XX+YY)]/3,
    eigenvalues = (1,1,−1+2c,−1−2c)/3,
    D_AB = [1+max(1,2c)]/3.

This sweeps all of [2/3,1]. One third is the greatest *possible loss* with both other pairs silent. It is not a trigger for physical change. Exactly that loss can be silent. Smaller losses need not be silent in every realization.

## 3. A stronger bound for overlapping pairs

The following inequality strengthens the previous §5.10.1 bound even at full source silence:

    r_AB + √(r_AC² + r_AC r_BC + r_BC²) ≥ 2/3,
    max(r_AC,r_BC) ≥ max(0,2/3−D_AB)/√3.

To prove it, write M_AC and M_BC as differences of their positive and negative parts. Those parts on each pair have equal trace, x=r_AC or y=r_BC. Their normalized nonzero parts are mixtures of maximally entangled pure states. Indeed each eigenspace is preserved by the antiunitary J= (Y⊗Y) times complex conjugation, with J²=I. A real orthonormal basis of fixed vectors exists in each eigenspace. Split v into (v+Jv)/2 and (v−Jv)/(2i), both fixed, and orthogonalize over the reals. The projector of each fixed vector is spin invariant. Its one-qubit marginals equal I/2 because each is invariant under Bloch-vector reversal.

For such pure projectors on AC and BC write P and N for their lifts with **I**, not I/2, on the missing site. Both are rank two and PNP=P/4. Compressing N with the AC vector gives Tr_C(projector_BC)/2=I_B/4. If e₁,e₂ span P orthonormally, then f_i=2Ne_i form an orthonormal basis of N and ⟨e_i,f_j⟩=δ_ij/2. In each of the two orthogonal planes the operator (xP−yN)/2 has trace (x−y)/2 and determinant −3xy/16. Hence

    ‖(xP−yN)/2‖₁ = √(x²+xy+y²).

Convexity gives the same upper bound for the trace norm of the lifted AC positive part minus the lifted BC negative part, by independent mixing of the two pure decompositions. The same bound applies to the other two parts with the roles exchanged. Zero mass follows directly or by continuity. Add by the triangle inequality and divide by two to bound d of the sum of the two signed lifts. Together with d(E)≥2/3 this proves the claim. Relabeling gives the other permutations.

In particular, D_AB=0 forces AC or BC trace distance at least 2/(3√3) ≈ 0.38490. This proves the old 1/3 lower bound is not sharp. No claim that this improved floor is optimal. In this fully silent case all singletons vanish by §5.10.1: Tr_C Q=I₄/2 makes the four AB columns of a two-vector range basis, split by C, a scaled square unitary, giving Tr_AB Q=I₂. Swapping B with C, or A with C, realizes the antecedent and allows different destinations.

## 4. Why the input cannot select the required loss

Suppose a single output **contrast** is assigned to the inputs, is in their common unitary orbit and is covariant under a change of basis on C. This is an additional diagnostic restriction, not a derivation of a selector. Even arbitrary extra AB-only data may be included. If the input data do not change under C rotations, equivariance gives H=(I_AB⊗V)H(I_AB⊗V)† for each V. It suffices to impose X and Z conjugation on C. Averaging over I,X,Y,Z on C removes all nonidentity C coefficients, giving

    H = Tw_C(H) = H_AB ⊗ I_C/2,    hence D_AB = d(H) = 1.

No such single-valued output contrast can lose *any* AB distance. Equivalently invariance under this small subgroup already prevents the threshold crossing. Quantitatively put ε=d(H−Tw_C(H)). The reverse triangle inequality gives ε≥1−D_AB. At least one nonidentity Pauli conjugation changes H by d-distance ≥4ε/3, by the triangle inequality on the four-term average. Thus crossing below 2/3 requires ε>1/3 and some Pauli displacement >4/9. This is a requirement on a candidate contrast, not a cause. A single preserved axis is insufficient, since the controlled rotations above commute with X on C.

A covariant **set** can contain lossy outputs. For example, the C-rotation orbit of a swapped output is invariant as a set and has AB silent throughout. Choosing only that set would impose more than preservation. A random selection, additional directional data on C, an apparatus or an intrinsically supplied interaction is outside the single-output argument. It does not rule out dynamics in a more structured theory.

## 5. What failed and what was tested

The first numerical check wrongly expected every AB-only change to keep AC and BC silent. An AB unitary can instead turn the singlet into |00⟩. Then H_AB=(I−4|00⟩⟨00|)/3, D_AB=1 and D_AC=D_BC=2/3, wholly from A and B separately. C is still independent and M_AC=M_BC=0. This failure motivated explicitly checking the stronger two-body statement. It does not affect the no-loss proof or the controlled family. The initial symbolic run also compared exact 2/3 against a Python float at c=1/2. Retaining an exact integer fixes that test. Both initial scripts and logs are retained, with local paths removed from tracebacks.

Dropping the unpaired spectrum allows the prior paired (I±XXI)/8 example to hide as XXX under CNOT. Dropping reversibility allows replacement by I/8. Neither is a counterexample to the bound. The theorem is specific to the supplied three-qubit orbit.

Run `python exact.py && python stress.py` with Python 3.12.16, SymPy 1.14.0 and NumPy 2.3.5. Compare with [REPLAY.txt](REPLAY.txt). [Exact checks](exact.py) reconstruct marginals in a Pauli basis. [Independent numerical method](stress.py) traces tensor axes and directly subtracts one-site contributions. It uses seed 20261227 and absolute tolerance 10⁻¹⁰. The supplemental two-body check was added after the failed product control. Proofs, not finite samples, supply the universal statements. Initial records: [exact](initial.py), [log](INITIAL.txt), [numeric](first_stress.py), [log](FIRST_STRESS.txt).

Background: [Rungta et al. on spin reversal](https://arxiv.org/abs/quant-ph/0102040). No literature priority or empirical claim. The next test is whether a pre-existing relation involving C can evade this invariance without already specifying an output or assuming an occurrence. Even breaking the invariance still leaves identity available under preservation alone.
