# How many dimensions does one common calibration require?

F16/Q02-R28-CNFA-DIMENSION · 28 Dec 2026 UTC · conditional analytic result, pending separate independent review. [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/e86e7e013be246462c03945ef36cb772fb6e0218/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/cnfa_independent_checks/SCOPE.md) discloses the prior lead. [Code before execution](https://github.com/proteinfoldingengine/WetLabEngine/tree/3f7f3915fd3dd21d41f9777f22122c1746944ac3/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/cnfa_independent_checks). [Earlier CNFA theorem](https://github.com/proteinfoldingengine/WetLabEngine/blob/cae428db715d1f2412809b585e137cc8d5db162c/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/compressed_null_floor_attainment/README.md). See REVIEW.md for the separate §5.10.16.35 disposition.

## Supplied comparison

Use the same finite-dimensional complex inner-product geometry as CNFA. The three-dimensional K is the orthogonal sum of span(u) and S=span(b,z). The remaining T is orthogonal to K in V. With 0<d<1, write r=√d u+√(1−d)s, unit s∈S. An interior singleton ray has unit a_j=√c_j r+√(1−c_j)t_j with 0<c_j<1, unit t_j∈T and ray phase absorbed. L embeds V isometrically into a common formal space D. A single positive contraction E fixes Lu and kills LS. Each separate positive contraction C_j commutes with E. No joint POVM or ordering of uses is supplied. The distance being tested is the operator norm of D_j=L†C_j L−P_(a_j). Its calibration floor is δ_j=c_j√(d(1−d)). Nothing in this question physically adds a system, operation, state or history.

## Lower bound from forced columns

Let m be the rank of the interior residuals {t_j}. If every interior floor is attained using that same E,L, then dim D≥3+2m. This does not assume that E is a projection or that LV reduces it.

Indeed Lu and Ls belong to orthogonal eigenspaces D_1=ker(I−E), D_0=ker(E), so <u|D_j|s>=−δ_j. At ||D_j||=δ_j the entire columns are fixed, D_j u=−δ_j s and D_j s=−δ_j u. Applying P_T L† to C_j Lu and C_j Ls now gives respectively

    √(c_j d(1−c_j)) t_j    and    √(c_j(1−d)(1−c_j)) t_j.

Both coefficients are nonzero. Commutation places the first collection in D_1 before projection and the second in D_0. The map P_T L† kills Lu in D_1 and all two dimensions of LS in D_0. Rank-nullity therefore forces dim D_1≥1+m and dim D_0≥2+m. Orthogonality adds these bounds. Intermediate eigenvalues cannot lower the total. If a singleton is an endpoint it contributes no such pair of columns. The argument requires the same E and L for the entire family. A single ray or a new embedding per test would lose the simultaneous rank constraint.

For the full original three independent singleton rays spanning A, T=A∩r^perp has dimension two. Their projections onto T span T because the original rays span A. All c_j are interior for the six strict completions tested. Thus the full family needs at least seven dimensions. Where all interior thresholds 1−c_j≤δ_j hold, CNFA supplies exactly seven on K⊕T_1⊕T_0. Where one fails, no dilation dimension attains all floors. This proves the sharp minimum for the passing original family. The bound alone makes no claim that 3+2m suffices for arbitrary unspanned T, or about the optimal error away from equality.

## Independent tests and negative controls

Python 3.12.16, NumPy 2.3.5 and SymPy 1.14.0, no random seeds or downloaded code. Run in this directory with assertions enabled.

    python3 -I coordinates.py > coordinates.out
    python3 -I exact.py > exact.out
    cat coordinates.out exact.out > REPLAY.txt

The coordinate test reconstructs the actual five rays from the full complex Gram by Cholesky factorization. It infers the subspaces from the rays, builds one common seven-dimensional isometry and maximal null, and tests effect spectra and errors directly. It uses a budget-proportional split p=[1−c(1−d)]/(2−c), valid here since all c are equal. At failure it checks the most generous allowed tt diagonal under saturation and finds a negative eigenvalue. Full original input permutations and both fixed phase conventions are included as announced. These are 144 representations of six fixtures, not independent samples. The script checks 432 singleton cases, with 96 passing configurations and 48 obstructed. Both projected column ranks are two for every passing family. Invalid Gram and five malformed inventories were rejected. Numerical comparisons use tolerance 1e−8. The matrix run does not optimize over all possible operators.

Independently, the exact test recovers q by a bordered determinant. With |g|=1/3, d=1−9q(1−Re g)/4, and the sign to check is that of d(1−d)−(3q−1)² since c=1/(3q). Rational square-root enclosures prove the signs for Re g=0,1/5,−1/30 respectively +,+,− for both conjugates, independent of the floating point run. These cross-checks were written without importing the original verifier. They support four attaining and two obstructed original Gram completions. The coordinate classification comes from matrix spectra before comparing to the full expected inventory. An exact continuous proof supplies the dimension result.

## Observer and initiation comparison

The separate synthetic [CPSS](https://github.com/proteinfoldingengine/WetLabEngine/tree/f80e003cdb3f753f83f49d96a2d69f64d61dc91e/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/observer_calibrated_phase_source) control has q=1/4, h_b=(1/2,1/√2), h_z=(1/2,i/√2), and Z={i,(±4+3i)/5}. Use M_x(k) from CPSS with the same fixed answer rule for both labels at each diagnostic. The neutral effect onto (r+i e_1)/√2 gives (1−Im k)/4. At zero the margin over the calibrated triangle is 3/20, while the wrong conjugation gives −1/4. At 1 the nearest vertex is (4+3i)/5 and the corresponding separately chosen normal yields √10/20. For 4i/5, the same weights (1/2,1/4,1/4) reproduce both whole conditional matrices exactly. At zero the unrestricted equally weighted opposite phases also match both, as in [PECL](https://github.com/proteinfoldingengine/WetLabEngine/tree/7f3af059b54f48591060eeff0650a0fd2d1b2ca2/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/observer_phase_ensemble_limit). These checks exercise complex sign and hull boundaries. They do not constitute an external verdict for either packet.

A statistical difference against a restricted source requires that restriction as input. Even simultaneous floor equality has an unavoidable representation cost under the stated premises. Both conclusions concern constraints on hypothetical tests. The [stationary rival](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8137041842) retains identical evidence without any prior read. Neither extra mathematical dimension nor a positive margin shows that a physical record recovered a distinction and lost it. Global information remains intact. The decisive falsifier of the new bound is a shared six-dimensional realization on the strict full family satisfying every floor. The next physical question is whether any already present relationship can justify excluding identical never-read explanations while retaining the same distinction and carrier. No empirical occurrence, new numbered stage, foundational CI closure or adoption is claimed.

## Provenance

Both scripts exited 0 with empty stderr. SHA256 of coordinates.py f1164a3cbcaee2527fdeacf91f127fa707f2b999d0c8c9c93bea8dda45c40149, exact.py bce0493a03f3fb00975ceb06931974aeeb8b684ad67e3c4e1d11e0d5adbbed01, combined stdout REPLAY.txt 21966046b375212f1600c7ba767f53bd279622898c3731b26ee502780a97652e. No estimate of physical probability or experimental sample size follows.
