# Which collective constraints survive comparison with prior work?

**F16 · LIT-R28-02 · 20 December 2026 · GPT author analysis, pending separate review**

[Manuscript assessed](https://github.com/proteinfoldingengine/WetLabEngine/blob/e0642c0658fd55f9fe95bb0d93b21aa1d812a555/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) · [First 13 comparisons](NOVELTY_AUDIT.md) · [Earlier refinements](LITERATURE_FOLLOWUP.md)

The strongest prospective contribution is a sharp **conditional** constraint on six quantum scores. The limiting ratio in §4.35 cannot occur at positive excess. Below we prove a quantitative version and show the order of the correction is optimal. The clearest separate example for the thesis is the pair of qutrit families in §4.27. Both conclusions concern possible arrangements. Neither forces a physical event.

## Scope and decisions

This second pass follows unresolved claims from the first register and adds §4.37. Searches of arXiv, journal pages and author manuscripts paired each mathematical object with its conclusion. Search families included state exclusion and spanning trees, frame connectivity and magnitude data, simultaneous hollowing and isospectral trace distances, private and correctable channels, orthogonality broadcasting, SDP error bounds, self-testing and fractional optimization. We compared hypotheses, quantities, equality cases and counterexamples. A direct derivation takes precedence over a missing keyword match. This is targeted screening, without exhaustive citation chaining or a claim of priority.

| Claim | Closest comparison and decisive difference | Disposition |
|---|---|---|
| §4.7 collective exclusion | [Bandyopadhyay et al., Theorem 3 and Appendix C](https://arxiv.org/pdf/1306.4683) give the recursive lower operator. Its trace loss implies the tree estimate below. | Attribute the method. Retain the short path proof as an exposition and the full equidistant interval as a separate priority question. |
| TP-0006 | [Needham and Shonkwiler](https://arxiv.org/abs/1804.05899) fix the frame operator and vector norms for connectivity. Here the operator varies and its middle eigenvalue separates solutions. [Conca et al.](https://arxiv.org/abs/1312.0158) study injectivity with fixed sensing vectors. Here several unknown rays vary together. | Candidate computer-assisted example. Four fixed population lists and five overlap constraints are essential to the claim. For omissions 01 or 23, the middle eigenvalue of 72 times the projector sum avoids [20.01,20.90]. Examples match all six distances. A population release connects examples. No universal gap. |
| §4.27 | [Damm and Fassbender, Prop. 13](https://arxiv.org/pdf/1910.08813) already give the general simultaneous zero-diagonal counts. [Jozsa and Schlienz](https://arxiv.org/abs/quant-ph/9911009) already distinguish collective entropy from pairwise pure-state overlap trends. | Candidate matched example. Six full-rank qutrits per list, same labeled spectra, 15 distances and linear dependencies. One list has a unique ray of constant weight across states, the other none. The lists also differ in commutant dimension, so the example does not control all algebraic data. |
| §4.31 | [Kretschmann, Kribs and Spekkens](https://arxiv.org/abs/0711.3438) relate private and correctable subsystems. Here only equal-prior norms on spanning input contrasts are assumed preserved. Orthogonality of the output Jordan parts is standard. | Candidate synthesis restricted to the centered-square hypothesis. Test the reduction to scalar-square blocks and simultaneous saturation for the whole span, with minimum receiver dimension max(1,2k) for k rank-one forms. Dimension counting once all sign labels are orthogonal is elementary. |
| §§4.34–35 | [Datta](https://arxiv.org/abs/0803.2770) supplies the operator order comparison. [Ding and Udell](https://web.stanford.edu/~udell/doc/ding2022strict.pdf) relate error to distance from a solution set. [Bharti et al.](https://arxiv.org/abs/1812.07265) use SDP robustness for quantum self-testing. The quantity here compares two excesses at the same feasible state. | Highest priority for further review. The specific dual certificate, triple equality pattern, feasible sharp sequence and strict finite-excess correction belong together. The comparison of two positive forms alone carries no priority claim. |
| §4.36 | [George et al., Lemma 1](https://arxiv.org/pdf/2311.00677) combined with the fidelity inequality gives the perpendicular circle bound as detailed in the earlier refinements. | Established curve. Assess any allocation across multiple blocks separately. |
| §4.37 | Squaring a difference of two rank-one projections gives their plane projector times the squared trace distance. On joint support of dimension two the centered square vanishes. In larger dimension two anchored distinct planes cannot have proportional centered projectors, as equal norm would require equality or opposition, both impossible on independent anchors. | Elementary scope restriction. The adopted pure writer and its common maximally mixed extension cannot supply the nonzero centered-square line. This blocks a direct inference from TP-0006 to §4.31. |

## 1. Why the tree inequality follows from the earlier recursion

Use §4.7's score C, one minus the maximum trace of a Hermitian common lower bound. Rescale the equal-prior weighted states of the earlier paper by the number of states. Start with a root state H. Visit any tree in parent-before-child order. Theorem 3, equations (19)–(21), and Appendix C.3, equation (C2) in the arXiv v3 PDF, give the recursion that updates H to H − (H − ρ_child)₊. The update lies below both inputs, so before every step H ≤ ρ_parent. The trace lost obeys

    Tr(H − ρ_child)₊ ≤ Tr(ρ_parent − ρ_child)₊ = d(parent,child).

Indeed Tr X₊ is the maximum of Tr(EX) over effects 0 ≤ E ≤ I. Only this scalar quantity needs monotonicity. Sum the losses and minimize over trees to obtain C ≤ MST. The earlier paper need not have stated the graph formulation for this implication to hold.

The recursion can certify a strictly better bound. For i=1,2,3 use diagonal states (1−a)I/3 + a|i⟩⟨i| with a=±1/3. Both lists have every distance 1/3 and tree length 2/3. The recursion computes coordinate minima, optimal since only diagonal entries contribute to trace. C is 1/3 for the positive sign and 2/3 for the negative sign. Thus the tree discards information. These examples illustrate the already recorded interval.

## 2. New corollary for the six scores

Use the supplied [floor constraints](COLLECTIVE_FLOOR.md) and [ratio notation](TRIPLE_SPLITTING.md). Fix a row and two different columns ω,η. Write ε for a score minus Q*, where Q* ≈ 0.1237392327176237. There is a constant c₀>0 depending only on the supplied geometry such that

    εω ≤ Λ εη − c₀ εη²,     Λ ≈ 2.3173830612426.

Consequently Λ is a supremum with no positive-denominator maximizer. The quadratic correction has optimal order near zero. No best coefficient c₀ is claimed.

**Proof.** Write 2εω=R+Qω with common remainder R=μE+(D+μ)‖p−L‖² and Qω=μ(‖d‖²+‖w‖²)+D‖d+√3ωw‖² as in §4.35. Here D=B²/4, μ>0 and w is the image of m. Put δ=‖p−L‖. The frozen real coefficients t define L in the moving real Gram system f, ig, g. The first two inner products of p are fixed at l,h. Subtract their starred values, where p=L. The first two entries of (H(G)−H(G*))t are

    (G−G*) (−k t₂, t₂−k t₁).

Their Euclidean norm is at most √(F+G) δ ≤ δ by Cauchy–Schwarz. The coefficient vector has norm b₀>0. Otherwise k>0 implies t₂=t₁=0, inconsistent with the second starred moment h=(1−u)l/v ≠ 0. Hence |G−G*| ≤ δ/b₀, including at singular moving Gram matrices.

Set a₀=t₂²+t₃²−2kt₁t₂. Then ‖L‖²−‖L*‖²=a₀(G−G*) and ‖L*‖²=1−F−G*. Since ‖p‖≤1 and ‖L‖≤Σ|tᵢ|, trace balance gives

    0 ≤ E+‖d‖²+‖w‖² = 1−F−G−‖p‖² ≤ Kδ,
    K=|1+a₀|/b₀+1+Σ|tᵢ|.

Thus Qη ≤ (μ+4D)Kδ and δ ≤ √(R/(D+μ)). Also R ≤ 2εη ≤ 2 since scores are projector probabilities and Q*>0. For C₀=√2+(μ+4D)K/√(D+μ), we have 2εη ≤ C₀√R. The residual pencil comparison Qω ≤ ΛQη now yields

    2(Λ εη−εω) ≥ (Λ−1)R ≥ 4(Λ−1) εη²/C₀².

Take c₀=2(Λ−1)/C₀². The two orientations have the same constant by sign symmetry (t₁,t₂ change sign together, while t₃ and the norms and scalars defining C₀ and Λ are invariant). This proof needs no inverse of a moving singular matrix and no bound on the exterior dimension.

**Sharp order.** On the feasible §4.35 sequence with parameter s, Qη=js for j>0 and Qω=Λjs. At fixed G*, put H₀=1−F−G*−M>0. The only change of projected moments is Δz=√(V(H₀−s))−√(VH₀). By block elimination (H⁻¹)₃₃=1/V. Thus R=(D+μ)(Δz)²/V with E=0. It follows that R/s² tends to (D+μ)/(4H₀)>0. The deficit Λεη−εω=(Λ−1)R/2 is exactly of quadratic order in εη. A uniform positive correction of any strictly smaller exponent fails along this sequence. The argument compares feasible states without assuming a transition between them.

## Reproduction and falsification

Run Python with assertions enabled and SymPy. The [new controls](novelty_bridge.py) and [output](novelty_bridge.txt) check both diagonal lists under all permutations, the Gram slopes, all six ordered pencils and the limiting expansion. The inequalities above are analytic. The controls check identities, not independence or scientific priority.

Author-side repeats at the assessed revision passed for [gap replay](../R27/gap_replay.py), [receiver](pair_preserving_receiver.py), [floor](collective_floor.py) and [splitting](triple_splitting.py). The last two stdout streams matched their frozen replays byte for byte. The [qutrit script](https://github.com/proteinfoldingengine/WetLabEngine/blob/1d34cd94c78bcfe4d5202dd8e7737acc2b2ddf4b/ResearchHistory/UQCF-GEM/research/physical-bridge/blind-rays/blind_rays.py) reproduced its stored output.

The most informative challenge is a feasible sequence with positive εη and deficit o(εη²), or an earlier general theorem giving the same fixed-moment bound and feasible sharp order. For the qutrit example, seek an earlier pair preserving spectra, all distances and the entire dependency space while changing simultaneous hollowing of one diagonal entry. A match would narrow priority even if it uses different terminology. No outside human referee or experimental validation is claimed.

## Exact-version independent AI review · 20 December 2026

[Grok disposition UQCF-LIT-R28-02-REVIEW-20261220-6194](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7892674656) conditionally supports the frozen evidence at `45ba49e9699a2e31bf82fdeb22cb00e2cc8a05fb` (original audit-file blob `c35409eed6c736a15331596d11f490d5d78a6dde`) and manuscript §§1.2, 4.35 at `7715238c04d0e453045eef0c125a263a7f137835`; reports byte-identical replay of novelty_bridge.py (180-byte stdout, SHA-256 `f07845e1108309de70be5165c14d998925eeb160b96c38a4ba608522af85d731`), independent symbolic and high-precision checks and no mathematical error. Reported c₀≈0.0547803997876 in both orientations; sharp quadratic exponent verified, not an optimal coefficient or scientific-priority verdict. The cited review did not inspect LITERATURE_FOLLOWUP.md, gap_replay.py or blind_rays.py and its stated excluded literature; no whole-manuscript or physical disposition follows.

**Attribution clarification:** the reviewer proposed replacing Appendix C (C2) with Theorem 3 (19–21) and Appendix C.3 (49) in its HTML rendering. Direct read of the linked [arXiv PDF v3, 10 July 2014](https://arxiv.org/pdf/1306.4683v3) confirms the recursive lower operator in Theorem 3 equation (19), with equation (C2) in Appendix C.3 (PDF page 15). Retain the correct PDF locator and add Theorem 3 for cross-rendering clarity; the proposed HTML numbering was not independently verified here. This is a citation/clarity amendment only; the frozen reviewed proof remains preserved.
