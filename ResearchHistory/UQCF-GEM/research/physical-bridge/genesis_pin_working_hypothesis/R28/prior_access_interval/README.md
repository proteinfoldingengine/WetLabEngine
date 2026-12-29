# What could certify that this record used to know?

Working R28 §5.10.14.3 · F16/Q02-R28-PRIOR-ACCESS-INTERVAL · unnumbered analytical companion [195] · 28 December 2026 Phoenix

**Answer.** No actual loss follows from a complete static specification alone. There is a strong positive conditional result. One stationary vector has a unique blind context for a fixed record. Every different context improves access. An actual visit to any different context would therefore suffice in that model, even without identifying which one. The vector itself does not require a visit.

Here “had access” means the best available probability of answering the same binary question with the same resources. It says nothing about whether anybody read it. A perfect present transcript can certify earlier access given an independently supported restriction on its source. The transcript alone can be exactly misleading about the source, even granting a blank start, a real write and reversible global dynamics.

## 1. What the negative result covers

Fix the question, reference for its alternatives, carrier identification, priors and admissible readouts. If the complete joint data are unchanged, every score is unchanged. If all the data and readouts are jointly conjugated, the traces are identical. If the premises concern only one internally consistent static object, taking it unchanged at every external label satisfies them. Alternatively there need be no sequence of external labels at all. Internal order relations, conditional states and apparent memories survive that choice. A theory that interprets an internal order as physically realized history makes an additional identification. This argument does not rule out such a theory, relational evolution, or unequal conditional scores inside an eigenstate. It also does not follow from a fixed unlabelled mean alone that conditioned alternatives are fixed.

Below we grant extra structure in successively different tests to locate the missing inference. None of the grants is derived from stationarity. Sections 2 and 3 use stationary vectors. Sections 4 and 5 compare hypothetical histories subject to endpoint or transcript constraints. Their full intermediate states need not be stationary.

## 2. Even every other context can be informative

Exploratory strengthening of the [registered control](SCOPE.md). Supply a context C of dimension three, target X and record A of two levels each, and a three-level B. In X,A,B order take

    L   = (|002⟩ + |010⟩ + |112⟩ + |101⟩)/2
    H_j = (|00j⟩ + |11j⟩)/√2,  j = 0,1
    Ψ   = |0⟩L/√2 + (|1⟩H_0 + |2⟩H_1)/2.

The three data vectors are orthonormal. The marginal of C has eigenvalues 1/2, 1/4, 1/4, identifying its top line without a choice of basis in its complement. This one vector is stationary, for instance under I−|Ψ⟩⟨Ψ|. In the top context X in the computational basis is balanced. The two conditional A states both equal I/2, while their AB purifications are orthogonal. Thus the distinction exists globally even in the blind context.

Condition algebraically on any nonzero effect 0≤E≤I on C. No measurement event is asserted. Write a=E₀₀, b=E₁₁+E₂₂, c=E₀₁, e=E₀₂. Its probability is (2a+b)/4. Within each X value the three AB branch vectors are mutually orthogonal with the same respective norms for either X, so the priors remain equal. Tracing B gives the normalized A difference

    ρ(A|0,E) − ρ(A|1,E) = [[b, c−conj(e)], [conj(c)−e, −b]]/(2a+b).

Consequently the fixed Z answer on A succeeds with (1+r)/2 where r=b/(2a+b). The optimal success is (1+D)/2 with

    D = √(b²+|c−conj(e)|²)/(2a+b),     r ≤ D ≤ √r.

Indeed positivity gives |c−conj(e)|² ≤ 2(|c|²+|e|²) ≤ 2ab. For each r the endpoints are attained, respectively, by diagonal effects and by the outer product of (√a,√(b/2),−√(b/2)), rescaled to an effect. If b=0, positivity leaves only the top projector up to scale. Every other effect gives a strict gain. The entire orthogonal complement gives perfect recovery, even unresolved. No uniform positive gain holds for all different contexts since r can approach zero. “Different” excludes mere rescaling of the same effect.

This needs no choice of a preferred *other* context, graph, direction or threshold. It does supply the factors, the question, and for the historical reading a present top context and occurrence of a distinct predecessor. Remaining in the top context is consistent with all static data.

## 3. Does a stationary propagation constraint supply the missing step?

Use three context labels and now three data qubits X,A,B. Set ψ₀=Φ⁺(XA)|0⟩_B, ψ₁=SWAP_AB ψ₀ and ψ₂=Z_A SWAP_AB ψ₁. Replace the last operation by Z_B in the rejecting control. With U_j the indicated unitaries, put

    Ω = Σ |j⟩ψ_j/√3,   D_j = |j⟩⊗I − |j+1⟩⊗U_j,   G = Σ D_j D_j†.

Each D_j† annihilates Ω. The reversed edge using U_j† has matrix −D_j U_j†, leaving G exactly unchanged. With the same target and Z decoder the optimal scores on A are (1,1/2,1) and (1,1/2,1/2). In the middle A is fixed, while X and B are entangled. Whenever A shares the Bell pair the Z correlation is perfect.

Designate the middle as present. For a compulsory arrival along one edge, the guaranteed earlier score is the smaller neighbor score. It is 1 in the first case in either orientation, but 1/2 in the second. Permit staying and both guarantees fall to 1/2. G enforces the conditional relation in its zero space. It does not force the physical occurrence of the edge. In particular no unique ground state is needed or claimed.

## 4. Exactly how much earlier access can identical endpoints conceal?

On an n-dimensional space let Δ=ρ₀−ρ₁ for two equally probable density matrices. The available effects belong to a fixed unital complex star subalgebra A. Write

    d = max Tr(EΔ) over 0≤E≤I in A,
    K = {rank P : P a projection in A},
    B = max over k in K of Σ_{j=1}^k λ_j↓(Δ).

The present optimum is (1+d)/2. Among continuous common unitary paths starting and ending at I, the set of possible maximum successes along the path is exactly **[(1+d)/2, (1+B)/2]**. The same range is attained using only paths that retrace their outward leg. A final identity acts identically also on correlations with a spectator. This is a range over rival histories, with the current score included in the peak, not an inference that a history occurred.

**Proof.** Each effect is an integral of its spectral threshold projections in A. For a projection of rank k, its diagonal in an eigenbasis of the rotated difference has entries in [0,1] summing to k. The largest weighted sum fills the top k slots. A unitary can align the top eigenspace of the selected size with an allowed projector of that rank, including any required choice within a tie. This proves the upper bound and attainability. Join the identity to that unitary by exponentiating a Hermitian logarithm with the appropriate factor i. The optimum varies continuously by compactness. Its running maximum is continuous, starts at the present value and reaches the bound. Turn back at any desired running maximum and undo the path. No loop can lower the peak below its starting value.

**Even motion can be silent.** If B>d then Δ is outside A, since otherwise its positive spectral projection attains the unrestricted optimum. By the finite-dimensional double commutant theorem some Hermitian H in the commutant fails to commute with Δ (take real or imaginary part). A sufficiently short exp(itH) excursion and return changes Δ while preserving every A statistic of each alternative throughout. This is stronger than merely taking a constant rival.

For distinct pure alternatives and a nonscalar algebra every nontrivial rank gives B=√(1−|⟨b,z⟩|²), since only ±B are nonzero eigenvalues. Model the §5.10.16 twins with h=e₀, b=(e₀+√2 e₁)/√3 and z=(e₀+√2 e₂)/√3 in dimension five. For the binary algebra generated by |h⟩⟨h|, d=0, B=√8/3. Phasing h moves the pair silently. The range is 50% to about 97.14%. These reproduce the three squared overlaps only. Under the stronger supplied calibrations of §5.10.16.45 the present twin optimum already reaches that ceiling, so strictly better prior success is impossible in this class.

Mixed control with ρ₀=diag(4,3,2,1)/10, ρ₁=diag(1,1,3,5)/10 and the binary algebra testing the third coordinate gives d=1/10. Ranks 0,1,3,4 give B=2/5. The unrestricted contrast 1/2 requires rank two and is unreachable. This rejects substituting unrestricted distinguishability in general.

## 5. A blank transcript becomes perfect while the proposed source may stay blind

Additional exploratory stress test. On qubits X,S,A,B,R start from Φ⁺(XS)Φ⁺(AB)|0⟩_R. X is an untouched target read in Z, A the proposed source, R the new transcript. On SA set

    v = cos α |10⟩ − sin α |01⟩,    F = I − 2|v⟩⟨v|,     0≤α≤π/4,
    U(t) = cos t I − i sin t F,    V = U(π/2),    C(s) = exp(−is Z_S Y_R).

Apply the cumulative unitary U(t)C(s) along the three segments
(0,0) → (π/2,0) → (π/2,π/4) → (0,π/4).
During the middle segment the physical increment is generated directly by V Z_S Y_R V†. This conjugation specifies one generator, without a chronological undo and redo. For α=0 the generator is Z_S Y_R. For α=π/4, F is SWAP and the generator is Z_A Y_R. The final map is exactly C(π/4) for every input.

For X=x the transcript is r_x(s)=cos s |0⟩+(−1)^x sin s |1⟩. At the end these are orthogonal. Before the left factor U(t), the conditional SA data are |x⟩⟨x|⊗I/2. Only 01 and 10 mix with transition probability sin²t sin²(2α). The A difference is that probability times Z. Thus A begins and ends blind and its peak success ranges continuously from **1/2 to 1**. At one extreme the actual write bypasses A completely. At the other, A has perfect access and directly supplies the write.

All paths agree at every corresponding point on both complementary marginals

    ρ_SA = I/4,     ρ_XBR = Σ_x |x⟩⟨x| ⊗ (I_B/2) ⊗ |r_x⟩⟨r_x| / 2.

They even have identical complex inner products between any two path states. In the initial Bell expansion the X and B labels force matching SA indices, the transcript overlap is cos(s′−s) for either x, and Tr(F)=2. Hence

    ⟨Ψ(t,s)|Ψ(t′,s′)⟩ = cos(s′−s) [cos(t′−t) − i sin(t′−t)/2].

The intermediate cross correlations, including XA, and the generator are free to differ. Full intermediate tomography with the carrier identifications could distinguish these histories. Equality of the two marginals is not equality of every marginal. The example preserves information globally and allows a genuine write, a stronger grant than a static appearance of memory.

## 6. What evidence would suffice?

If at a justified earlier cut the two transcript states can only arise from the two earlier A states through a common channel acting on A, trace distance cannot increase. This follows by pulling each transcript effect back through the unital positive adjoint. The source restriction must be independently warranted, for example by an isolated write with fixed uncorrelated auxiliary inputs. A fitted channel between abstract state pairs does not establish a historical cut or physical provenance.

Let D_R be transcript trace distance, d_now current A contrast for unrestricted local readout, and ε₀, ε₁ upper bounds on the trace distances between actual and channel-predicted transcript states. All trace distances use half the trace norm. The triangle inequality then guarantees a drop in optimal success of at least

    (D_R − ε₀ − ε₁ − d_now)/2

when this is positive. For a restricted earlier algebra, the needed condition is that the pullbacks of the relevant transcript effects are allowed there. A perfect isolated copy with a blind present source certifies a drop of 1/2. Blankness, accuracy and reversible global evolution alone cannot certify that source. Even the positive test establishes prior ability, without an act of reading.

## Reproduction and scope

Run `python3 -B verify.py` with SymPy (tested with 1.14.0). Compare with [REPLAY.txt](REPLAY.txt). Two clean runs agreed byte for byte. The exact checks cover the twins, restricted mixed ranks, the coefficients of a general Hermitian context effect, six clock scores and reversal, and three write paths with seven samples and 49 ordered complex overlaps each. The continuum claims use the proofs above. [Scope](SCOPE.md) preceded computation. The general effect family and five-qubit test extend it and are exploratory. No empirical result, priority claim, adopted revision, derived partition or initiation law is asserted.

**Background.** [Page and Wootters, stationary correlations](https://doi.org/10.1103/PhysRevD.27.2885), [Aharonov et al., history states](https://arxiv.org/abs/quant-ph/0405098), [Watrous, Theorem 3.4 on discrimination](https://johnwatrous.com/wp-content/uploads/TQI.pdf#page=136), [Daftuar and Hayden, variational principles](https://arxiv.org/abs/quant-ph/0410052). These supply standard tools and context. The specific controls and inferences are argued above.
