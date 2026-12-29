# When can a fixed state hide a difference in its relationships?

F16/Q02-R28-STATE-PRESERVING-RELATIONS · Working R28 §5.10.14.10 · 29 December 2026 · analytical companion to [195]

A comparison can be invisible to every individual test and visible to a product of two. There is a sharp limit on how long the shortest detecting product can be. But the comparison holds one copy of a relationship fixed. Without that identification, a simultaneous change of coordinates preserves every moment, including those of long products.

## Inputs and the extra premise

Use a density matrix ρ of rank r on a complex space of dimension n, and the supplied Hermitian matrices A₁,…,Aₘ. Let S be the range of ρ. A word W is a product of these matrices, including the empty product I. Length counts algebraic factors, with no temporal meaning. Let U be any unitary with UρU†=ρ and write α(W)=UWU†. We compare descriptions, without assuming an operation takes place. Nothing here chooses U. A common conjugation preserves inner products and all information in the full tuple up to a change of coordinates. Preserving ρ alone need not preserve correlations with additional systems, which are outside the stated data.

Every simultaneous moment is identical, since Tr(ρ α(W))=Tr(ρW). This includes all polynomials in the tuple and their adjoints. Now supply a different rule, pairing an unchanged copy of W with α(W) in common coordinates. Define its defect

    d(W) = Tr ρ (α(W)−W)†(α(W)−W)
         = 2 Tr ρ W†W − 2 Re Tr ρ W†α(W).

The second equality uses invariance. Thus the original word serves as its own comparison factor. A positive defect detects a difference in this mixed pairing. It is neither a probability nor an observation of change. For a non-Hermitian word, at least one of its Hermitian real and imaginary parts has positive defect if the word does. Holding one factor fixed is extra comparative structure even if both expressions use only existing matrices.

## Exact criterion for a specified U

Put K₀=S, Kₖ₊₁=Kₖ + Σⱼ Aⱼ Kₖ and K=span of all WS. Write Δⱼ=α(Aⱼ)−Aⱼ. For any integer L≥1,

    d(W)=0 for every word of length ≤L  ⇔  Δⱼ K_{L−1}=0 for every j.

Indeed, d(W) is the squared Hilbert–Schmidt norm of (α(W)−W)√ρ, so it vanishes exactly when the difference annihilates S. For a suffix V of length at most L−1, equality on S for V and AⱼV gives Δⱼ V S=0 by subtraction. Conversely, induct on length using α(AⱼV)−AⱼV = α(Aⱼ)(α(V)−V)+ΔⱼV. This also proves that **all** word defects vanish exactly when all Δⱼ annihilate K. No condition that α preserve the generated algebra is necessary. In this case every mixed pairing Tr ρ C†(α(W)−W) vanishes, even for arbitrary fixed C.

### Sharp depth

For n≥2 any positive defect has a witness of length at most **max(1,n−r)**, meaning the shortest detecting word obeys that bound. For full rank the generator test already compares whole matrices. Otherwise let L=n−r and assume silence through L. If any growth step has stopped by K_{L−1}, this space is already invariant and equals K. If not, its dimension is at least r+L−1=n−1. Every Δⱼ is Hermitian and traceless, supported on the orthogonal complement of that space. A traceless Hermitian matrix supported on at most one dimension is zero. Either way every word is silent. At n=1 all comparisons are trivial.

For r<n take r−1 isolated occupied vectors and a path of length L=n−r edges, occupied only at its first vertex. Give the r occupied vectors equal weights. Use a single Hermitian adjacency A and change the sign of the last vertex by U. For k<L the path cannot reach that vertex, so d(Aᵏ)=0. At length L there is exactly one shortest walk, giving d(Aᴸ)=4/r. At r=n use ρ=I/n and one edge with one endpoint sign reversed, giving d(A)=8/n. These examples establish sharpness in each dimension and rank. They are controls, not extra physical states assigned to the manuscript examples.

**Smallest delayed detection.** In three dimensions take ρ=|0⟩⟨0|, U=diag(1,1,−1), and A,B the Hermitian unit edges 0↔1 and 1↔2. Both defects vanish separately. BA sends |0⟩ to |2⟩ and α(BA) sends it to −|2⟩. Thus d(BA)=d(AB+BA)=4. The depth theorem excludes a delayed first witness in dimension two. This is a static algebraic example, with no traversal postulated.

## What can be decided from the data alone?

For **every** state-preserving U to be silent on **every** word, it is necessary and sufficient that each Aⱼ act as a scalar on each positive-eigenvalue space of ρ, with no leakage from that space. The scalar can depend on j and the eigenvalue. Necessity follows already from d(Aⱼ)=0 for all U. Independent phases on all eigenspaces, including the kernel, eliminate off-block components from occupied inputs. All within-block unitaries then force scalar restrictions. Sufficiency follows because S is invariant and all products act blockwise as scalars there. Thus one can decide whether *some* U and word have positive defect from the original matrices. This quantifier differs from testing a *specified* U, which can require longer products. The identity always achieves zero.

* [§5.10.14.9](https://github.com/proteinfoldingengine/WetLabEngine/blob/4e4452495c359e407365c407f0a4d1b1d1760318/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/stasis_defect/README.md). At τ=P/128 all three generators are +I on the occupied sector. Hence even the mixed test is blind for every word and every τ-preserving U. A permutation of two negative-sign sectors can alter a generator outside P without producing a defect. Repeating the eight-sector check with multiplicity 128 changes no normalized trace.
* [§4.11](https://github.com/proteinfoldingengine/WetLabEngine/blob/9bdbd76a597c48d3865dc10742535301ffb0819c/ResearchHistory/UQCF-GEM/research/physical-bridge/internal-complement/internal_complement.md). Use the existing ρ=ρ_X=(I+X⊗T)/4, B=4ρ_Y−I=Y⊗T with T=diag(p,−q), 0<q≤p<1. The diagnostic U=sign(4ρ_X−I)=X⊗Z is a function of the supplied ρ_X. It fixes ρ and sends B to −B, giving d(B)=4 Tr ρ B²=2(p²+q²). At p=3/4, q=7/10 this is 421/200 and d(ρ_Y)=421/3200. This chooses one existing state as the density to hold fixed. U does not fix the entire labelled family pointwise. The mixed moment changes sign, the simultaneously conjugated moment does not. For any reference C that is itself invariant under U, Tr ρ C†α(W)=Tr ρ C†W. Thus the sign example requires holding a noninvariant reference fixed across the comparison. Deriving a possible U from ρ gives no reason to apply it.

**Physical conclusion.** The static descriptions admit both identity and a coordinate redescription with exactly the same single-description moments. The conditional difference is not evidence for two distinct physical histories. Neither the existence of a candidate nor the algebraic length of a witness selects a physical event. No clock, receiver, interaction or transition law was derived. The next test is whether the existing tuple singles out a pairing between two distinct descriptions independently of the comparison convention, with a stationary realization tested on identical data.

## Reproduction

[Plan](SCOPE.md) · [exact verifier](verify.py) · [output](REPLAY.txt) · [initial display failure and correction](CONTROL_FAILURE.txt). Run `python verify.py` with assertions enabled, Python 3.12.16 and SymPy 1.14.0. The 127 binary words are generated independently by direct matrix enumeration and recursive propagation. The tests cover 44 dimension/rank pairs, both inherited examples, simultaneous and fixed comparisons, identity and seven rejecting controls. Finite checks illustrate the proof. They do not replace it. No review verdict is presumed.
