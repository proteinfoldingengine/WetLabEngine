# Rank four suffices for two-edge cubic restoration at sub-single-edge peak and total loss

F16/Q02-R28-RANK-FOUR-TWO-EDGE · 26 December 2026. Conditional author result, independent review pending. [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/commit/3afda1b5e4cb7055ea74295053ac2b0ddaa4102a) · [reservation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8102521314). Dependencies: [ref307 exact phase envelope](https://github.com/proteinfoldingengine/WetLabEngine/commit/addbc961ea10a05432a375170adbfc944b07510e), [its signed review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8100267759), [ref309 two-edge interior](https://github.com/proteinfoldingengine/WetLabEngine/commit/79f14fbf9550f6a6337fc184a8a50abac560e7ba), [its review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8101524579), and [aggregate control](https://github.com/proteinfoldingengine/WetLabEngine/commit/71b820c749b0c361d082ef738ffe8716ebde43f1).

## Result and premises

In finite complex quantum kinematics use the same calibrated five-ray arc, fixed endpoint matrices, eight fixed fidelities, designated h–y and y–z overlaps, and exact target T = Tr(G³) as ref309. Every other complex entry follows the same baseline. Take the supplied real y–z decrement delta = cE, where E is the uncorrected cubic excess. Allow the phase of the h–y correction to vary. For either c below there is a continuous PSD completion of rank three at the aligned start and four everywhere else. Neither path uses a rank-five interior. Both improve the sharp single-edge lower bound 0.01247922 for the peak signed fidelity loss and for the peak sum of the two signed losses, compared with ref307 on this chart.

| c | Upper bound on peak individual loss | Upper bound on peak summed loss | Lower witness on summed loss |
| --- | ---: | ---: | ---: |
| 1/30 | 0.00990 | 0.01142 | 0.01130 |
| 1/60 | 0.00710 | 0.01185 | 0.01176 |

All bounds are strict. The sum and single-edge objectives are comparable here because all eight other fidelities are equal on the two paths. The c=1/30 second-edge loss is above 0.00976 at the fixed point 851/2048. Thus c=1/60 has a smaller peak individual loss than c=1/30, while c=1/30 has a smaller peak sum. These are two feasible comparisons, with no claim of a joint optimum. The sum is a net decrement, with the individual loss defined as baseline fidelity minus modified fidelity.

## Exact circle–line construction

Use ref309's pivot P on (z,a,b), where G_yz=z0 initially. Write sigma=dS for the original hinge residual, E=d ebar for the cubic excess, g=c ebar and delta=dg, and A=p-qs/t>0 for the original residual proportionality. The compact parameter v lies in [0,1] and d>0 for v>0. Let j=(G_hP P^{-1})_0, H=(P^{-1})_{00}. These quantities are defined by the fixed supplied complex entries; the proof and verifier use the same calibration as refs307 and 309. Set w=-d(X+iY), V=(X,Y) and C=(AS+g Re j, g Im j). The modified Schur block has leading diagonal dS, other diagonal d[A²S+2g(A Re j+s/t)-d g² H], and off-diagonal d(C_x-X+i(C_y-Y)). Its determinant vanishes precisely on

    |V-C|² = R²,     R² = S[A²S+2g(A Re j+s/t)-d g² H].

The separate full-trace expansion gives E'=mE after the y–z change, with m=1-6c(L_yz-delta) and L_yz=2z0+Re(qp+G_za conjugate(G_ya)+G_zb conjugate(G_yb)). The h–y step matches the cubic target exactly when

    ell X + bY - d |V|² = ebar m/6,
    ell = 2p+Re Q-q delta,  b=-Im Q,

where Q is the original ref309 h–y cyclic coefficient. Eliminating |V|² on the Schur circle gives the line N·(V-C)=k_* with

    N=(ell,b)-2dC,
    k_* = ebar m/6 - ell C_x - b C_y + d(|C|²+R²).

Put D_* = R²|N|²-k_*². When D_*>0 the two intersections are

    V = C+[k_* N ± sqrt(D_*) (-N_y,N_x)]/|N|².

Choose the plus sign. The verifier certifies N_y>0, so this is the smaller X contact. No minimization over both corrections or over rank-four paths is assumed. The formulas for losses are d(2pX-d|V|²) and delta(2z0-delta).

## Endpoints and certificate

The closed-interval verifier encloses the inherited pivot determinant, S, R², N_y, m and D_* strictly above zero and both loss objectives below their stated bounds. The dyadic cells exactly partition the interval and the cap was 16384. The divisions and radicals therefore select a continuous branch. At the start d=0, so both corrections vanish. For v>0, positive pivot and positive leading Schur entry, together with its zero determinant, imply PSD rank four. At v=1, ebar=delta=0, C=(AS,0) and R=AS. The origin solves both equations and is the unique circle point with X=0, so the chosen contact restores the original tilted endpoint. The tilted endpoint already has rank four, so four is the minimal peak rank in any admissible path on these endpoints. A continuous realization in C⁴ uses a square root of the positive 3×3 pivot and one residual coordinate. Its hinge residual is sqrt(dS); the other residual follows the Schur off-diagonal divided by sqrt(dS) and tends to zero at d=0, since the scaled terms stay finite.

Each repeated-index contribution and directed triangle term to the cubic was included. The independent symbolic script expands full 5×5 traces with fixed rational complex anchors and symbolic designated entries, including the shared-index cross term. The deterministic verifier also builds 28 direct full matrices using the declared nodes and checks rank with a numerical tolerance, both moments, all eight fixed fidelities, the other intersection, omission of the second adjustment, permutation and conjugation, and the c=0 baseline at the prior dyadic witness. The proof and outward interval enclosure certify the continuum; the full matrices are diagnostics. Rephasing representatives transports the formulas in the calibrated gauge and does not change Gram trace or fidelity; relabeling transports the designated entries. Dropping cubic restoration permits the original zero-loss baseline. The identity is admissible for a single static initial tuple. The first provisional diagnostic asserted a summed-loss witness above the one-edge bound and failed. An additional 129-point diagnostic per c clarified the direction, and the frozen verifier replaced the guess with strict all-arc upper bounds below the one-edge lower bound. No sample decides the theorem.

## What remains open

The fit supplies the overlap calibration, choice of edges, endpoints, decrement scale, and cubic target. It derives rank, continuous feasibility and improvements in both loss objectives. At the fixed witness Tr(G²) decreases by exactly twice the sum of the losses, so this construction does not preserve the global Gram data of the ray tuple or yield a common global unitary. The parameter indexes static configurations. It imposes no physical clock, receiver, operation, external reference alignment or onset. The strongest next test is whether a gain on one of the same edges can exactly cancel the other edge's loss while retaining cubic restoration and rank four, or whether a certified phase-dependent obstruction forces a net change. A failed interval enclosure or a phase/endpoint counterexample would invalidate this exact certificate.

Run `python3 verify.py` and `python3 independent.py`. See REPLAY.txt and SHA256SUMS for the author receipt. No random seed or budget-dependent optimization is used.
