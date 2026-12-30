# The cost of silence under incomplete resolution

F16 / Q02-R28-INCOMPLETE-RESOLUTION · [Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/7b586a42e3b05c8060d80d4279e305ddab8634fb/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/INCOMPLETE_RESOLUTION_SCOPE.md) · [Source matrices](https://github.com/proteinfoldingengine/WetLabEngine/blob/67e3b13bf5422c3a6b8a1b3613e1bf3807ab2aa0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/blind_basis.py) · [Exact checks](incomplete_resolution.py) · [Replay](INCOMPLETE_RESOLUTION_REPLAY.txt)

## Result

Use the same four states as [235], the three impossible-label images and either logical Y endpoint. Blind means a constant population across these states. They affinely span the logical family. No new state, basis, receiver or physical action is necessary for the calculation.

Take **any finite list** of positive rank-one terms Eⱼ whose sum S is at most I. Their directions can overlap. No normalization to I is imposed. Let R=I−S. Write m(E) for the population at the logical center Λ(I₂/2). The center is also the convex combination of the three impossible-label states with weights 4/11, 9/22, 5/22, respectively. It is a way to evaluate a matrix, with no assumption of a preparation distribution. For pair a,b set

    V_ab = ½ Σⱼ |Tr Eⱼ(ρₐ−ρᵦ)|.

This counts only the displayed rank-one terms. For incomplete lists it is not necessarily the full total variation distance. Then

    m(R) + 4 max_ab V_ab ≥ λ−1 > 0.64485.

In particular, any entirely blind rank-one list has m(S)<0.35515, even if its directions span the whole space. If the list is blind then m(R) is the same on each input, independently of the choice of center. In a normalized blind list of arbitrary positive effects, take every rank-one term for S. Over 64.485% of probability must sit in effects of rank at least two. In a normalized list consisting entirely of rank-one terms, some pair has total variation distance greater than 0.16121. These are sufficient bounds, with no optimality claim.

## Exact counterexample to compulsory resolution

In the coordinates of [235] put u=(1,−1,0), v=(1,1,−1), k=(1,1,2). Take

    h₁,₂ = u + (1 ± i√7)k/2
    h₃ = u + v/6 + (−13 + i√119)k/12
    Eⱼ = hⱼhⱼ†/48.

The first two span u,k and the third supplies v. Thus S is positive definite. Its trace is 505/576, so R is also positive definite. The logical pullbacks of E₁,E₂,E₃,R are scalar matrices with coefficients 1/24, 1/24, 5/96, 83/96. No population distinguishes any logical inputs. The scaling 1/48 is a convenient example. A common positive scaling small enough to keep S below I works. Even the products EᵢEⱼ span the entire complex matrix algebra since all overlaps are nonzero and the h vectors form a basis. Counting the readings of products as available would impose another condition. The earlier blind ray plus its complement also gives a projective counterexample with only two outcomes.

## Proof of the bound

The archived map is Λ(A)=G ∘ (UAU†) with real Gram matrix G and U†U=I₂. Choose C with C†C=G. This is just a matrix factorization. Put

    T(E)= C [Eᵀ ∘ (UU†)] C†,        A(E)=Λ*(E)=U†(G ∘ E)U.

For E=hh† set M=C diag(conj h) U. Then A(E)=M†M and T(E)=MM†. Consequently T is positive and Tr T(E)=Tr A(E)=2m(E) for all positive E by linearity. For rank one write A(E)=m(E)I₂+d(E)·σ in Pauli coordinates. The largest eigenvalue of T(E) is m(E)+‖d(E)‖. For the remainder use only λmax(T(R))≤2m(R). By subadditivity,

    λ = λmax(T(I)) ≤ 1 + m(R) + Σⱼ ‖d(Eⱼ)‖.

Here T(I)=C diag(8,9,5) C†/11 has characteristic polynomial t³−2t²+74t/121−60/1331. Exact opposite signs at 1.64485 and 1.64486 isolate the largest root since T(I) is positive of trace two. Blindness gives d=0 by the four-state affine span. This part alone proves the blind mass bound.

For the finite-pair estimate, let rₐ be the four input Bloch vectors. For any real d,

    Σ_{a<b} |d·(rₐ−rᵦ)| ≥ 3‖d‖.

To check this, minimize the left side on the unit sphere. It is positive by spanning. On a region of fixed signs it is a linear functional. Along any short great-circle arc through a relative interior point of a spherical face of positive dimension, its second derivative equals minus its positive value, excluding a minimum there. A minimum therefore lies at an intersection of two independent zero planes. For both endpoint choices the exact checker evaluates all 15 pairwise crosses of the six differences, obtains squared minimum 9 after normalization, and checks spanning. Summing over terms gives 3Σ‖d(Eⱼ)‖ ≤ 2Σ_{a<b}V_ab ≤ 12 max V_ab. This proves the claim.

## Interpretation and related work

The rank-one factorization is related to the criterion for a channel to be a mixture of isometries in [Gregoratti and Werner, Quantum Lost and Found](https://arxiv.org/abs/quant-ph/0209025). In that language a fully blind rank-one resolution would make each nonzero M proportional to an isometry, hence ΣMM†≤I. The calculation above retains the unresolved part and gives a bound on six existing comparisons. No priority claim.

The result constrains descriptions of the archived pointer. A positive rank-one list, an upper bound I and a particular family are the mathematical scope. The relationships allow an incomplete, fully silent description. They supply neither a rule forcing refinement nor a reason for any comparison to take place. The 64.485% bound concerns population in unresolved terms, not information destroyed, an interaction rate or a universal constant.
