# F16/Q02-R28-SILENT-ANCHOR-RESIDUAL

RAOP v1.2 · 23 December 2026 UTC · exact conditional actual-domain premise reduction · proposed [276] §5.6.78 · author verified, independent review pending, not adopted.

## Question and result

Instead of solving orientation for fixed R0,R1,R3,R5 and a fixed split T as in [272–275], can the two auxiliary anchors R0,R3 be eliminated from the full witness-free calibrated silent problem? **Yes.** In the original six-slot finite-QM model there is an exact constructive four-row criterion. A new spectral condition on the remaining logical Gram is necessary and sufficient for allocating the two auxilliary anchor stocks: the weighted leftover must be PSD with trace one, vanishing real offdiagonal, and determinant at most **45/196** (equivalently largest eigenvalue at least **9/14**, eigenvalue gap at least **2/7**). Both anchors can be taken rank one even if a general solution permitted rank-two R3. A maximally mixed leftover cannot supply the mandatory rank-one R0. No fixed T or fixed R0,R3 required. The other four rows still satisfy actual full complex signed target and all remaining stocks; their existence is unresolved. This is not a proof of universal positivity or actual silent occurrence.

Dependencies [268] 842ae66bddf3ef35a3831f484481f92946a51c3b, [270] bd9ec53f4b3bb6611fec811ad557b202a2b56776, [272] 47939052f7563436ba2fb5bee30feed2b84c8727, [273–275] 5f9904a1e75600938c59d03af920c950cc63bbaa / c1e102b8c1236ca9626bc83cdc361fb2d7a1b757 / 7fdf0449e2b0207a200f2bf13340465e4932c372, exact review dispositions as registered in working manuscript. Parent 0a3be4ff777c1b0147ceb2339b3647102d8244d9; prospective scope 1f6eac8b4767fb3f7f7268a7a702583108b2f51e (all prior algebra disclosed). No stochastic campaign.

## 1. Original model, not synthetic calibration

R_i are 3×2 complex pointer/logical row pairs. η=1/√3, a=9/14, b=5/14, D=diag(a,b), σ_x=[[0,1],[1,0]]. Actual faithful priors B0=D−√3 σ_x/7, B1=D−3 σ_x/7 span D,σ_x. Set X=R2, Y=R4. Calibrated silence along some selected pointer means there exists a plane L containing R0,R1,X, by the faithful positive diagnostic block [268–270]. L is an existential coordinate choice, not a selected reader. Let P be its orthogonal projector. Keep the exact original full stock span from [272]; the five surviving Hermitian mean conditions, for i=0,1, are

- Tr(B_i R1†R1)=a and Tr(B_i R5†R5)=b;
- Tr(B_i (R1†R5+R5†R1))=0;
- Tr(B_i (X†X+Y†Y))=1 and Tr(B_i (X†Y+Y†X))=0.

Signed phase requires (R1+ηR5)†X+Y†(R5+ηR1)=K=2η|u><x|, not its transpose. Also set A=(3/2)R1+ηR5, B=(3/2)R5+ηR1; require A†R0=B†R3=0. The remaining two mean generators are Tr(B_i R0†R0)=a and Tr(B_i R3†R3)=b. The global logical Gram is exactly 24I₂=Σ_{i=0,2,3,4}R_i†R_i+22(R1†R1+R5†R5)+21η(R1†R5+R5†R1). This recovers all 15 stocks and full signed harmonic constraints by [272]; no signed condition omitted.

Define the unweighted leftover

H=24I₂−22(R1†R1+R5†R5)−21η(R1†R5+R5†R1)−X†X−Y†Y,

and its faithful weighted version Q=D^(1/2) H D^(1/2). On the original remaining five mean conditions, Tr Q=24−22−1=1, regardless of K, and Tr(σ_x H)=0 because Tr(σ_x)=0 and all remaining means have zero σ_x expectation. Hence Tr(σ_x Q)=√(ab) Tr(σ_x H)=0. H=H†; Q⪰0 iff H⪰0.

## 2. Necessity of the plane rank and the spectral bound

The candidate plane includes R1 and X. Nonzero R0 must lie in L∩ran(A)^⊥ because Tr(D R0†R0)=a>0. Therefore rank(P A)≤1. Rank zero is impossible on the actual remaining means: P A=0 and R1=P R1 imply P R5=−(3/(2η))R1; then Re Tr(D R1†R5)=−(3/(2η))a≠0, contrary to the calibrated real cross stock. Thus rank(P A)=1, R0 has rank exactly one, and the allowed pointer space for R0 is a line. B has at most two columns in three pointer dimensions so a perpendicular line always exists for R3, even when B rank<2.

Any full solution has Q=Q0+Q3 with Q_j=D^(1/2)R_j†R_j D^(1/2) PSD, Tr Q0=a, Tr Q3=b. Since Q0 rank one, its unique nonzero eigenvalue is a. The Rayleigh quotient along its unit eigenvector is at least a for Q, so λ_max(Q)≥a. With trace 1 and PSD, the eigenvalues l≥1−l, l≥1/2. The inequality is equivalent to l(1−l)≤ab=45/196 or eigenvalue gap 2l−1≥a−b=2/7. No sample or assumption of R3 rank one is used for necessity.

## 3. Sufficiency and explicit lift, including degeneracy

Assume four-row stocks, exact K, R1,X∈L, rank(P A)=1, and Q PSD, det Q≤ab (trace and vanishing real offdiagonal automatic). Then eigenvalues λ+≥a>b≥λ−≥0, with Δ=λ+−λ−≥2/7>0. Because Q's offdiagonal is purely imaginary, U=diag(1,i) makes U†QU real symmetric. Choose real orthonormal eigenvectors e+,e− of U†QU. Set c=√((a−λ−)/Δ), s=√((λ+−a)/Δ); both real, c²+s²=1. Construct

v0=U(√λ+ c e+ + √λ− s e−),
v3=U(−√λ+ s e+ + √λ− c e−).

They have squared norms a,b, respectively, and v0v0†+v3v3†=Q by cancellation of cross terms. Their entries have relative real/imaginary phase: Tr(σ_x v_jv_j†)=0. This works at λ+=a (s=0) or λ−=0: both norms remain strictly positive. It is a real spectral decomposition, not a supplied physical phase relation.

Choose unit r in L∩ran(A)^⊥ and unit t in ran(B)^⊥; no relation between r,t required. Put R0=r v0†D^(−1/2), R3=t v3†D^(−1/2). Orthogonality restores both full null harmonics; R0∈L and both R0,R3 rank one; the two individual stock means for each B_i follow from D and σ_x. Their unweighted sum of Grams is H, giving exact global Gram. K and other five means are unchanged by these choices. The full 15 stocks and signed matrices follow by the exact linear span [272]. Thus the **four-row criterion is an iff** for some admitted silent six-row coefficient matrix M, permitting rank-deficient M as inherited. It does not ensure an invertible M, derive the cut or physical receiver, or exclude all silent quartets. It does not select a physical orientation. Any common pointer unitary rotates L,A,B and lifts, leaving Gram/spectra unchanged; logical-coordinate changes transform D, priors, K and σ_x together, so the criterion is invariant. No unknown additional calibration.

## 4. Exact controls, limitations and falsifier

Two byte-identical deterministic verifier runs (Python 3.12.16, SymPy 1.14.0) each give 401 exact assertions. Direct 27D Hermitian-basis reconstruction from inspected [272] checks all inherited stocks, actual full signed targets and Gram. New spectral controls: rank-one Q, threshold eigenvalues (a,b), and interior (4/5,1/5) in both diagonal and complex rotated frames; wrong trace, indefinite Q, Q with forbidden real offdiagonal, and near-maximally-mixed Q rejected. Q=I₂/2 can split into two mixed terms with correct weighted masses, but neither is a valid rank-one R0. Identity passes full original constraints; its unique plane containing R1,X has projected harmonic rank two, so R0 cannot enter. Earlier silent M0 meets both actual priors, Gram and null phases; its quartet lifts with both new anchors rank one and all 15 stock means unchanged, including complex pointer permutation, but fails oriented signed K. This is an adverse, not full baseline, candidate. Separate four-row reduced example R1=x<x|, R5=u<u|, X=√(3/5)x<u|, Y=√(11/9)u<x|, L=span(z,x), has all five remaining means on both priors, rank(P A)=1 and Q=I₂/2, so the two auxiliary anchors cannot complete it even though the residual is PSD. Its oriented K is wrong: this tests the determinant gate under actual means with K removed, not independence of the spectral gate from the entire remaining calibrated system. No fully calibrated silent witness has been found. Exact falsifier: an admitted silent M violating the four-row criterion, or a passing quartet with no lift. The next decisive step is solve/exclude the actual four-row stock/K/Gram/rank system, including λ_max≥a; no more fixed-anchor orientation surrogate.

Source SHA256 64be664ce279ce6ea406045ca2684fa7a8733ed9ef91f5cef92703e7eeac5ea9; stdout SHA256 84f1db6b414dade61ef12f43273a71744b0a0545c9f6d8e7e17abfc5e9581eaa. Run python -B silent_anchor_residual.py; exact author self-check, not independently reviewed. Supplied standard QM, inherited six-slot 27D cut, actual stock/Gram and hypothetical signed contrast, silent-plane variable; derived exact elimination and spectral gap. No new supplied interaction, receiver, coupling, time, ordering, scheduler, physical initiation, native occurrence, empirical validation, C3, substantive security finding, or adoption.
