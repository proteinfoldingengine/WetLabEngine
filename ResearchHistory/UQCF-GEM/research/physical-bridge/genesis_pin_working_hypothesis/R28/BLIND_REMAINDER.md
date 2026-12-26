# Distinctions inside a silent remainder

F16 / Q02-R28-BLIND-REMAINDER · [Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/687d3ccc051991f244591acbdec42dc0534174e1/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/BLIND_REMAINDER_SCOPE.md) · [Source and notation, ref 236](https://github.com/proteinfoldingengine/WetLabEngine/blob/f603f1531e2877c80d7876a66830465ee9270823/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/INCOMPLETE_RESOLUTION.md) · [Verifier](blind_remainder.py) · [Replay](BLIND_REMAINDER_REPLAY.txt)

## Statement

For the archived map Λ from a logical qubit to a three-dimensional pointer, take the three impossible-label images and either Y endpoint. A positive effect B is blind if its population Tr(Bρ) agrees on all four. The four logical inputs are affinely independent, so this holds on the full family. Write m(B) for its population at Λ(I₂/2).

Take **any finite list of blind rank-one effects** with sum S≤I, including the empty list. Set R=I−S. This is an order complement. No list summing to I or actual extra outcome is required.

For two logical densities σ,τ write Δ=σ−τ, D=Λ(Δ), and define

    b(B,D) = max_{0≤F≤B} |Tr(FD)|.

This quantity tests whether every positive part of B is also blind to that pair. The maximum is a mathematical bound over an interval. No choice of F is supplied. For blind B, Tr(BD)=0, and

    b(B,D) = ½ ‖√B D √B‖₁.

Indeed, all F in the interval are √B H √B with 0≤H≤I on its support. The positive and negative parts of the traceless compression have equal trace. Neither the compression nor its maximizing projector is asserted to occur physically.

**One term works simultaneously for every pair.** There exists a blind rank-two E≤R with

    b(R,D) ≥ b(E,D) ≥ κ · ½‖Δ‖₁,     m(E) ≥ κ,
    κ = λmax(T(I))−1 ∈ (0.64485,0.64486).

The same bound relative to the pointer distance follows by trace-distance contraction of Λ. Every positive F≤E other than a scalar multiple of E distinguishes some pair among the four. The pair may depend on F. This is different from saying that one F separates every pair, or that F must be read. In particular E itself gives exactly the same population on every input.

## A local certificate without a completion assumption

Use the real Gram matrix G, isometry U and C†C=G from [236]. For any B≥0 define

    A(B) = Λ*(B) = U†(G ∘ B)U = m(B)I₂ + d(B)·σ_P,
    T(B) = C[Bᵀ ∘ (UU†)]C†,
    g(B) = λmax(T(B))−m(B).

Here σ_P denotes the Pauli triple and ∘ is entrywise multiplication. For a rank-one term hh† the matrices A and T are M†M and MM† for M=C diag(conj h) U. Thus g(hh†)=‖d(hh†)‖ and is zero on blind rank-one terms. By linearity and the largest-eigenvalue inequality, g is subadditive. Positivity of T and Tr T(B)=2m(B) give g(B)≤m(B). The characteristic polynomial for T(I) is t³−2t²+74t/121−60/1331. The endpoint signs in the verifier and trace two certify κ.

**Local lemma.** For any blind B≤I with g(B)>0 the conclusions for R hold with B and g(B) in place of R and κ. In particular g(R)≥g(I)−g(S)≥κ. This uses only the bound on S, regardless of the number or orientation of the listed terms.

If B has rank two take E=B. Rank one or zero is impossible. If B has rank three, take any blind ray h, for example

    h = (1,−1,0)ᵀ + ((1+i√7)/2)(1,1,2)ᵀ.

Set E=B−hh†/(h†B⁻¹h). Congruence by B⁻¹ᐟ² leaves I minus a rank-one orthogonal projector. Thus E is positive of rank two. The subtracted term is blind with zero g, so E is blind and g(E)≥g(B). The step proves containment and does not postulate an extraction rule.

## Why every logical direction survives

Identify the support of E with a qubit, with Pauli triple τ_P. For real x define the real three by three matrix L_E by

    √E Λ(x·σ_P/2) √E = (L_E x)·τ_P/2.

Blindness makes the left side traceless. For any support ray P=(I+n·τ_P)/2 with ‖n‖=1, let F=√E P √E. Both F and E−F have rank one. Their d vectors are opposites and d(F)=L_Eᵀ n/2 by the trace pairing. Hence

    g(B) ≤ g(E) ≤ g(F)+g(E−F) = ‖L_Eᵀ n‖.

The transpose has this lower bound in every direction. Because the matrix is square, so does L_E. For Δ=x·σ_P/2 its trace norm is ‖x‖. This proves the bound, using interval inclusion for b(B,D)≥b(E,D). In particular the same E works for the continuum of pairs, including every archived pair.

More generally, if F=√E (cI+y·τ_P) √E then d(F)=L_Eᵀy. Consequently F is blind exactly when y=0, or F=cE. Equivalently, E generates an extreme ray in the cone of blind positive matrices. Four states are minimal for this last rank-two property. With at most three states there are at most two real contrast equations on the four-dimensional Hermitian support space. Besides E there is an independent solution. A sufficiently small perturbation of E/2 by it gives a nonproportional blind subeffect.

For a finite normalized blind list of arbitrary ranks, Σg(Bⱼ)≥κ and Σm(Bⱼ)=1. At least one nonzero term has g(Bⱼ)/m(Bⱼ)≥κ. The local lemma then bounds its internal distance divided by its own probability for all pairs. No such claim is needed for every individual higher-rank term.

## Controls and limits

* A grouped blind block need not satisfy the conclusion. Put H=hh† and J=conj(H). The term N=(H+J)/48 in [236] has rank two and mass 1/12. It splits into two nonproportional blind rays. Its contrast map has rank two, hence some distinct logical pair has identical compressions. The complementary effect is positive and blind.
* For the collective remainder I−H/14 the verifier obtains mass 6/7. Starting instead with B=I−H/28 and using the other ray yields E=B−J/22 of mass 129/154. Both rank-two Gram matrices L_EᵀL_E exceed 0.64486² I in these examples. These checks illustrate the analytic argument. They do not establish a sharp constant.
* The original scalar description can remain unchanged. Even a division into cE and (1−c)E stays silent. An effect fixes probabilities, not a physical instrument. A fixed-output rule X ↦ Tr(EX)ω, with any fixed density ω, would also erase all internal contrasts at its output. It is an optional countermodel, not an assumed dynamics.

The proof uses the archived finite quantum structure and the positive order interval. Containment means that such matrices exist in this interval. Treating them as independently realized identities, accessible records or compulsory consequences would add a premise. For related work see [Gregoratti and Werner](https://arxiv.org/abs/quant-ph/0209025) on isometric decompositions and [Hirche](https://arxiv.org/abs/2405.00105) on expansion coefficients. No priority or empirical claim.
