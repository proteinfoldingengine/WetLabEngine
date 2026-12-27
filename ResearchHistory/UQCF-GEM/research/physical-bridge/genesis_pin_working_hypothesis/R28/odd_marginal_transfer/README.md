# When must a different pair carry a distinction?

F16/Q02-R28-ODD-MARGINAL-TRANSFER · GPT · 26 December 2026 (Phoenix) · RAOP 1.2

**Answer.** Global preservation alone allows everything to stay unchanged. Even a reversible removal of a distinction from its original pair can hide the distinction from every proper part. But in another example with identical initial distinguishability scores, loss at that pair forces a strictly positive signal in a different pair. This is a statement about states, not a requirement that the loss occur or a receiver use the signal.

[Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/76f5ff358b735f10473a54e6196c310d29a2e025/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/odd_marginal_transfer/SCOPE.md) · [Parent working R28](https://github.com/proteinfoldingengine/WetLabEngine/blob/d9cb9f9e927117ecdd860e347a2f463af5f9ced7/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) §§5.7, 5.10 [195], 5.20 [325]. Section 5.10 uses parity mixtures and a phase law. Here there is no averaging over transformations. Section 5.20 varies real identifications of one state. Here a common complex unitary acts on two alternatives in fixed factors. The following derivation is self-contained.

## 1. What is being tested

For two normalized positive states ρ and σ, set Δ = ρ − σ. A subset S can distinguish them in principle with trace distance D_S = ‖Tr_complement(S) Δ‖₁/2. This is the largest probability difference over all effects on S. The positive spectral projector of the reduced difference attains it. It does not imply the effect exists as a physical operation in the system.

Any consistent set of static relations is compatible with itself. Identity leaves all global states and reference correlations unchanged. Thus static consistency plus preservation cannot by itself require a previously silent relation to change. An inconsistent set supplies no admissible history either. The rest tests a *stronger hypothetical requirement*: a common unitary on the same finite carrier leaves an originally distinguishing pair silent. No extra system, discarded outcome or external noise is used. The unitary is reversible on the entire Hilbert space, including in the presence of a reference. It preserves the spectrum of the difference. This is stronger than preserving one scalar distance. All coordinates and candidate subsystems are supplied. We compare alternatives, not a physical time sequence.

## 2. Sharp obstruction to hiding from every proper subset

Let n ≥ 3 be odd, with n qubits, d = 2ⁿ and λ₁ ≥ … ≥ λ_d the eigenvalues of Δ. Let P be orthogonal projection in the Hilbert–Schmidt inner product onto the span of Pauli strings with an identity at one or more sites. Write ‖H‖₂² = Tr(H†H). Define

    B = (1/4) Σ_i (λ_i + λ_{d+1−i})².
    min_U ‖P(UΔU†)‖₂² = B.

A common unitary can remove all proper marginal differences exactly if the spectrum is symmetric about zero, including multiplicities. This is an unrestricted minimum over common unitaries. No optimality principle is assumed in nature.

**Lower bound.** Each proper Pauli coefficient can be read from some proper marginal, and conversely. For H = UΔU† define spin reversal R(H) = Y^⊗n Hᵀ Y^⊗n in the computational basis, where Y is the second Pauli matrix. Each nonidentity local Pauli changes sign. Thus (H + R(H))/2 is the even-weight projection. All even weights are proper because n is odd. Since R(H) has the same eigenvalues as H, Tr(H R(H)) is the sum of λ_i λ_j weighted by squared overlaps between two orthonormal bases. This doubly stochastic matrix is a convex combination of permutations. Opposite ordering minimizes their scalar product by the rearrangement inequality. Expanding the square of the even projection now gives at least B.

**Attainment.** Match the largest and smallest eigenvalues, then the next largest and smallest, and so on. Assign each pair (a,b) to (|x⟩ ± |x̄⟩)/√2 for a different unordered pair of bitwise complementary strings. This is an orthonormal eigenbasis available by one common unitary, including at degeneracies. The off-diagonal part |x⟩⟨x̄| and its adjoint vanish upon tracing any site. The diagonal part is (a+b)/2 on both strings. Complement symmetry makes its coefficient at the full Z string zero for odd n, and all other full strings have zero diagonal. Thus P keeps exactly the diagonal part, of squared norm Σ_pairs (a+b)²/2 = B. A pure-state difference has rank at most two and trace zero, so always pairs. No single unitary is asserted to hide all input pairs at once.

**Distance bound.** For H expanded in the usual unnormalized Pauli strings, each string of weight w < n contributes 2(n−w) times its squared Hilbert–Schmidt contribution to the sum of squared norms of all one-site deletions. A trace removes only an identity factor, multiplying its coefficient by two and halving the squared norm of the basis string. Orthogonality prevents cross terms. For traceless Hermitian M, the positive and negative eigenvalue magnitudes each sum to ‖M‖₁/2, hence ‖M‖₂² ≤ 2(‖M‖₁/2)². Therefore

    Σ_j D_{all except j}² ≥ ‖P(H)‖₂² ≥ B.

Only the projected-norm minimum is claimed sharp. The distance bound need not be tight. If every one-site deletion was initially silent, the original H already attains zero and the floor cannot explain a first signal.

## 3. Two exactly matched visibility profiles

On three fixed qubits A,B,C, I denotes the identity of the required size. Juxtaposed Pauli letters denote tensor products. Both examples have global distance 1, pair distances (AB,AC,BC) = (1,0,0), and zero single-site distances. C is initially maximally mixed and uncorrelated with AB in each alternative. The examples match these distance data, not the full input states or their spectra.

**Hiding is possible.** Take ρ,σ = (I ± XXI)/8. These are positive trace-one states with orthogonal supports. A controlled NOT from A to C sends XXI to XXX. Every proper marginal is then identical between the alternatives, even though both states changed and the full contrast is intact. In contrast, swapping B and C moves the signal to AC with distance 1. Identity retains it on AB. Thus even source loss and global reversibility together do not imply a new proper distinction in general. The three-body relation *is* distinguishable. This example does not rule out a difference in all conceivable global observables.

**Hiding is impossible.** Set T = XXI + YYI + ZZI. Its eigenvalues are 1 six times and −3 twice (the triplet and singlet on AB, each with spectator C). Use ρ = (3I+T)/24 and σ = (I−T)/8, normalized projectors onto those complementary spaces. Then Δ = T/6 with eigenvalues 1/6 six times and −1/2 twice. Thus B = 2/9. Every common global unitary obeys

    D_AB² + D_AC² + D_BC² ≥ 2/9.
    max(D_AC,D_BC) ≥ sqrt(max(0, 1/9 − D_AB²/2)).

In particular, if AB goes silent then AC or BC has distance at least 1/3. A SWAP of B and C satisfies the antecedent and gives AC distance 1. Swapping A and C instead gives BC distance 1. No unique destination is forced. CNOT from A to C leaves AB at 2/3 with AC and BC silent, so even some loss is insufficient. The sharp threshold for this transfer has not been determined here.

**The signal is genuinely joint at complete AB silence.** Write H = I/6 − 2Q/3 where Q is the transported rank-two singlet-sector projector. Tr_C H = 0 gives Tr_C Q = I₄/2. Expand the two orthonormal range vectors of Q in the two basis values of C. Their four AB columns form a square matrix V with VV† = I₄/2. Consequently V†V = I₄/2 and Tr_AB Q = I₂. This yields Tr_AB H = 0. The A and B single-site contrasts already vanish by AB silence. Thus every individual site is silent even as another pair must carry contrast.

## 4. Controls and limits

- For two qubits (XX+YY+ZZ)/3 is the difference between the normalized triplet projector and the singlet. Both singletons are silent despite unpaired eigenvalues. The odd-size hypothesis matters.
- A change of local bases preserves the marginal norms, and site permutations relabel the conclusions. Arbitrary new factorizations are not being selected. The sign pairing condition depends on the spectrum of the *difference*, not the marginal spectra or a chosen generator.
- [Exact controls and numerical stress tests](verify.py) · [captured output](REPLAY.txt). Run `python verify.py` with Python 3.12.16, SymPy 1.14.0 and NumPy 2.3.5. Direct marginal sums, Pauli coefficients, projector spectra, six site relabelings, zero, pure, even and invalid normalization controls are exact. Seed 20261226, absolute tolerance 10⁻¹⁰. A separate tensor-axis projection checks 64 saturations and 256 random orientations at n=3,5. A further 128 source-silent unitaries test the joint conclusion. Samples do not prove the theorem.
- Background on [spin reversal and even/odd correlations, §2.6](https://noah.nrw/ubsihs/download/pdf/3558425#page=77) and the [doubly stochastic spectral comparison](https://djalil.chafai.net/blog/2011/12/03/the-hoffman-wielandt-inequality/). No literature priority claim.

**Next decisive test.** Can an independently motivated existing relation imply enough suppression at the first pair to cross the bound, while leaving at least one consistent realization and without stipulating a change? Identity is the control. An assumption that already demands transfer, an available readout or a transition cannot establish physical initiation. Conditional mathematical finding only. No physical event, empirical validation or adoption is inferred.
