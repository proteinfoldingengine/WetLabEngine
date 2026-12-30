# Strict relative-anchor-rank weakening is realized in the full calibrated domain

**F16/Q02-R28-RELATIVE-RANK-STRICTNESS · proposed §5.6.80.6 · 24 December 2026 UTC.** Exact finite-QM model construction; author replay passed, independent review pending. Extends [reviewed relative-anchor-rank theorem](https://github.com/proteinfoldingengine/WetLabEngine/blob/d0af4dc56f7a70ba95ea4f5b7196a3b0618570b6/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/relative_anchor_rank/README.md) and [signed review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8030139821). Parent working manuscript 04d3cedee3b714de4ee666bcec81a793d97b524d. [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/d26f753b524c58013627a35e3af2f64aa08ce8a8/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/relative_rank_strictness/SCOPE.md) frozen before exact execution, including explicit analytic candidate.

## Question and result

Does the rank condition genuinely weaken the full first-null premise in the calibrated model, rather than only in unconstrained matrices? **Yes.** The same 30 actual real-prior comparisons, seven scalar stocks, exact weighted Gram, signed target K and second harmonic null admit a full rank-six row configuration with rank A0=2 and rank N=1, N nonzero, beta squared 9/28. Both inherited diagnostic probabilities are strictly positive and unequal. This is possibility under supplied structure only, not necessity of a prior difference or physical occurrence.

## Exact construction

Use the existing pointer basis z,x,u and logical row coordinates e_x,e_u, weighted stocks a=9/14, b=5/14, D=diag(a,b), eta=1/sqrt(3). Retain the four identity spectator rows R=sqrt(a)x e_x, U=sqrt(a)u e_x, V=sqrt(b)x e_u, S=sqrt(b)u e_u. Define k=3sqrt(a)/(2 eta sqrt(b)), d=10/63, p=sqrt(d/(1+k^2)), r=sqrt(8/63), t=-sqrt(25/126). Then

    A0 = z (r,t) + (x-k u) (p,p)
    A3 = sqrt(b) z e_x.

The squared moduli and sign satisfy rt=-d, r²+d=2/7, t²+d=b. Hence A0†A0=diag(2/7,b), A3†A3=diag(b,0), their sum D. Each has its specified norm, and all seven Hermitian stock traces and X-traces match identity. The weighted global Gram formula of the inherited model has only the sum of anchor squares, so T=24D exactly. K depends only on unchanged R,U,V,S and remains the exact signed target. The second full null is exact because A3 lies along z. But

    N = (3R/2+eta S)† A0 = (3sqrt(a)p/2) [[1,1],[-1,-1]].

Thus N≠0 and rank(N)=1 while Tr(N)=Tr(XN)=0. These are the two actual-prior harmonic mean constraints; they do not impose the matrix null. A0 has rank two because its z row and (p,p) row are independent (opposite-sign r,t and p>0). The four spectators span the x,u pointer directions times both logical directions; subtracting those components leaves the two independent z rows (r,t) and sqrt(b)e_x, so the six vectorized rows have rank six. The kernel of N is spanned by v=(1,-1)/sqrt(2). Consequently beta²=||A0 v||²=(r-t)²/2=9/28 and the reviewed certificate has c_beta=1. The retained actual comparison probabilities are additionally tested directly on all 15 inherited 27D effects for both priors in the verifier, not inferred from rank or scalar stock alone.

## Consequence and controls

For the designated normal z, only the first anchor in the first three rows projects onto it, so s²=r²+t²=41/126. With W=sqrt(D), B0=D−sqrt(3)X/7, B1=D−3X/7, the inherited diagnostic equals (17/2592)(r,t) W^-1 B W^-1 (r,t)^T. Exact values:

    J0 = 697/326592 + 17 sqrt(15)/61236
    J1 = 697/326592 + 17 sqrt(5)/20412
    J1−J0 = 17(3 sqrt(5)−sqrt(15))/61236 > 0.

Both exceed the reviewed conservative floor 17/233280000000. The difference is a static diagnostic prediction within the supplied model, not an observed outcome or derived accessibility. Identity has equal positive responses and the compensated silent rank-equal witness has zero for both; neither is excluded by the underlying calibration. Substitution of the original A3 without compensation preserves all 30 comparisons, signed K, second null and positive response, but fails exact Gram. Common pointer unitary with the normal transported preserves all 15 pulled effect matrices, Gram, both J and N. The rejecting controls of the prior review establish dependence on exact signed K and Gram.

## Reproduction and limits

`python3 -B verify_strictness.py` (SymPy; assertions enabled) imports the byte-identical inherited verifier and executes direct 27D checks and the new exact construction, including the prospective stock, rank, Gram/K, null and covariance controls. Replay in REPLAY.txt. No seeds or numerical campaign. Supplied finite domain, priors, designated diagnostic, stock/Gram/K calibration and this candidate's coefficients remain explicit. Derived strict full-domain weakening of the full first null; no proof the rank defect is intrinsic/compulsory. A calibrated state can have the defect, while the earlier silent witness does not. All three response alternatives remain admitted. No new physical receiver, dynamics, coupling, timing, native initiation, occurrence, security claim, C3 or adoption.

**Strongest falsifier:** a failed exact premise check or diagnostic discrepancy for this candidate. **Next:** can some pre-existing independently evidenced relationship exclude rank equality without supplying a receiver, diagnostic participation or selecting a configuration? A positive diagnostic difference alone is not that relationship.
