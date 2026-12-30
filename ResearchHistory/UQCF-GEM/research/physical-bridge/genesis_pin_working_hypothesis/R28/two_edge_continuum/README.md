# A two-edge cubic-preserving continuum below the single-edge optimum

F16/Q02-R28-TWO-EDGE-CONTINUUM · 26 December 2026. [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/commit/023e06285edabd1672e0fe969f626ee76e948191), [reservation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8101370245). Author result, independent review pending. Depends on [ref307](https://github.com/proteinfoldingengine/WetLabEngine/commit/addbc961ea10a05432a375170adbfc944b07510e), [signed review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8100267759) and [two-edge point control](https://github.com/proteinfoldingengine/WetLabEngine/commit/22d1d3b860fb56789fb48a017a45fff238b737e0).

## Claim

On the supplied five-ray ref307 baseline arc allow the designated h–y and y–z overlaps to change. A continuous positive-semidefinite path restores the full cubic trace exactly, retains all other eight pair fidelities, and has largest individual fidelity loss less than 0.010001 uniformly. This is below the independently reviewed one-edge lower bound 0.01247922 on the same baseline. Occupied rank is 3 at the aligned endpoint, 5 throughout the interior, 4 at the tilted endpoint. This is an upper bound for the two-edge maximum-loss objective, with no claim of sharpness, rank-four sufficiency or generality across charts.

## Cubic restoration

Let E be the baseline cubic excess, p=G_hy>0, q=G_hz>0 and z0=G_yz=pq+st. Decrease the real y–z entry by δ=cE with c=1/30. Write L12=2 z0+Re(Q12), where Q12=qp+G_za conjugate(G_ya)+G_zb conjugate(G_yb). Counting repeated indices and directed three-cycles gives E'=E−6δ(L12−δ)=mE, with m=1−6c(L12−δ). The h–y cubic coefficient Q is subsequently Q−qδ. Put J=5/4, L=2p+Re(Q)−qδ−Im(Q)/2, and define R=m/[3(L+sqrt(L²−2JEm/3))]. The smaller exact root η=ER and correction w=−η(1+i/2) reduce the remaining cubic excess by 6η(L−Jη)=E'. The certified m and discriminant are positive and L is positive on the covered chart. The endpoints have E=0, and both corrections vanish.

## Uniform Schur certificate

Pivot on (z,a,b) with block P, and put A=p−qs/t>0. Baseline y=A h+(s/t)z, so for squared hinge residual σ the baseline Schur block has diagonals σ,A²σ and off-diagonal Aσ. Let l0=(P⁻¹)00, j=(G_h,(z,a,b) P⁻¹)0. The updated off-diagonal is Aσ+w+δj; the y residual becomes A²σ+2δ(A Re j+s/t)−δ² l0. Consequently the updated Schur determinant equals

    2σ δ s/t − 2Aσ Re(w) − σδ² l0 − |w+δj|².

On the open arc write E=d ebar and σ=dS using the ref307 chord d>0 and exact residual formula. Divide that determinant by d² ebar>0. The reduced expression is

    2S(c s/t + A R) − ebar [S d c² l0 + |c j − R (1+i/2)|²].

A covering of the entire normalized parameter interval by 128 closed rational cells with 70-digit outward arithmetic proves this scaled expression greater than 0.0078. The exact ref307 baseline pivot is positive on the open arc. Positive σ and the scaled determinant imply rank five there. The endpoint matrices revert exactly to their known PSD ranks. The continuous positive matrix square root realizes the path in a common five-dimensional Hilbert space.

## Loss, controls and limits

The two losses are η(2p−Jη) and δ(2 z0−δ). Their interval upper bounds on the same rational cover are both below 0.010001. Fifteen direct Gram controls check cubic equality, ranks, the eight other fidelities, `Tr(G²)` deficit, joint conjugation/relabeling, and failure to restore the cubic if the second change is removed while the first is held. The separately reviewed ref307 theorem excludes maintaining the lower two-edge peak with only the h–y edge free. Removing the cubic target gives the uncorrected zero-loss baseline. Identity still preserves every static initial relationship. The quadratic trace deficit is twice the sum of the losses, so the exhibited path itself is not a common global-unitary transformation of the pure-ray tuple.

The baseline calibration, designated edges, proportional split, phase direction and cubic target are supplied. The uniform feasibility, endpoint recovery and lower attained maximum are derived. No new reference, relative access, motion, trigger, empirical occurrence or stasis exclusion follows. Next: test whether a two-edge path can retain the rank-four ceiling or a fixed quadratic trace, and which imposed overlap/anchor information is essential. A negative scaled certificate on any allowed parameter, failed cubic equality, or certified loss at least 0.010001 would falsify this construction.

Run `python3 verify.py` with mpmath; `REPLAY.txt` is a deterministic author receipt. Sampled direct matrices corroborate but do not replace the continuum proof.
