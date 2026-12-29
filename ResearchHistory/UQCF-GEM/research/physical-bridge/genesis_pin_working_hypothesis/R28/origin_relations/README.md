# Can existing relationships distinguish accounts of their own origin?

Working R28 §5.10.14.5 · F16/Q02-R28-ORIGIN-RELATIONS · analytical companion [195] · 28 December 2026 Phoenix

**Partly.** A present quantum state can exclude whole classes of explanations, identify a uniquely related pair, and sometimes require the involvement of one carrier *if a particular kind of write took place*. It can also preserve every relationship under an exchange of proposed source and recipient. In that case no further analysis of the same data can determine the direction.

We first analyze the actual mathematical family in [§5.10.14.4](../exclusive_access/README.md). The three-qubit construction below is a separate control. No additional probe, intervention, hidden trajectory or new state is inserted into the inherited data. We work within finite-dimensional quantum mechanics. The elementary carriers are given. We can scan all their groups and all choices of receiver. An abstract state matrix alone does not specify the physical carriers.

## 1. A question about a present state, with no selected interaction

Let τ be the current state of a candidate group S, a record R, and everything else E. Denote the dimension of S by d. For each candidate S and R compute

    b(S,R) = sum of the d largest eigenvalues of τ_SR.

This is intrinsic to the specified marginal. A useful interpretation is the greatest probability of any single pure outcome on R obtainable under arbitrary unitary redescription of SR. Pulling a rank-one test on R back gives a rank-d projector. Conversely any such projector can be rotated onto S times a line in R. In the eigenbasis of τ_SR its diagonal entries lie in [0,1] and sum to d, proving the formula. No particular rotation needs to have occurred.

**Now grant a hypothesis to test.** R was initially pure and uncorrelated. The earlier state on SE is unrestricted. An arbitrary common reversible unitary on SR produced the present state, leaving E untouched. There are no extra inputs, environment changes or discarded systems. This is a candidate model, not an inference from τ.

This hypothesis fits exactly **if and only if rank(τ_SR) ≤ d**, equivalently b=1. Necessity follows because the input occupies S times a single line on R. For sufficiency, contain the local support in a d-dimensional subspace and rotate that subspace into S times a fixed line. Positivity puts the entire joint state in the local support tensored with E, so this inversion also works in the presence of arbitrary pre-existing correlations with E. Reverse the rotation. No new ancilla is required.

For several labelled present states requiring a common unitary, apply the rank test to any strictly positive mixture. Its support is the span of their supports. This is a way to test the supplied family. No mixture has to be physically prepared. If the occupied inputs are specified coherently, a single inverse that puts their span into the blank subspace works on all superpositions and untouched references as well. The inverse need not recover an independently fixed earlier state. If one is known, impose that additional constraint separately.

**Accuracy without a threshold.** Use squared fidelity F(ρ,σ)=‖√ρ√σ‖₁². For any subspace with projector P, the largest squared fidelity from τ to any state supported there equals Tr(Pτ). The two-outcome support test bounds it above. A purification of τ projected onto that subspace and normalized has squared overlap Tr(Pτ), proving attainability (zero is immediate). Apply this with P on SR tensored with identity on E. Maximizing over rank-d projectors gives b exactly as the best squared fidelity to the entire candidate class. This is model fit, not a probability that a particular history occurred.

## 2. Which carriers are indispensable?

Enlarging S cannot remove a feasible explanation. The same unitary can ignore the extra carriers. Assuming at least one feasible explanation, A participates in every allowed source group exactly when the entire group avoiding A fails. With qubit R and other qubits, test

    rank(τ_all except A) > dimension of all carriers except A and R.

If A alone is feasible too, it is the unique smallest possible participant set. This does not force A to be the last writer or to have transmitted anything. The empty group is permitted and works exactly for already pure R.

**Pure-whole obstruction.** For a pure global state of at least three qubits, the left rank is at most two by Schmidt decomposition across A. The dimension on the right is at least two. Thus no one other qubit is indispensable under the broad blank hypothesis, even when every correlation of that pure whole is available. This does not hold for arbitrary unequal dimensions or more restrictive interactions. The set of possible explanations can expand when more carriers are allowed to participate.

If the supplied family has two branches with perfectly orthogonal R outputs, their SR supports lie in orthogonal R sectors. A common inverse to a blank R then places them on orthogonal S supports. S could distinguish those labels before the hypothetical write even if S alone is blind now. This conditional inference uses both the branches and the common inverse requirement.

## 3. A narrower hypothesis keeps the answer at the source

Suppose R is a qubit. A sharp retained copy means that one nonconstant yes-or-no question at S agrees perfectly with a binary basis question on R. With P a proper nonzero projector on S and Q a line on R the agreement subspace is

    C(P,Q) = P ⊗ Q + (I−P) ⊗ (I−Q).

A state fits this explanation exactly when supported there. A controlled copy from a blank has that range. A controlled inverse erases the R answer and keeps the control sectors. This is a statement about retaining the answer, not about preserving every coherence of S in isolation. By §1 the best squared fidelity for these particular questions is Tr[C(P,Q)τ_SR]. Optimize over P,Q if no basis is specified.

**Two qubits cannot orient this relationship.** In aligned bases the support is contained in span{|00⟩,|11⟩}. The aligned swap fixes that subspace pointwise, preserving even correlations with every spectator. Either controlled direction can invert the same state to a blank at the other end. More generally, the two directions define exactly the same set of possible final states. The unrestricted blank test is also symmetric for equal dimensions because the joint spectrum and the rank budget agree.

For a two-qubit pair write Tᵢⱼ=Tr[τ(σᵢ⊗σⱼ)] with the three Pauli matrices. Maximizing over axes a,b gives the best squared fidelity to a retained copy in either direction,

    c = max (1 + aᵀ T b)/2 = (1 + largest singular value of T)/2.

A simple top singular value identifies the two axes up to coordinated signs. Transposition under exchange preserves the score, even with noise. This result addresses freely oriented binary questions. Other physical laws or a privileged readout basis would change the hypothesis.

## 4. Reanalyzing the existing two-writer states

Use R's answer basis |+⟩, |−⟩ from §5.10.14.4 and denote these by |0⟩, |1⟩ in the following display. The original final alternatives are

    vₓ = |x⟩_A |x⟩_R gₓ,      gₓ = (|0…0⟩ + (−1)ˣ|1…1⟩)/√2,   m≥2.

Use their equal-weight mixture for numerical scores, or their span for exact common support. The two original generators agree on every occupied trajectory. Nothing computed solely from those trajectories can separate them.

**Look for relationships first.** Every single qubit is maximally mixed. Scanning every unordered pair gives two disconnected complete graphs of perfect binary agreement, one on A,R and one on the m group qubits. Within the group the shared question concerns the common computational bit, which is independent of x. Every cross pair is maximally mixed and has c=1/2. For m>2 the two-vertex component is unique by size. For m=2 the size test ties. Neither orientation of A,R can be selected, since even each vₓ is fixed by their aligned exchange.

**Allow every subset as an explanation for R.** A alone can supply a retained copy. Among subsets of the group that omit A, any nonempty proper subset of k qubits has joint state with R

    [(|0ᵏ⟩⟨0ᵏ| + |1ᵏ⟩⟨1ᵏ|)/2] ⊗ I_R/2.

The two label reductions coincide. The rank is four, independently of k. The group state remains correlated for k≥2. It is not I/2ᵏ for k>1.

| Candidate excluding A | Rank with R | Best blank fit b | Can retain the answer x? |
| --- | ---: | ---: | --- |
| No carrier | 2 | 1/2 | No |
| One group member | 4 | 1/2 | No |
| At least two, fewer than m | 4 | 1 | No |
| All m members | 2 | 1 | Yes, by the product of X operators |

Every group containing A is feasible. The middle row with at least two but fewer than m exists first at m=3. For m≥3 the minimal source sets by inclusion are **A alone and every two-member subset** under the broad blank model. Under retained copying they are **A alone and the complete group**. No selected interaction or input phase was used to enumerate them.

**Why can two blind members be consistent with having written the answer?** Let u denote the common group bit in each term of the superposition. Undo the proposed write on just B₁,B₂,R by the reversible permutation

    (u,v,r) ↦ (u,r,u XOR v).

On the occupied terms it sends (u,u,x) to (u,x,0). The inverse puts x back into R and restores the repeated bit. The phase, all other carriers and their correlations are respected by linearity. The same operation works for both labels and every superposition. The proposed past differs from the original fixed input, so this third route fits the endpoint test only. The two original writers remain indistinguishable even with their original fixed input and complete occupied trajectories.

## 5. Control with a unique pair and no favored individual

This separate three-qubit example tests whether existing relationships can exclude a competitor without first selecting the pair. In A,R,B order take

    f₀ = (3|000⟩ + |110⟩)/√10,    f₁ = (|001⟩ + 3|111⟩)/√10,
    τ = (|f₀⟩⟨f₀| + |f₁⟩⟨f₁|)/2.

Every single qubit is I/2. The AR marginal has spectrum (4/5,1/5,0,0) and correlation matrix diag(3/5,−3/5,1). Both other pairs have spectrum (9/20,9/20,1/20,1/20) and correlation matrix diag(0,0,4/5). Scanning all pairs yields b=c=1 for AR and 9/10 for the others. The top axes of AR are unique up to relabelling. Thus the relationships select the pair without selecting a source direction. If R is designated as recipient under the three-qubit blank hypothesis, A is indispensable. Designate A instead and R is indispensable. Exchanging A,R fixes both vectors, including all correlations with B. No calculation on this same state breaks their symmetry.

For τ(t)=tτ+(1−t)I/8, 0≤t≤1, the two scores on AR both equal (1+t)/2 and those on either other pair equal 1/2+2t/5. The difference is t/10. The unique ranking survives every t>0, although no exact blank fits for t<1. This distinguishes a stable ranking from a stable exact exclusion. No tolerance is chosen.

**Rejecting control.** Purify τ as (f₀|0⟩_D+f₁|1⟩_D)/√2. This hypothetical extension leaves every ARB datum unchanged. B alone still scores 9/10, but BD now scores 1 for the blank test by §2. The extension changes the candidate universe. It is not used as a probe of the original data.

## 6. What the relationships settle

A stationary state may be compatible with no asserted event at all. Every formula above can hold in that description. The rank test excludes whole groups only relative to the stated blank, closure and locality conditions. The sharper copy test requires retention of an answer. Origin stories that predict the same full supplied data are observationally equivalent on those data. In the examples one can recover an unordered partnership, and even a conditional necessity, without recovering an arrow of causation. This does not rule out causal inference under independently supported source restrictions.

**Reproduction.** [Prospective scope](SCOPE.md) · [Exact script](verify.py) · [Replay](REPLAY.txt). Run `python3 -B verify.py` with SymPy 1.14.0. Two fresh runs agreed byte for byte. The checks cover 120 source groups including empty sets across m=2,3,4,5, every pair in those examples, the common inverse on the two code columns, the three-qubit control at five noise weights, and its separate purification. The proofs cover the continuous and arbitrary-size statements. No experimental, adoption or priority claim.

**Context.** Related tools include [Ticozzi and Viola on purification and cooling](https://arxiv.org/abs/1403.8143), [Herbut and Damnjanović on mixed-state twin observables](https://arxiv.org/abs/quant-ph/0004085) and [Ried et al. on the assumptions in quantum causal inference](https://arxiv.org/abs/1406.5036). This application compares two precise hypothesis classes on the same finite data.
